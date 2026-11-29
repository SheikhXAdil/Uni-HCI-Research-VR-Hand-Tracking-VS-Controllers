# AI usage report

**Project** Hand tracking versus controllers in immersive VR  
**Course topic** HCI Research Idea 19  
**Tool** OpenAI ChatGPT/Codex

## Scope of assistance

I used ChatGPT/Codex to help carry out a secondary-data course project. I supplied the assignment guide, project prompt, and the constraint that I had no VR headset. I directed the work toward public Cubism logs for performance and published studies for usability and physical exertion. Codex contributed to planning, implementation, analysis, and writing.

- **Planning and source discovery.** Codex helped formulate the research questions, choose the feasible scope, and locate the original studies and public data. It checked the downloaded files against the source papers, built the literature comparison workbook and bibliography, and collected available reading copies.
- **Data processing and analysis.** Codex wrote the Python scripts and notebook, defined and implemented the event-matching rules, calculated the participant-level comparisons and exploratory bootstrap intervals, and generated the tables and figure. The results came from executing Python on public event records collected by Steed and Lai.
- **Writing and presentation.** Codex generated and edited the research proposal, feasibility report, paper draft, slides, speaker notes, and reproducibility instructions. It also helped prepare explanations of the analysis and its limitations.

## Verification and limitations

During development, Codex checked the source-file hashes, manually traced an example puzzle against the parser output, and reran the notebook’s Python cells from a fresh copy of the Cubism archive. That rerun reproduced the CSV outputs and figure. Codex also checked the paper’s references and the downloaded PDFs against publication titles or DOIs. These are development checks performed with AI assistance. Independent student review should use the original sources and reproduction instructions.

The project used existing public data and collected no new participant observations. The original study’s authors conducted the VR sessions. The project used Pardo et al.’s published satisfaction findings because the CSV has 60 populated rows and the article reports 30 participants. The Cubism logs contain no direct fatigue measurements. The paper discusses fatigue using findings from published experiments.

## Records for verification

- [Original Cubism study](https://doi.org/10.1007/s10055-025-01190-5) and [public dataset](https://doi.org/10.5522/04/29598341.v1)
- [Analysis instructions](../analysis/README.md) and [Python notebook](../analysis/cubism-analysis.ipynb)
- [Literature comparison workbook](../literature/literature-comparison.xlsx) and [bibliography](../literature/references.bib)
