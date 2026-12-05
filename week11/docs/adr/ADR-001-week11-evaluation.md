# ADR-001 — RAG Evaluation Architecture

## Status

Proposed for capstone integration.

The offline evaluation approach has been demonstrated in the
Week 11 lab. Production and live capstone adoption remain pending.

## Context

Previous weeks introduced document ingestion, vector retrieval,
hybrid search, reranking, semantic caching and knowledge lifecycle.

A consistent evaluation framework is required to determine whether
these architectural changes improve answer quality, retrieval
effectiveness and operational performance.

## Decision 1 — Separate Retrieval and Generation Evaluation

Evaluate retrieval using context precision and context recall.
Evaluate generation using faithfulness and answer relevance.

### Alternatives

- Evaluate only final answer correctness.
- Evaluate retrieval and generation independently.

### Rationale

Final answer correctness alone does not adequately isolate
retrieval failures from generation failures.

### Trade-offs

More metrics increase evaluation complexity but improve
diagnostic visibility.

## Decision 2 — Use Offline and Live Evaluation Modes

Use deterministic offline proxies for repeatable regression checks.
Use live RAGAS and model-based evaluation for additional validation.

### Alternatives

- Offline evaluation only.
- Live evaluation only.
- Combined offline and live evaluation.

### Rationale

Offline evaluation is inexpensive and repeatable.
Live evaluation provides additional evidence of real-model behavior.

### Trade-offs

Offline proxies may not capture semantic correctness adequately.
Live evaluation introduces cost, latency and scoring variability.

### Validation Status

Offline evaluation completed.
Live RAGAS evaluation remains unverified.

## Decision 3 — Enforce Explicit Quality Gates

Use independently configured thresholds for critical metrics.

Current thresholds:

- Faithfulness: 0.85.
- Answer relevance: 0.85.
- Context precision: 0.75.
- Context recall: 0.80.

For judge-based task success, enforce critical correctness and
grounding requirements rather than relying on the mean score alone.

### Rationale

A high aggregate score can conceal a critical quality failure.

### Trade-offs

Strict gates can block otherwise acceptable responses.
Thresholds require calibration against business requirements
and representative evaluation data.

### Current Evidence

Two of four RAG quality gates passed.
The judge demonstration showed that a response with a higher
mean score could still fail task success.

## Decision 4 — Version Evaluation Evidence

Associate evaluation results with:

- Evaluation run identifier.
- Knowledge-base version.
- Golden question identifier.
- Evaluation mode.

### Rationale

Versioning enables traceability and meaningful comparisons
between evaluation runs.

### Current Implementation

The lab SQLite database stores run label, KB version, golden ID,
cache-hit indicator, latency, cost and creation timestamp.

The composite primary key is run_label plus golden_id.

### Identified Gap

Answer-quality metrics are not persisted in the original
evaluation database.

### Proposed Enhancement

Persist per-question quality scores and operational metrics
against a common evaluation run identifier.

Also record model version, retrieval configuration, evaluator
version and dataset version for reproducibility.

## Decision 5 — Evaluate Cache Quality and Performance

Measure cache-hit rate, latency, cost and answer accuracy
separately for cache hits and misses.

### Rationale

A high cache-hit rate is insufficient if cached responses
are inaccurate, stale or incorrectly matched.

### Trade-offs

Additional instrumentation increases monitoring complexity
but reduces the risk of optimizing cost at the expense of quality.

### Current Evidence

The offline simulation produced a 65% cache-hit rate,
with lower recorded latency and cost for cache hits.

These values do not establish live production performance.

## Decision 6 — Preserve Abstention as a Quality Requirement

When retrieved evidence is insufficient, the pipeline should
avoid generating unsupported answers.

### Proposed Design

Introduce an evidence-sufficiency decision before generation
and an appropriate abstention path.

### Rationale

The g019 seeded failure demonstrates the need to evaluate
unsupported answers and graceful refusal.

### Trade-offs

Overly conservative evidence thresholds can cause false
abstentions for otherwise answerable questions.

### Validation Status

Proposed enhancement. Not implemented or validated in Week 11.

## Decision 7 — Separate Evidence Integrity from RAG Quality

Maintain machine-readable baseline evidence and an automated
consistency verification script.

### Rationale

Successful execution and internally consistent reporting
must not be confused with successful RAG quality evaluation.

### Current Evidence

- Evidence verification: 56/56 passed.
- RAG quality regression gates: 2/4 passed.

## Consequences

### Benefits

- Better diagnostic visibility.
- Repeatable baseline verification.
- Explicit quality requirements.
- Improved traceability.
- Foundation for future agent evaluation.

### Risks and Limitations

- Small golden dataset.
- Offline proxies may differ from live evaluation results.
- Incomplete quality metric persistence.
- Potential false abstentions.
- Live evaluation cost and variability.
- Capstone pipeline integration remains pending.

## Follow-up Work

Validate these decisions against the actual Week 10 capstone
pipeline before treating them as implemented production controls.
