# Intelligent AI Support System

An applied AI engineering project for analysing customer-support messages, predicting ticket attributes and retrieving grounded information to assist support agents.

## Project status

**Scaffold / implementation in progress.** This repository currently contains the project plan and starter environment. No model performance, deployment or production-readiness claims are made until they are implemented and tested.

## Intended capabilities

1. Ingest and validate a public customer-complaint text dataset.
2. Explore text quality, class balance and label availability.
3. Train and evaluate a transparent text-classification baseline.
4. Compare a stronger model where justified by validation results.
5. Build retrieval over a curated, licensed knowledge collection.
6. Generate draft assistance with source-grounded retrieval and clear abstention behaviour.
7. Expose inference through a FastAPI service.
8. Add tests, containerisation and experiment tracking.

## Planned stack

Python, pandas, scikit-learn, NLP tooling, sentence embeddings, a vector index, FastAPI, pytest, Docker and MLflow. A hosted or local LLM provider will be selected later; secrets must be supplied through environment variables.

## Repository layout

- `data/`: local datasets; do not commit raw complaint text.
- `docs/`: architecture, data notes, model cards and risk register.
- `notebooks/`: exploration and experiments.
- `src/`: reusable preprocessing, training, retrieval and evaluation code.
- `api/`: FastAPI application.
- `tests/`: automated checks.
- `configs/`: non-secret configuration.
- `scripts/`: repeatable command-line workflows.

## Data and privacy

The planned initial dataset is the public US Consumer Financial Protection Bureau (CFPB) Consumer Complaint Database. Review its current terms and fields before downloading. Complaint narratives can contain personal information: minimise, redact and do not publish raw records or identifiable examples.

The knowledge base must consist of approved public materials with clear source attribution. The assistant is a support-agent aid, not an autonomous decision-maker or legal/financial adviser.

## Getting started

Python 3.10+ is recommended.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows, activate with `.venv\\Scripts\\activate`.

## Evaluation principles

- Use stratified splits for classification where appropriate.
- Prevent leakage across train and test sets.
- Report per-class precision, recall and F1, not accuracy alone.
- Evaluate retrieval relevance and groundedness separately from answer fluency.
- Test unsupported questions and missing-evidence behaviour.
- Do not claim deployment or production readiness until verified.

## Learning notes

A companion guide will explain each component, design trade-offs, evaluation results, limitations and likely interview questions.
