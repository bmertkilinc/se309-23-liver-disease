# Liver Disease Prediction from Blood Tests, with Results by Sex

**Course:** SE309 AI and Data Science for Innovation in Health Science · Fall 2026–27
**Topic code:** SE309-23   ·   **Working as:** Individual

> Educational project only. The models are **not** a diagnostic tool.

## Members

| Name | Student no. | GitHub username |
|---|---|---|
| Burak Mert Kılınç | 210205026 | @bmertkilinc |

## What the project does

Uses the public Indian Liver Patient Dataset (583 patient records, age, sex and 8 blood-test values) to predict whether a person is a liver patient. It explores the data, handles the strongly skewed lab values with a log transform, compares a majority-class baseline with logistic regression and a random forest, and reports test-set results separately for men and women, with bootstrap confidence intervals.

## How to install and run

### Python / Colab
1. Open `notebooks/project.ipynb` in Google Colab (**File → Open notebook → GitHub**, paste this repository's URL).
2. **Runtime → Run all.** The notebook loads `data/ilpd.csv`, or downloads it from UCI if the file is not found.

Locally: `pip install pandas scikit-learn matplotlib jupyter`, then open `notebooks/project.ipynb` and run all cells.

## Example output (interim)

Test set (143 rows, 25% stratified hold-out):

| Model | Balanced acc. | ROC AUC | Sensitivity (F / M) |
|---|---|---|---|
| ZeroR baseline | 0.50 | 0.50 | 1.00 / 1.00 |
| Logistic regression (log labs) | 0.73 | 0.80 | 0.48 / 0.71 |
| Random forest | 0.68 | 0.73 | 0.52 / 0.72 |

## Data

| Dataset | Source (link) | Size | Licence / terms of use |
|---|---|---|---|
| ILPD (Indian Liver Patient Dataset) | https://archive.ics.uci.edu/dataset/225/ilpd+indian+liver+patient+dataset | 583 × 11 | CC BY 4.0 |

> Only public data is used. No real patient records, and no identifiable health data uploaded to online tools.

The data note (who, why, when/where, label, missingness, impossible values, timing, consent) is in Section 2 of the notebook.

## Folder structure

```
├── README.md
├── data/ilpd.csv          # copy of the UCI dataset (no header row)
├── notebooks/project.ipynb# main notebook (course template)
└── reports/               # final_report.pdf (+ .docx), figures/, build scripts
```

## Who did what

| Member | Main responsibilities | Main files / parts |
|---|---|---|
| @bmertkilinc | everything (individual project) | all files |

## External code, libraries and AI tools

| What | Used for | Where |
|---|---|---|
| pandas, NumPy, scikit-learn, Matplotlib | data handling, models, metrics, plots | notebook |
| Claude (AI assistant) | drafting the notebook text, code and README, and running the notebook; student review pending | notebook, README |

## Reports and video

- Interim report: cancelled by the instructor (STIX announcement, Week 10)
- Final report: `reports/final_report.pdf` (7 pages; rebuild with `reports/make_figures.py` and `reports/build_report.py`)
- Presentation video: added at the final
