# Cubism analysis supplement

The source archive and cleaned attempt table are in [data](../data/). The archive is version 1 of the UCL CC0 release. Its SHA-256 is `89db5088985194442924ea556a3dee4da64ed5430f50399ebe43407306bc5c4c`. [UCL data deposit](https://rdr.ucl.ac.uk/articles/dataset/Cubism_Logfiles/29598341) · [Cubism paper](https://doi.org/10.1007/s10055-025-01190-5)

## Reproduce the results

From the project root, use Python 3.11 or 3.12.

```text
python -m pip install matplotlib
python resources/analysis/analyze_cubism.py
```

The [notebook](cubism-analysis.ipynb) checks the source archive's checksum and validates representative event sequences before calling the same analysis functions. Run it from the project root or the analysis directory with a Python kernel that has Matplotlib installed. Add `--no-figure` to the script command to run the CSV analysis with the standard library.

Pass `--output <directory>` to write the attempt table, derived tables, and figures together for comparison. By default, the attempt table goes in `resources/data/` and the derived tables and figures go in `resources/analysis/`.

## Data dictionary

| Column in cubism-attempts.csv | Definition |
| --- | --- |
| participant | Numeric identifier from the archive's log filename |
| level | Puzzle identifier as recorded, preserved as text |
| mode | Controller or Hand tracking, normalized from the Boolean flag |
| solve_seconds | Positive interval between the matched opening and finish, in app-relative seconds |
| placements | Count of placement events attributed to the attempt, including the finishing placement at the same timestamp |
| placements_per_minute | Placements × 60 ÷ solve seconds |

## Reconstruction checks

- Process files in their exported order. Detect session boundaries from app opens or a decrease in app-relative time. A new opening supersedes an unfinished attempt. A finish consumes the current opening even when eligibility checks fail.
- Require a valid matching level and consistent recorded mode between opening and finish. Count placements while the attempt is active, including the final placement if it follows the finish at the same app-relative time and precedes another boundary. The first valid attempt in log 1 illustrates this event ordering. Its opening at 15.33701 seconds and finish at 26.81566 seconds enclose two placements, and another placement occurs immediately after the finish at 26.81566. The rule assigns all three to that attempt. A trace in log 2 illustrates a mode change within an attempt.
- The audit found no repeated documented rows for level opens, finishes or placements, and 12 repeated app-open rows. Retaining the repeated opens as boundaries did not add attempts. Fifteen records from log 18 had values beyond the ten documented columns. The parser uses the documented columns and counts those records in the audit.
- Of 1,278 openings, 643 matched an eligible finish, 88 were followed by a finish rejected for mode or level, 363 were superseded, 169 ended at a session boundary and 15 remained open at the end of a log. Two of the 733 finishes lacked an active opening. A same-time closing placement was attached to each of the 643 retained finishes.

## Output tables

- `event-audit.csv` records event totals and reasons attempts or finishes were excluded.
- `participant-contrasts.csv` records same-level paired contrasts by participant. Average repeated attempts per participant, level and mode, then average over shared levels. `strata` is the participant's count of shared level IDs.
- `all-level-participant-contrasts.csv` compares each eligible participant's mean across all retained attempts by mode. The single stratum per participant represents all eligible levels, which can differ by mode.
- `results.csv` reports mode means, hand-tracking-minus-controller differences and the median participant difference. The all-level exploratory intervals use 20,000 percentile resamples of participants with seed 20261129. The shared-level results are descriptive. A sensitivity row recomputes them with post-finish placements omitted.
- `cubism-comparison.png` and its PDF version show side-by-side averages for each input, outcome, and sample. The confidence intervals in `results.csv` apply to the differences between inputs for the 18-player comparison. The participant-level contrast tables contain each player's individual differences.
