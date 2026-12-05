# Week 11 — Verification Report

## Original Lab Execution

| Artifact | Verification | Result |
|---|---|---|
| Notebook 1 | Executed code cells | 10/10 |
| Notebook 1 | Execution errors | 0 |
| Notebook 2 | Executed code cells | 12/12 |
| Notebook 2 | Execution errors | 0 |
| Golden dataset | Entries | 20 |
| SQLite database | Integrity check | OK |
| SQLite database | Persisted records | 20 |
| SQLite database | Unique golden IDs | 20 |

## Evidence Reconciliation

Quality metrics were extracted from saved notebook outputs.

Operational metrics were independently extracted from the
SQLite database using read-only queries.

The extracted operational metrics matched the notebook dashboard
within the displayed rounding precision.

## Preliminary Sensitive-Data Review

| Artifact | Credential matches | Email matches | Possible phone matches |
|---|---:|---:|---:|
| Notebook 1 | 0 | 3 | 0 |
| Notebook 2 | 0 | 3 | 4 |
| Golden dataset | 0 | 3 | 0 |

No matches were detected for the credential patterns tested.

This was a preliminary pattern-based scan, not a comprehensive
security or privacy audit.

Potential email and phone matches were not individually classified.

Original trainer artifacts and the raw database are excluded
from the publication scope.

## Published Evidence Verification

Command:

    python week11/scripts/verify_w11.py

Observed result:

    Verification checks: 56/56 passed
    Failed verification checks: 0
    Recorded quality gates: 2/4 passed
    RESULT: BASELINE EVIDENCE VERIFIED

## Quality Gate Results

| Metric | Result |
|---|---|
| Faithfulness | PASS |
| Answer relevance | FAIL |
| Context precision | FAIL |
| Context recall | PASS |

## Verification Limitations

The automated verification script checks the recorded baseline
for expected values and internal consistency.

It does not independently authenticate the original artifacts,
rerun RAG evaluation or measure live production performance.

Live RAGAS, live model judging and integration with the custom
Week 10 pipeline remain unverified.

## Conclusion

The Week 11 offline lab was completed successfully.

The published baseline evidence passed all 56 verification checks.

The evaluated offline baseline passed two of four quality gates.
