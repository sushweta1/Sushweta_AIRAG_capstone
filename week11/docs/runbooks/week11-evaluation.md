# Week 11 — Evaluation Runbook

## Purpose

Document the procedure for executing the original offline lab
and validating the published baseline evidence.

## 1. Original Lab Environment

The original lab was executed in Vocareum.

Source directory:

    /voc/work/Demo_Files/Demo_Files/

Original artifacts:

- AI-RAG_W11_Notebook_1.ipynb
- AI-RAG_W11_Notebook_2.ipynb
- golden_set/capstone_v1.jsonl
- results.db

These artifacts are not distributed in this repository.

## 2. Offline Evaluation Procedure

Using the authorized original lab environment:

1. Confirm the required notebook dependencies are available.
2. Confirm EVAL_OFFLINE is enabled.
3. Execute Notebook 1 using Restart and Run All.
4. Verify golden dataset creation and schema validation.
5. Inspect the four RAG quality metrics.
6. Inspect the seeded failure scenarios.
7. Review the judge scoring demonstration.
8. Execute Notebook 2 using Restart and Run All.
9. Inspect the eight-KPI dashboard.
10. Inspect cache performance metrics.
11. Verify SQLite persistence.
12. Review the regression gate results.

Expected execution:

- Notebook 1: 10 executed code cells.
- Notebook 2: 12 executed code cells.
- Zero notebook execution errors.
- 20 golden questions.
- 20 persisted operational records.

## 3. Published Evidence Verification

From the repository root:

    python -m json.tool week11/evidence/wk11-baseline.json

    python week11/scripts/verify_w11.py

Expected verification summary:

    Verification checks: 56/56 passed
    Failed verification checks: 0
    Recorded quality gates: 2/4 passed

The script should return exit code 0 on successful verification.

## 4. Interpreting Results

Evidence verification failure indicates an inconsistency or
unexpected change in the published baseline.

Quality gate failure indicates that the recorded evaluation
metric does not meet its configured threshold.

These are separate outcomes.

Do not modify baseline values simply to make quality gates pass.

## 5. Future Live Evaluation

Before attempting live evaluation:

- Validate imports against the actual capstone implementation.
- Configure authorized model credentials securely.
- Verify vector database connectivity.
- Confirm embedding and generation model configuration.
- Record the dataset and KB versions.
- Confirm evaluation cost limits.
- Run a small smoke test.
- Execute the full evaluation.
- Save results under a distinct evaluation run identifier.

Do not overwrite the offline baseline with live evaluation results.

## 6. Regression Comparison

Compare runs only when the evaluation dataset, metric definitions
and evaluator configuration are sufficiently comparable.

Record changes in:

- Retrieval strategy.
- Chunking configuration.
- Embedding model.
- Generation model.
- Knowledge-base version.
- Cache configuration.
- Evaluation mode.

Investigate any quality degradation before accepting a new baseline.

## 7. Security and Privacy

Never commit credentials, raw databases or sensitive datasets.

Original trainer materials require publication approval.

The published evidence contains aggregate metrics and synthetic
failure identifiers rather than original question and answer text.
