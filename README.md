# Groups in colour working memory (CS-433 Project 2)

649 people saw a colour and picked it again from memory on a colour wheel (CAM-CAN data, 224 trials each). We ask
whether there are groups of people who respond differently to specific colours.

**Final notebook: [`clustering_pipeline_rewritten.ipynb`](clustering_pipeline_rewritten.ipynb).** It contains the whole
pipeline: data preparation, features, baselines, clustering, selection, and all figures of the report
([`report/report.pdf`](report/report.pdf)).

## How to run

```bash
python -m venv .venv && source .venv/bin/activate      # Python 3.13
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace clustering_pipeline_rewritten.ipynb
```

Run it from this folder. It needs `CAM-CAN_WM.csv` (trials) and `colorwheel360.mat` (colours of the wheel).

* **Quick (default):** the slow steps load their saved tables from `pipeline_results/`. This takes about a minute.
* **From scratch:** set `recompute=True` in the first code cell, or delete `pipeline_results/`. This takes about 8 minutes on a laptop.

All settings are in the `CONFIG` dictionary in the first code cell, and all random steps use `SEED = 2015`. With other
library versions, some Gaussian-mixture scores can change slightly.

## Where to find each step

| Step | Section of the notebook |
|---|---|
| Data, cleaning, one-number baseline | 1, 2 |
| Features and how well they describe a person | 3, 4 |
| Clustering methods and grid | 5 to 8 |
| Stability checks and selection | 9, 10 |
| Raw vs cleaned data | 11 |
| Winners, comparison with the baselines | 12 |
| Colour wheel | 13 |

## Files

| Path | What it is |
|---|---|
| `clustering_pipeline_rewritten.ipynb` | final notebook |
| `pipeline_results/` | its saved tables, including the cluster labels |
| `figures/` | its figures for the report |
| `report/` | report (LaTeX and PDF); build with `latexmk -pdf report.tex` inside the folder |
| `clustering_chapter.pdf` | Hennig (2015), the chapter our strategy follows |
| `data_vis.ipynb`, `clustering_bins.ipynb`, `colour_clustering.ipynb`, `dissimilarity_clustering.ipynb`, `clustering_pipeline.ipynb` | earlier explorations, not needed to reproduce the report |

## Data and libraries

Data: Cambridge Centre for Ageing and Neuroscience (CAM-CAN), Shafto et al., *BMC Neurology* 14:204 (2014).
Libraries: NumPy, SciPy, pandas, scikit-learn, Matplotlib, joblib, threadpoolctl.
