from __future__ import annotations

import json
import urllib.parse
import urllib.request
from pathlib import Path

BASE_URL = "http://127.0.0.1:3000"
ROOT = Path(__file__).resolve().parents[2]
CASES_PATH = ROOT / "experiments" / "test-cases" / "test-cases.json"
RESULTS_PATH = ROOT / "experiments" / "results" / "test-results.json"


def fetch_level(level: str, html: str) -> tuple[int, str]:
    query = urllib.parse.urlencode({"html": html})
    request = urllib.request.Request(f"{BASE_URL}/level/{level}?{query}")
    with urllib.request.urlopen(request, timeout=10) as response:
        return response.status, response.read().decode("utf-8")


def main() -> int:
    cases = json.loads(CASES_PATH.read_text(encoding="utf-8"))
    results = []
    for case in cases:
        try:
            status, body = fetch_level(case["level"], case["payload"])
            marker_present = case["payload"] in body if case["id"] == "TC-001" else None
            nuh_uh = "nuh-uh" in body
            results.append({
                "id": case["id"],
                "level": case["level"],
                "purpose": case["purpose"],
                "http_status": status,
                "payload": case["payload"],
                "marker_present": marker_present,
                "nuh_uh": nuh_uh,
                "passed": status == 200,
            })
        except Exception as exc:
            results.append({
                "id": case["id"],
                "level": case["level"],
                "error": str(exc),
                "passed": False,
            })

    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    RESULTS_PATH.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(results, indent=2, ensure_ascii=True))
    return 0 if all(result["passed"] for result in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
