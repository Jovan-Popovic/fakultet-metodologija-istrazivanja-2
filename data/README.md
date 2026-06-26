# Data

This folder holds the raw survey dataset. The data files themselves are **not**
committed to the repository (they are listed in `.gitignore`), so after cloning
you have to fetch them before running the analysis.

## Required files

The analysis reads the following file from this directory:

| File                        | Required | Used by                           |
| --------------------------- | -------- | --------------------------------- |
| `survey_results_public.csv` | yes      | all analyses (`mi2analysis.data`) |
| `survey_results_schema.csv` | optional | question-text reference only      |

The expected path is hard-coded as `data/survey_results_public.csv`
(see `src/mi2analysis/paths.py`). The filename must match exactly.

## How to get the data

### Option 1 - automatic (recommended)

```bash
poetry run mi2 download
```

This uses `kagglehub` to download the dataset and copies both CSV files into
this folder under the expected names. Requires a Kaggle account configured for
`kagglehub` (see https://github.com/Kaggle/kagglehub#authenticate).

### Option 2 - manual download

Download the dataset from one of the sources below, unzip it, and place
`survey_results_public.csv` directly in this `data/` folder:

- Official Stack Overflow survey data (raw `.zip`):
  https://survey.stackoverflow.co/
- Survey landing page (2025 edition):
  https://survey.stackoverflow.co/2025/
- Kaggle mirror used by `mi2 download`:
  https://www.kaggle.com/datasets/edoardogalli/stack-overflow-annual-developer-survey-2025

The dataset is the **Stack Overflow Developer Survey 2025** (49.123 responses,
170 columns).
