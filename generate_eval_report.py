
import json
import io

from pathlib import Path
from datetime import datetime, timezone
from contextlib import redirect_stdout

# Reuse our existing evaluation engine
with redirect_stdout(io.StringIO()):
    from evaluate_pipeline import (
        test_cases,
        evaluate_question
    )

results = []

for test_id, question, expected_status, expected_count in test_cases:

    status, count, complete = evaluate_question(question)

    passed = (
        status == expected_status
        and count == expected_count
        and complete
    )

    results.append({
        "test_id": test_id,
        "question": question,
        "expected_status": expected_status,
        "actual_status": status,
        "expected_count": expected_count,
        "actual_count": count,
        "completeness_check": complete,
        "result": "PASS" if passed else "FAIL"
    })

total = len(results)
passed = sum(r["result"] == "PASS" for r in results)
failed = total - passed

report = {
    "project": "TN Scheme Connect AI",
    "version": "0.1.0",
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "evaluation_mode": "Local retrieval and simulated LLM",
    "total_tests": total,
    "passed": passed,
    "failed": failed,
    "pass_rate": round(passed / total * 100, 2),
    "paid_api_calls": 0,
    "results": results
}

# Create a local reports folder
folder = Path("reports")
folder.mkdir(exist_ok=True)

# Generate JSON report
json_path = folder / "evaluation_report.json"

json_path.write_text(
    json.dumps(report, indent=4),
    encoding="utf-8"
)

# Generate Markdown report
lines = [
    "# TN Scheme Connect AI - Evaluation Report",
    "",
    f"Version: {report['version']}",
    f"Generated: {report['timestamp']}",
    "",
    "## Evaluation Summary",
    "",
    f"- Total tests: {total}",
    f"- Passed: {passed}",
    f"- Failed: {failed}",
    f"- Pass rate: {report['pass_rate']}%",
    "- Paid API calls: 0",
    "",
    "## Test Results",
    "",
    "| Test ID | Expected | Actual | Result |",
    "|---|---|---|---|"
]

for r in results:
    lines.append(
        f"| {r['test_id']} | "
        f"{r['expected_status']} ({r['expected_count']}) | "
        f"{r['actual_status']} ({r['actual_count']}) | "
        f"{r['result']} |"
    )

lines.extend([
    "",
    "## Known Limitations",
    "",
    "- Local JSON retrieval is used.",
    "- LLM responses are simulated during evaluations.",
    "- Live Neo4j connectivity remains blocked by TLS.",
    "- Results apply only to the defined test cases."
])

md_path = folder / "evaluation_report.md"

md_path.write_text(
    "\n".join(lines),
    encoding="utf-8"
)

print("--- EVALUATION REPORT GENERATED ---")
print("Total tests:", total)
print("Passed:", passed)
print("Failed:", failed)
print("Pass rate:", report["pass_rate"], "%")
print("JSON report:", json_path)
print("Markdown report:", md_path)
print("Paid API calls: 0")
