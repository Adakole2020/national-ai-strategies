# Do National AI Strategies Move Research or Investment?

Adakole Ebute and Saad Bin Ihsan. First version April 2024, revised December 2026.

Between 2017 and 2023, 63 countries published a national AI strategy. This study estimates what adopting one did to a country's AI research output and to the private venture capital raised by its AI firms. It uses generalized synthetic controls with interactive fixed effects (Xu, 2017) on a country-year panel, and re-estimates the effects on a panel rebuilt from current data and extended to 2025.

**Paper:** [`paper/paper.pdf`](paper/paper.pdf)

## Findings

- AI publications rose above their synthetic counterfactuals after adoption, and the gap grew each year (see Table 1 of the paper for yearly effects relative to the counterfactual). About half the effect remains without China and the United States.
- No detectable effect on recorded AI venture capital, in total, per capita or per GDP.
- The pattern fits what strategies fund: mostly public research, in a venture market concentrated in the United States.

## Repository

| Path | Contents |
|---|---|
| `original/data.csv` | Panel used in April 2024 (2000 to 2023) |
| `original/notebook.ipynb` | Original R notebook (Colab) |
| `data/panel_refreshed_2011_2025.csv` | Panel rebuilt from current data vintages, 2011 to 2025 |
| `data/raw/` | Raw pulls: OECD.AI Scopus and Preqin series, WIPO Global Innovation Index 2024 and 2025 |
| `analysis/00_build_refreshed_panel.py` | Builds the refreshed panel from public sources |
| `analysis/01_reproduce_and_extend.R` | Main estimates, diagnostics and robustness checks |
| `analysis/01b_matrix_completion.R` | Matrix completion estimator (robustness) |
| `analysis/02_figures.py`, `03_numbers_and_tables.py` | Figures, tables and the numbers quoted in the paper |
| `results/original/`, `results/refreshed_2025/` | Estimates as CSV and counterfactual plots |
| `paper/` | LaTeX source and PDF |
| `notes/` | Source checks for the data refresh and the post-2024 developments |

## Reproduce

Requires R 4.x and Python 3.9+.

```bash
Rscript -e 'install.packages(c("fect","gsynth","dplyr","readr","panelView","doParallel"), lib="rlib", repos="https://cloud.r-project.org")'
python3 -m venv .venv && .venv/bin/pip install pandas openpyxl requests matplotlib

# refreshed panel (needs data/raw/stip_survey.csv only for checking treatment coding; see the paper)
.venv/bin/python analysis/00_build_refreshed_panel.py

Rscript analysis/01_reproduce_and_extend.R original/data.csv results/original 1000
Rscript analysis/01_reproduce_and_extend.R data/panel_refreshed_2011_2025.csv results/refreshed_2025 1000
Rscript analysis/01b_matrix_completion.R original/data.csv results/original 1000

.venv/bin/python analysis/02_figures.py results/original paper/figures/original
.venv/bin/python analysis/03_numbers_and_tables.py results/original results/refreshed_2025
cd paper && tectonic paper.tex
```

Estimates use `gsynth` 1.4.0 and `fect` 2.4.5 with seed 1234. Point estimates differ slightly from the April 2024 run, which used earlier package versions.

## Data sources

- AI publications: Elsevier Scopus via [OECD.AI](https://oecd.ai); OpenAlex (to 2023 only, see the paper)
- AI venture capital: Preqin via [OECD.AI](https://oecd.ai)
- Covariates: [Global Innovation Index](https://www.wipo.int/global_innovation_index/), WIPO
- Treatment: Stanford AI Index 2024; 2024 and 2025 adopters from the [EC-OECD STIP Compass](https://stip.oecd.org)

## Acknowledgments

The first version was written at Minerva University under the supervision of Prof. Aboozar Hadavand.
