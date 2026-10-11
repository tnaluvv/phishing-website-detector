# Phishing Website Detector

**Thesis:** Development of a Machine Learning-Based System for Detecting Phishing Websites

## Project status

Initial project setup. No dataset has been selected, no model has been trained,
and no detection performance has been measured yet.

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
- Application code, tests, and experiment tooling will follow implementation-plan review.

## Current limitations

There is no runnable detector yet. A future model prediction will be an estimate,
not a guarantee that a website is safe.
