"""Validate the integrity and consistency of Week 11 baseline evidence.

This script validates recorded offline evaluation results.
It does not execute RAGAS or measure live RAG performance.
"""

import json
import math
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
BASELINE = BASE_DIR / "evidence" / "wk11-baseline.json"

results = []


def check(name, condition):
    results.append(bool(condition))
    status = "PASS" if condition else "FAIL"
    print(f"[{status}] {name}")


def close(a, b, tolerance=0.0001):
    return math.isclose(a, b, rel_tol=0, abs_tol=tolerance)


def main():

    print("=" * 65)
    print("WEEK 11 BASELINE EVIDENCE VERIFICATION")
    print("=" * 65)

    if not BASELINE.is_file():
        print("[FAIL] Baseline evidence file not found")
        return 1

    try:
        data = json.loads(BASELINE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"[FAIL] Unable to read baseline: {exc}")
        return 1

    check("Baseline JSON is readable", True)

    dataset = data["dataset"]
    quality = data["quality_metrics"]
    gates = data["regression_gates"]
    kpi = data["kpi_dashboard"]
    cache = data["cache_performance"]
    ops = data["operational_metrics"]
    execution = data["execution_verification"]
    completion = data["completion_status"]

    print("\n--- Run metadata ---")

    check("Week number is 11", data["week"] == 11)
    check("Run label is wk11-baseline",
          data["run_label"] == "wk11-baseline")
    check("KB version is v2.w10",
          data["kb_version"] == "v2.w10")
    check("Evaluation mode is offline-proxy",
          data["evaluation_mode"] == "offline-proxy")

    print("\n--- Golden dataset ---")

    n = dataset["total_questions"]

    check("Golden dataset contains 20 questions", n == 20)

    check("Dataset categories sum to total",
          dataset["happy_path"]
          + dataset["harder"]
          + dataset["edge"] == n)

    check("Persisted records match dataset size",
          ops["persisted_records"] == n)

    check("Unique golden questions match dataset size",
          ops["unique_golden_questions"] == n)

    print("\n--- Quality metrics ---")

    expected = {
        "faithfulness": 0.925,
        "answer_relevance": 0.731,
        "context_precision": 0.667,
        "context_recall": 0.944
    }

    for name, value in expected.items():
        check(f"{name} matches verified baseline",
              close(quality[name], value))

        check(f"{name} is within valid range",
              0 <= quality[name] <= 1)

    print("\n--- Regression gates ---")

    expected_thresholds = {
        "faithfulness": 0.85,
        "answer_relevance": 0.85,
        "context_precision": 0.75,
        "context_recall": 0.80
    }

    for name, gate in gates.items():

        check(f"{name}: actual matches quality metric",
              close(gate["actual"], quality[name]))

        check(f"{name}: threshold matches baseline",
              close(gate["threshold"],
                    expected_thresholds[name]))

        expected_pass = gate["actual"] >= gate["threshold"]

        check(f"{name}: gate status is consistent",
              gate["passed"] == expected_pass)

    passed = sum(g["passed"] for g in gates.values())

    check("Exactly two of four quality gates passed",
          passed == 2 and len(gates) == 4)

    check("Overall gate status is consistent",
          completion["all_regression_gates_passed"]
          == all(g["passed"] for g in gates.values()))

    print("\n--- KPI consistency ---")

    check("Task success rate is 80%",
          close(kpi["task_success_rate"], 0.8))

    check("Grounded and hallucination proxies sum to 1",
          close(kpi["grounded_response_rate"]
                + kpi["hallucination_rate_proxy"], 1))

    check("Tool success rate is not applicable",
          kpi["tool_success_rate"] is None)

    check("Escalation rate is not applicable",
          kpi["escalation_rate"] is None)

    print("\n--- Cache and operational metrics ---")

    hits = cache["cache_hits"]
    misses = cache["cache_misses"]

    check("Cache hits and misses sum to total",
          hits + misses == n)

    check("Cache hit rate is consistent",
          close(cache["cache_hit_rate"], hits / n))

    weighted_accuracy = (
        hits * cache["cache_hit_accuracy"]
        + misses * cache["cache_miss_accuracy"]
    ) / n

    check("Weighted cache accuracy matches task success",
          close(weighted_accuracy,
                kpi["task_success_rate"]))

    weighted_latency = (
        hits * cache["cache_hit_avg_latency_ms"]
        + misses * cache["cache_miss_avg_latency_ms"]
    ) / n

    check("Weighted latency matches persisted average",
          close(weighted_latency,
                ops["average_latency_ms"]))

    check("Average cost matches total cost per record",
          close(
              ops["total_cost_usd"] / n,
              ops["average_cost_per_query_usd"],
              tolerance=0.0000005
          ))

    check("Dashboard cost matches operational cost",
          close(
              kpi["cost_per_query_usd"],
              ops["average_cost_per_query_usd"],
              tolerance=0.0000005
          ))

    check("P50 and P95 are correctly ordered",
          ops["minimum_latency_ms"]
          <= kpi["latency_p50_ms"]
          <= kpi["latency_p95_ms"]
          <= ops["maximum_latency_ms"])

    check("Recorded SQLite integrity status is OK",
          ops["sqlite_integrity"] == "ok")

    print("\n--- Seeded failures ---")

    failures = data["seeded_failures"]

    check("Three seeded failure cases recorded",
          len(failures) == 3)

    check("Expected seeded failure IDs are present",
          {f["golden_id"] for f in failures}
          == {"g005", "g015", "g019"})

    check("Seeded failures score below aggregate faithfulness",
          all(f["faithfulness"] < quality["faithfulness"]
              for f in failures))

    print("\n--- Notebook execution ---")

    for name, notebook in execution.items():

        check(f"{name}: all code cells executed",
              notebook["code_cells"]
              == notebook["executed_cells"])

        check(f"{name}: no execution errors",
              notebook["errors"] == 0)

    print("\n--- Completion and limitations ---")

    check("Offline lab completion recorded",
          completion["offline_lab_completed"] is True)

    check("Operational metric verification recorded",
          completion["operational_metrics_verified"] is True)

    check("Quality metric verification recorded",
          completion["quality_metrics_verified"] is True)

    check("Live RAGAS not claimed as validated",
          completion["live_ragas_validated"] is False)

    check("Live LLM judge not claimed as validated",
          completion["live_llm_judge_validated"] is False)

    check("Week 10 integration not claimed as validated",
          completion["week10_capstone_integration_validated"]
          is False)

    print("\n" + "=" * 65)

    total = len(results)
    successful = sum(results)
    failed = total - successful

    print(f"Verification checks: {successful}/{total} passed")
    print(f"Failed verification checks: {failed}")
    print(f"Recorded quality gates: {passed}/{len(gates)} passed")

    if failed:
        print("RESULT: BASELINE EVIDENCE VERIFICATION FAILED")
        return 1

    print("RESULT: BASELINE EVIDENCE VERIFIED")
    print("NOTE: Evidence verification is not live RAG evaluation.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
