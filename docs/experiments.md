# Reproducing experiments

Use Python 3.12 and `requirements-lock.txt`. Each run needs a new or empty output
directory. Default seed is 42. No hyperparameter search or threshold tuning is
performed. Logistic Regression is scaled using training data only; Random Forest
and Gradient Boosting use the same lexical features and partitions. The majority
dummy classifier is reported separately. Validation F1 selects the learned model;
ties use recall, then Logistic Regression, Random Forest, Gradient Boosting order.

The model is not refit after selection. `evaluate` checks dataset and artifact
hashes and uses only the saved test partition. It refuses an existing report.
This guards accidental reuse; it cannot prevent a researcher from deliberately
making another run. Do not use test feedback to tune a reported experiment.

Outputs include the model, metadata manifest, all split assignments, validation
metrics for every model, and test metrics/predictions/errors for the winner.
Precision, recall and F1 use phishing as the positive class (`1`). Confusion matrix
rows are actual classes and columns predicted classes in order `[0, 1]`.

The manifest records normalized/raw dataset hashes, feature order, split/model
hashes, dependency versions, parameters, seed and bundled PSL hash. The PSL never
updates over the network. Domain separation does not exclude every possible
relationship between sites (shared templates, campaigns, hosting or time).
Temporal evaluation is a later research step if reliable timestamps are available.

Use the synthetic fixture only for software checks:

```powershell
.venv/Scripts/python.exe -m phishing_detector.cli train --csv tests/fixtures/synthetic_urls.csv --output artifacts/smoke --synthetic
.venv/Scripts/python.exe -m phishing_detector.cli evaluate --csv tests/fixtures/synthetic_urls.csv --run artifacts/smoke
```

The `--synthetic` flag labels the run and app output. It is the researcher's
responsibility to mark artificial data; the program cannot infer its provenance.
Never cite these fixture scores as phishing-detection performance.

URL-level files can contain sensitive query strings. Keep raw data, split files,
predictions and model artifacts local; share aggregate results and provenance.
Models must be locally produced and trusted. The app does not offer model uploads.
