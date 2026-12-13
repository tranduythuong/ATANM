import json
import urllib.parse
import urllib.request
from pathlib import Path

BASE_URL = "http://127.0.0.1:3000"
ROOT = Path(__file__).resolve().parents[2]
RESULTS_PATH = ROOT / "experiments" / "results" / "flag-verification.json"

FLAGS = [
    "purell-token{gu4u_of_exf1l}",
    "purell-token{scr7ptl355_m3n4c3}",
    "purell-token{XSS_IS_UNSTOPPABLE_RAHHHH}",
    "purell-token{a_l7l_b7t_0f_m00t4t70n}",
    "purell-token{html_7s_m4lf0rmed_bu7_no7_u}",
    "purell-token{wh3n_th3_imp0st4_i5_5u5_bu7_th3r35_n0_sp4c3}",
    "purell-token{y0u_4r3_th3_0n3_wh0_c4ll5}",
]


def verify(value: str) -> dict:
    url = f"{BASE_URL}/flag?{urllib.parse.urlencode({'flag': value})}"
    with urllib.request.urlopen(url, timeout=10) as response:
        return {
            "http_status": response.status,
            "flag": value,
            "body": response.read().decode("utf-8"),
        }


def main() -> int:
    results = [verify(value) for value in FLAGS]
    testing = verify("purell-token{xss_guru_0}")
    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    RESULTS_PATH.write_text(
        json.dumps(
            {"real_flags": results, "testing_token": testing},
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    print(json.dumps({"real_flags": results, "testing_token": testing}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
