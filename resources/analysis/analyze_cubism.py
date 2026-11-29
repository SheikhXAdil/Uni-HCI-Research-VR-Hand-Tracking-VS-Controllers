"""Reconstruct completed Cubism attempts and estimate participant-level contrasts."""

import argparse
import csv
import io
import math
import random
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from statistics import mean, median, quantiles
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent


@dataclass
class Attempt:
    start: float
    level: str
    mode: str
    placements: int = 0
    switched: bool = False


def parse_log(rows, participant, audit, trailing_placement=True):
    active = None
    previous = None
    finish_time = None
    finished = None
    for row in rows:
        if len(row) < 10:
            raise ValueError("A row is shorter than the documented schema")
        event, _, _, elapsed, _, _, mode, level, _, _ = row[:10]
        elapsed = float(elapsed)
        mode = {"true": "Hand tracking", "false": "Controller"}[mode.strip().lower()]
        level = level.strip()
        audit["event_rows"] += 1
        if any(row[10:]):
            audit["rows_with_extra_values"] += 1

        if event == "OpenedApp" or (previous is not None and elapsed < previous):
            if active:
                audit["open_ended_at_session_boundary"] += 1
            active = None
            finished = None
        if elapsed != finish_time:
            finished = None
        previous = elapsed

        if event == "LevelOpened":
            audit["level_open_events"] += 1
            finished = None
            if active:
                audit["open_superseded_by_level_open"] += 1
            active = Attempt(elapsed, level, mode)
        elif event == "FinishedLevel":
            audit["finish_events"] += 1
            finished = None
            if active is None:
                audit["finish_without_open"] += 1
            elif not level or level != active.level:
                audit["finish_level_mismatch"] += 1
            elif active.switched or mode != active.mode:
                audit["finish_mixed_mode"] += 1
            elif elapsed <= active.start:
                audit["finish_nonpositive_duration"] += 1
            else:
                finished = {
                    "participant": participant, "level": level, "mode": mode,
                    "solve_seconds": elapsed - active.start,
                    "placements": active.placements,
                }
                finish_time = elapsed
                audit["retained_finishes"] += 1
                yield finished
            active = None
        elif active:
            active.switched |= mode != active.mode
            if event == "PiecePlaced":
                active.placements += 1
        elif trailing_placement and finished and event == "PiecePlaced" and mode == finished["mode"]:
            # The game can emit the last placement after FinishedLevel at the same app time.
            finished["placements"] += 1
            audit["same_time_post_finish_placements"] += 1

    if active:
        audit["open_at_end_of_log"] += 1


def read_archive(source, trailing_placement=True):
    audit = Counter()
    attempts = []
    with ZipFile(source) as archive:
        for name in archive.namelist():
            if not name.endswith(".csv"):
                continue
            audit["participant_logs"] += 1
            participant = int(Path(name).name.split("_")[0])
            with io.TextIOWrapper(archive.open(name), encoding="utf-8-sig", newline="") as stream:
                rows = csv.reader(stream)
                next(rows)
                attempts.extend(parse_log(rows, participant, audit, trailing_placement))
    for attempt in attempts:
        attempt["placements_per_minute"] = attempt["placements"] * 60 / attempt["solve_seconds"]
    return attempts, audit


METRICS = ("solve_seconds", "placements_per_minute")
MODES = ("Controller", "Hand tracking")


def participant_summary(attempts, match_levels):
    cells = defaultdict(list)
    for row in attempts:
        level = row["level"] if match_levels else "all"
        cells[row["participant"], level, row["mode"]].append(row)

    matched = defaultdict(list)
    for participant, level, mode in sorted(cells):
        if mode == "Controller" and (participant, level, "Hand tracking") in cells:
            matched[participant].append(level)

    summaries = []
    for participant, levels in matched.items():
        for metric in METRICS:
            controller, hands = [
                mean(mean(row[metric] for row in cells[participant, level, mode]) for level in levels)
                for mode in MODES
            ]
            summaries.append({
                "participant": participant, "metric": metric, "strata": len(levels),
                "controller_mean": controller, "hand_tracking_mean": hands,
                "hand_minus_controller": hands - controller,
            })
    return summaries


def summarize(rows, analysis, bootstrap=False):
    summaries = []
    for metric in METRICS:
        subset = [row for row in rows if row["metric"] == metric]
        differences = [row["hand_minus_controller"] for row in subset]
        if not subset:
            continue
        low, high = None, None
        if bootstrap and len(subset) > 1:
            rng = random.Random(20261129)
            simulated = [mean(rng.choices(differences, k=len(differences))) for _ in range(20000)]
            cuts = quantiles(simulated, n=1000, method="inclusive")
            low, high = cuts[24], cuts[974]
        summaries.append({
            "analysis": analysis, "metric": metric, "participants": len(subset),
            "strata": sum(row["strata"] for row in subset),
            "controller_mean": mean(row["controller_mean"] for row in subset),
            "hand_tracking_mean": mean(row["hand_tracking_mean"] for row in subset),
            "mean_hand_minus_controller": mean(differences),
            "median_hand_minus_controller": median(differences),
            "ci95_low": low, "ci95_high": high,
        })
    return summaries


def write_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def draw_figure(summary, output):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch
    from matplotlib.ticker import MaxNLocator

    ink, muted = "#18313C", "#485D66"
    series = (("controller_mean", "Controller", "#096858"), ("hand_tracking_mean", "Hand tracking", "#526A8A"))
    comparisons = (("Shared levels", "Same puzzle levels"), ("All eligible levels", "All eligible puzzle levels"))
    fig, axes = plt.subplots(1, 2, figsize=(9.4, 5.0))
    fig.subplots_adjust(left=0.045, right=0.95, top=0.66, bottom=0.20, wspace=0.24)
    fig.text(0.045, 0.93, "Average Cubism performance", fontsize=21, weight="bold", color=ink)
    fig.legend(handles=[Patch(color=color, label=label) for _, label, color in series],
               loc="upper left", bbox_to_anchor=(0.039, 0.882), ncol=2, frameon=False,
               fontsize=12, labelcolor=ink, handlelength=1.15)
    for ax, metric, title, unit, precision in zip(
        axes, METRICS, ("Time to finish", "Placement rate"), ("Seconds", "Placements per minute"), (1, 2)
    ):
        panel = [
            (label, next(row for row in summary if row["analysis"] == group and row["metric"] == metric))
            for group, label in comparisons
        ]
        maximum = max(row[field] for _, row in panel for field, _, _ in series)
        ax.set(xlim=(0, maximum * 1.31), ylim=(-0.25, 3.40), yticks=[])
        ax.set_title(title, loc="left", fontsize=15, color=ink, weight="bold", y=1.17)
        ax.set_xlabel(unit, fontsize=11, color=muted, loc="left", labelpad=5)
        ax.grid(axis="x", color="#E2E9EA", linewidth=0.8)
        ax.set_axisbelow(True)
        for y, (label, row) in zip((2.58, 0.91), panel):
            ax.text(0, y + 0.36, f"{label} · {row['participants']} players",
                    fontsize=10.8, weight="bold", color=ink)
            for y_bar, (field, _, color) in zip((y, y - 0.49), series):
                value = row[field]
                ax.barh(y_bar, value, height=0.32, color=color)
                ax.text(value + maximum * 0.035, y_bar, f"{value:.{precision}f}",
                        va="center", fontsize=11, color=ink, weight="bold")
        ax.xaxis.set_major_locator(MaxNLocator(nbins=5, integer=True))
        ax.tick_params(axis="x", labelsize=9.5, colors=muted, length=3)
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.spines["bottom"].set_color("#B1BFC5")
    fig.text(0.045, 0.073, "Each bar is an average across players. The 18 players could play different levels with each input.",
             fontsize=10, color=muted)
    fig.savefig(output / "cubism-comparison.png", dpi=300)
    fig.savefig(output / "cubism-comparison.pdf")
    plt.close(fig)


def run(source, output, figure=True, attempts_file=None):
    attempts, audit = read_archive(source)
    assert all(math.isfinite(row["placements_per_minute"]) for row in attempts)
    assert len(attempts) == audit["retained_finishes"]
    assert audit["finish_events"] == sum(audit[key] for key in (
        "retained_finishes", "finish_without_open", "finish_level_mismatch",
        "finish_mixed_mode", "finish_nonpositive_duration",
    ))
    matched = participant_summary(attempts, match_levels=True)
    all_levels = participant_summary(attempts, match_levels=False)
    without_trailing, _ = read_archive(source, trailing_placement=False)
    trailing_sensitivity = participant_summary(without_trailing, match_levels=True)
    write_csv(attempts_file or output / "cubism-attempts.csv", attempts)
    write_csv(output / "participant-contrasts.csv", matched)
    write_csv(output / "all-level-participant-contrasts.csv", all_levels)
    results = (summarize(matched, "Shared levels") + summarize(all_levels, "All eligible levels", bootstrap=True)
               + summarize(trailing_sensitivity, "Shared levels, omit placements logged after finish"))
    write_csv(output / "results.csv", results)
    write_csv(output / "event-audit.csv", [{"check": key, "count": value} for key, value in sorted(audit.items())])
    if figure:
        draw_figure(results, output)
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, default=ROOT / "data" / "cubism-source.zip")
    parser.add_argument("--output", type=Path, default=HERE)
    parser.add_argument("--attempts-file", type=Path)
    parser.add_argument("--no-figure", action="store_true")
    arguments = parser.parse_args()
    arguments.output.mkdir(parents=True, exist_ok=True)
    attempts_file = arguments.attempts_file
    if attempts_file is None and arguments.output == HERE:
        attempts_file = ROOT / "data" / "cubism-attempts.csv"
    for result in run(arguments.archive, arguments.output, not arguments.no_figure, attempts_file):
        print(result)
