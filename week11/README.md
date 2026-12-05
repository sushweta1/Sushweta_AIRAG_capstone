# Week 11 — RAG Evaluation and Performance Metrics

## Objective

Establish a measurable evaluation framework for RAG applications
covering retrieval quality, generation quality, task success,
operational performance, caching and regression testing.

## Connection to Previous Weeks

- Week 6: End-to-end RAG pipeline and evaluation.
- Week 7: Vector search and retrieval experiments.
- Week 8: Document ingestion, PII redaction and evaluation.
- Week 9: Hybrid retrieval and reranking.
- Week 10: Semantic caching and knowledge lifecycle.
- Week 11: Quality measurement, KPI tracking and regression gates.

Week 11 introduces the evaluation layer needed to assess the
effectiveness of architectural decisions made in earlier weeks.

## Lab Activities Completed

- Golden dataset creation and schema validation.
- Evaluation coverage across happy, harder and edge cases.
- Offline-proxy evaluation of four RAG quality metrics.
- Identification of deliberately seeded failure scenarios.
- LLM-as-judge scoring demonstration.
- Eight-KPI dashboard generation.
- Cache-hit and cache-miss performance comparison.
- SQLite persistence of operational evaluation metrics.
- Quality threshold and regression gate evaluation.
- Automated verification of consolidated baseline evidence.

## Verified Results

| Metric | Result |
|---|---:|
| Golden questions | 20 |
| Faithfulness | 0.925 |
| Answer relevance | 0.731 |
| Context precision | 0.667 |
| Context recall | 0.944 |
| Task success rate | 80% |
| Grounded response rate | 92.52% |
| Hallucination proxy | 7.48% |
| Retrieval hit rate | 66.67% |
| Cache-hit rate | 65% |
| P50 latency | 184 ms |
| P95 latency | 785 ms |
| Average cost/query | USD 0.000171 |
| Evidence verification | 56/56 passed |
| Quality regression gates | 2/4 passed |

Evaluation mode: offline-proxy.
KB version: v2.w10.
Run label: wk11-baseline.

## Repository Structure

    week11/
    |-- .gitignore
    |-- README.md
    |-- docs/
    |   |-- adr/
    |   |   `-- ADR-001-week11-evaluation.md
    |   |-- kpi/
    |   |   `-- wk11-snapshot.md
    |   `-- runbooks/
    |       `-- week11-evaluation.md
    |-- evidence/
    |   |-- wk11-baseline.json
    |   `-- verification-report.md
    `-- scripts/
        `-- verify_w11.py

## Verify Published Evidence

From the repository root:

    python week11/scripts/verify_w11.py

Expected result:

    Verification checks: 56/56 passed
    Failed verification checks: 0
    Recorded quality gates: 2/4 passed
    RESULT: BASELINE EVIDENCE VERIFIED

The verification script uses only Python standard-library modules.
It does not require API credentials or a vector database.

## Completion Status

| Activity | Status |
|---|---|
| Offline lab execution | Complete |
| Operational KPI verification | Complete |
| Quality KPI verification | Complete |
| Baseline evidence creation | Complete |
| Automated evidence verification | Complete |
| Live RAGAS evaluation | Pending |
| Live LLM judge validation | Pending |
| Integration with Week 10 custom pipeline | Pending |
| All quality regression gates passing | Not achieved |

## Limitations

The published baseline represents a controlled offline lab.
Latency and cost values are simulated rather than independently
measured production performance.

Quality metrics are offline proxies, not live RAGAS results.

The original trainer notebooks, golden dataset, raw SQLite database
and assignment solutions are excluded pending publication approval.

Successful evidence verification does not imply that the evaluated
RAG pipeline has passed all quality gates.
