import json
import urllib.parse
import urllib.request

BASE_URL = "http://127.0.0.1:3001"

CASES = [
    ("script-tag", "<script>window.__patched_marker=1</script>"),
    ("onerror", "<img src=x onerror=\"window.__patched_marker=1\">"),
    ("svg", "<svg onload=\"window.__patched_marker=1\"></svg>"),
    ("mutation-script", "<scriscriptpt>window.__patched_marker=1</scriscriptpt>"),
    ("valid-bold", "<strong>safe</strong>"),
]

def fetch(payload):
    url = BASE_URL + "/level/start?" + urllib.parse.urlencode({"html": payload})
    with urllib.request.urlopen(url, timeout=10) as response:
        return response.status, response.read().decode("utf-8")

def main():
    results = []
    for name, payload in CASES:
        status, body = fetch(payload)
        has_script = "<script" in body.lower()
        has_onerror = "onerror" in body.lower()
        has_onload = "onload" in body.lower()
        has_svg = "<svg" in body.lower()
        has_valid = "<strong>safe</strong>" in body
        passed = (
            status == 200
            and not has_script
            and not has_onerror
            and not has_onload
            and not has_svg
            and (name != "valid-bold" or has_valid)
        )
        results.append({"name": name, "passed": passed, "http_status": status})
    print(json.dumps(results, indent=2))
    return 0 if all(item["passed"] for item in results) else 1

if __name__ == "__main__":
    raise SystemExit(main())
