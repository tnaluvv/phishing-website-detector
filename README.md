# Phishing Website Detector

**Thesis:** Development of a Machine Learning-Based System for Detecting Phishing Websites

## Project status

Working local prototype: URL validation, domain-isolated data splits, comparison
of Logistic Regression, Random Forest and Gradient Boosting, held-out evaluation,
and a Streamlit interface. PhiUSIIL (UCI) is the selected research dataset.

The thesis and project documentation are written in English. Working discussions
and explanations are in Russian. The target submission is May 2027.

## Objective

Develop and evaluate a machine learning system for detecting phishing websites.
The work will include a literature review, documented dataset preparation,
reproducible experiments, error analysis, and a demonstrable application.

## Proposed first milestone

Start with URL-based detection using lexical features extracted without visiting
the submitted website. This architecture was approved on 2026-10-11.
See [the approved design](docs/design-proposal.md) and
[the implementation plan](docs/superpowers/plans/2026-10-11-url-detector.md).

## Research principles

- Document dataset provenance, collection dates, labels, and usage permissions.
- Prevent duplicate URLs and overlapping registered domains from leaking across
  training and evaluation partitions.
- Fit learned preprocessing on training data only.
- Keep the final test partition separate from model and threshold selection.
- Report precision, recall, F1, and a confusion matrix, including false positives.
- Distinguish demonstration fixtures from real evaluation data.
- Report measured results and limitations; do not invent performance claims.

## Repository contents

- `docs/`: project design and research documentation.
- `src/phishing_detector/`: training, evaluation, prediction, and dataset import.
- `app.py`: local Streamlit interface.
- `tests/`: automated unit and integration tests.

## Setup (Windows PowerShell)

Python 3.12 is the tested runtime. VS Code with its Python extension is sufficient;
Jupyter is not required. Run commands from the repository root.

```powershell
uv venv --python 3.12 .venv
uv pip install --python .venv/Scripts/python.exe -r requirements-lock.txt
uv pip install --python .venv/Scripts/python.exe --no-deps -e .
.venv/Scripts/python.exe -m pytest -q
```

Alternatively, create the environment with `python -m venv .venv` and use
`.venv/Scripts/python.exe -m pip install` in place of `uv pip install`.
On Linux/macOS, use `.venv/bin/python`.

## Prepare PhiUSIIL

Download the archive from the [UCI dataset page](https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset)
and extract its CSV into `data/raw/phiusiil/`. Attribution, license and label mapping
are documented in [the data contract](docs/data-contract.md).

```powershell
.venv/Scripts/python.exe -m phishing_detector.import_phiusiil --source data/raw/phiusiil/PhiUSIIL_Phishing_URL_Dataset.csv --output data/processed/phiusiil-v1.csv
.venv/Scripts/python.exe -m phishing_detector.cli train --csv data/processed/phiusiil-v1.csv --output artifacts/phiusiil-v1
.venv/Scripts/python.exe -m phishing_detector.cli evaluate --csv data/processed/phiusiil-v1.csv --run artifacts/phiusiil-v1
.venv/Scripts/python.exe -m phishing_detector.cli predict --url https://example.com --model artifacts/phiusiil-v1/model.joblib
.venv/Scripts/python.exe -m streamlit run app.py
```

Open `http://localhost:8501`. The app only loads the local model specified by
`PHISHING_MODEL_PATH`, defaulting to `artifacts/phiusiil-v1/model.joblib`.
It does not download or visit submitted websites.

## Experiments

See [experiment documentation](docs/experiments.md). Validation scores select the
model; the test set is evaluated separately. Do not tune on test results.
Raw datasets, URL-level reports, and model binaries are deliberately not committed.
Measured initial results and a concrete out-of-dataset false positive are recorded
in [the first experiment report](docs/first-experiment.md).

## Current limitations

Predictions are estimates, not guarantees of website safety. URL-only features
cannot detect every phishing page. Historical dataset labels may not reflect
current sites. Synthetic fixture scores do not establish real-world performance.
Load only trusted, locally generated joblib models: pickle deserialization can
execute code, and schema checks do not make an untrusted artifact safe.
