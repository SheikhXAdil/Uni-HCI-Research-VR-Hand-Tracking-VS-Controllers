# Hand tracking versus controllers in immersive VR

This Human–Computer Interaction course project reconstructs *Cubism* puzzle attempts from public Meta Quest 2 event logs and compares performance with hand tracking and handheld controllers. A structured literature review covers usability and physical exertion. [Original Cubism study](https://doi.org/10.1007/s10055-025-01190-5)

[GitHub repository](https://github.com/bsef23m509/HCI-Research-VR-Hand-Tracking-VS-Controllers)

## Findings

The analysis retained **643 of 733 logged finishes**. Controllers recorded more placements per minute in both comparisons.

| Comparison | Average time to finish, controller vs hand tracking | Average placements/min, controller vs hand tracking |
| --- | ---: | ---: |
| Same puzzle levels, 7 players | 104.2 s vs 234.4 s | 11.59 vs 8.15 |
| All eligible levels, 18 players | 148.5 s vs 184.9 s | 10.69 vs 7.72 |

The seven-player comparison summarizes observed averages on levels played with both inputs. In the broader comparison, the estimated solve-time gap was 36.4 seconds, with a 95% bootstrap interval spanning zero. That comparison can include different puzzles for each input. Placements per minute counts logged placement actions, including repeated attempts to place a piece. [Results CSV](resources/analysis/results.csv) · [Comparison figure](resources/analysis/cubism-comparison.png)

## Browse the project

- **Writing.** [Research paper](resources/writing/research-paper.md)
- **Data.** [Original event logs](resources/data/cubism-source.zip) · [Cleaned puzzle attempts](resources/data/cubism-attempts.csv)
- **Analysis.** [Methods and data dictionary](resources/analysis/README.md) · [Jupyter notebook](resources/analysis/cubism-analysis.ipynb) · [Python script](resources/analysis/analyze_cubism.py) · [Event audit](resources/analysis/event-audit.csv)
- **Literature.** [Study comparison workbook](resources/literature/literature-comparison.xlsx) · [Study metadata and DOIs](resources/literature/study-extraction.tsv) · [Search log](resources/literature/search-log.md) · [BibTeX](resources/literature/references.bib)

## AI use and verification

OpenAI ChatGPT/Codex helped scope the project, find sources, write the analysis script and notebook, and draft and revise the paper, slides, and documentation. The original researchers collected the Cubism logs. Running the Python analysis on their public archive produces the performance results shown here. The usability and exertion findings come from published interviews and experiments. [Full AI usage report](resources/writing/ai-usage-report.md)

AI-assisted development checks traced a logged puzzle through the reconstruction rules and reproduced the output tables and figure from a fresh copy of the data. To check the work yourself, follow the commands below and compare the published claims against the cited studies. [Event reconstruction checks](resources/analysis/README.md#reconstruction-checks)

## Reproduce the analysis

Use Python 3.12 for the full environment. Run the commands from the repository root.

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe resources/analysis/analyze_cubism.py --output resources/local/verification
```

**macOS or Linux**

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python resources/analysis/analyze_cubism.py --output resources/local/verification
```

Compare the regenerated results and event audit in `resources/local/verification/` with the corresponding files in `resources/analysis/`. Expect 643 completed attempts, with seven players in the same-level comparison and 18 in the all-level comparison. Add `--no-figure` to run the analysis using only the Python standard library. The notebook regenerates outputs in `resources/data/` and `resources/analysis/`.

## Data and citations

- **Cubism logs.** Anthony Steed, *Cubism Logfiles*, version 1, UCL Research Data Repository, CC0. The source ZIP has SHA-256 `89db5088985194442924ea556a3dee4da64ed5430f50399ebe43407306bc5c4c`. The event archive is the original public release. The cleaned table contains derived attempt durations and removes wall-clock timestamps. [UCL data deposit](https://doi.org/10.5522/04/29598341.v1) · [Original paper](https://doi.org/10.1007/s10055-025-01190-5)
- **Usability and exertion evidence.** The bibliography and literature table link to the original studies. Start with the [Pardo satisfaction study](https://doi.org/10.1007/s10055-026-01333-2), [Luong exertion study](https://doi.org/10.1109/TVCG.2023.3320211), and [Wang window-management study](https://doi.org/10.1109/TVCG.2025.3616843). You can check titles and DOIs through [Google Scholar](https://scholar.google.com/) or [Crossref](https://search.crossref.org/).
