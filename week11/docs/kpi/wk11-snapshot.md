# Week 11 — Evaluation KPI Snapshot

## Evaluation Metadata

| Parameter | Value |
|---|---|
| Run label | wk11-baseline |
| KB version | v2.w10 |
| Evaluation mode | offline-proxy |
| Golden questions | 20 |
| Happy-path questions | 14 |
| Harder questions | 4 |
| Edge cases | 2 |
| Persisted operational records | 20 |
| SQLite integrity | OK |

## 1. RAG Quality Metrics

| Metric | Actual | Threshold | Gap | Result |
|---|---:|---:|---:|---|
| Faithfulness | 0.925 | 0.850 | +0.075 | PASS |
| Answer relevance | 0.731 | 0.850 | -0.119 | FAIL |
| Context precision | 0.667 | 0.750 | -0.083 | FAIL |
| Context recall | 0.944 | 0.800 | +0.144 | PASS |

Overall quality gates: 2/4 passed.

### Interpretation

Faithfulness and context recall exceed the configured thresholds.

Answer relevance and context precision require improvement.

High context recall combined with lower context precision suggests
that relevant information may be retrieved alongside unnecessary
or less relevant context.

Potential improvement areas include retrieval filtering, reranking,
context selection and answer generation instructions. These are
hypotheses requiring controlled experiments, not validated fixes.

## 2. Eight-KPI Dashboard

| KPI | Result |
|---|---:|
| Task success rate | 0.8000 |
| Grounded response rate | 0.9252 |
| Hallucination rate proxy | 0.0748 |
| Retrieval hit rate | 0.6667 |
| Tool success rate | N/A |
| Cost per query (USD) | 0.000171 |
| Latency P50 (ms) | 184 |
| Latency P95 (ms) | 785 |
| Escalation rate | N/A |

Tool success becomes applicable with tool-enabled agents.
Escalation becomes applicable with human-in-the-loop workflows.

The hallucination metric is an unsupported-claim proxy rather than
a measured percentage of answers containing hallucinations.

## 3. Cache Performance

| Metric | Cache hit | Cache miss |
|---|---:|---:|
| Query count | 13 | 7 |
| Share of queries | 65% | 35% |
| Accuracy | 84.62% | 71.43% |
| Average latency (ms) | 184 | 785 |
| Average cost/query (USD) | 0.000041 | 0.000412 |

Observed differences within the controlled simulation:

- Cache-hit latency is approximately 76.56% lower.
- Cache-hit latency is approximately 4.27 times faster.
- Cache-hit cost is approximately 90.05% lower.
- Cache-hit accuracy is 13.19 percentage points higher.

The accuracy difference does not establish that caching causes
higher accuracy. Query difficulty and selection effects may differ
between cache-hit and cache-miss groups.

## 4. Persisted Operational Metrics

| Metric | Result |
|---|---:|
| Total records | 20 |
| Unique golden questions | 20 |
| Average latency (ms) | 394.35 |
| Minimum latency (ms) | 184 |
| Maximum latency (ms) | 785 |
| Total recorded cost (USD) | 0.003417 |
| Average cost/query (USD) | 0.000171 |

Operational metrics were independently extracted from the original
SQLite database and reconciled against notebook outputs.

All latency and cost values represent the offline simulation.

## 5. Seeded Failure Analysis

| Golden ID | Faithfulness | Failure category |
|---|---:|---|
| g005 | 0.318 | Retrieval miss |
| g015 | 0.556 | Multi-hop retrieval miss |
| g019 | 0.630 | Unsupported answer instead of abstention |

These three deliberately introduced failure cases produced the
lowest faithfulness scores.

Potential remediation:

- g005: Improve retrieval coverage and query matching.
- g015: Evaluate multi-hop retrieval and evidence aggregation.
- g019: Introduce evidence-sufficiency and abstention controls.

These remediation proposals have not yet been implemented or tested.

## 6. Judge Demonstration

| Response | Mean score | Task success |
|---|---:|---|
| Good | 3.00 | True |
| Bad | 3.33 | False |

A higher aggregate judge score does not necessarily indicate
successful task completion.

Critical correctness and grounding requirements should be enforced
independently of aggregate scoring.

## 7. Verification Status

- Notebook 1: 10/10 code cells executed, zero errors.
- Notebook 2: 12/12 code cells executed, zero errors.
- SQLite database: 20 records, integrity OK.
- Published evidence verification: 56/56 checks passed.
- Quality regression gates: 2/4 passed.

## 8. Recommended Next Actions

1. Connect the evaluation framework to the actual capstone pipeline.
2. Establish a live evaluation baseline.
3. Investigate answer relevance and context precision failures.
4. Persist quality metrics alongside operational metrics.
5. Expand golden dataset coverage.
6. Introduce automated regression comparisons across KB versions.
7. Extend evaluation to tool success and escalation when applicable.

## Evidence

Machine-readable baseline:

    week11/evidence/wk11-baseline.json

Automated verification:

    python week11/scripts/verify_w11.py
