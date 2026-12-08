import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
REPORTS_DIR = BASE_DIR / "reports"


def load_report(filename):
    with open(REPORTS_DIR / filename, encoding="utf-8-sig") as file:
        return json.load(file)


def pass_rate(summary):
    total = summary["passed"] + summary["failed"]
    return summary["passed"] / total * 100 if total else 0


def get_checks(report, status):
    return {
        (check["check_id"], check["resource"])
        for check in report["results"][status]
    }


def analyze_reports():
    before = load_report("before.json")
    latest = load_report("latest.json")

    before_summary = before["summary"]
    latest_summary = latest["summary"]

    before_failed = get_checks(before, "failed_checks")
    latest_failed = get_checks(latest, "failed_checks")
    latest_passed = get_checks(latest, "passed_checks")

    fixed = before_failed & latest_passed
    remaining = before_failed & latest_failed
    new = latest_failed - before_failed
    unverified = before_failed - fixed - remaining

    before_rate = pass_rate(before_summary)
    latest_rate = pass_rate(latest_summary)

    reduction = None

    if before_summary["failed"] > 0:
        reduction = (
            (before_summary["failed"] - latest_summary["failed"])
            / before_summary["failed"] * 100
        )

    return {
        "before": before_summary,
        "latest": latest_summary,
        "before_rate": before_rate,
        "latest_rate": latest_rate,
        "rate_change": latest_rate - before_rate,
        "reduction": reduction,
        "fixed": sorted(fixed),
        "remaining": sorted(remaining),
        "new": sorted(new),
        "unverified": sorted(unverified)
    }


if __name__ == "__main__":
    analysis = analyze_reports()

    print("===== CloudGuard Analysis =====")

    print("\nBefore Pass Rate:",
          round(analysis["before_rate"], 2), "%")

    print("Latest Pass Rate:",
          round(analysis["latest_rate"], 2), "%")

    print("Pass Rate Change:",
          round(analysis["rate_change"], 2),
          "percentage points")

    reduction = analysis["reduction"]

    print("Failed Checks Reduction:",
          f"{reduction:.2f}%" if reduction is not None else "N/A")

    for label, key in [
        ("Fixed Issues", "fixed"),
        ("Remaining Issues", "remaining"),
        ("New Issues", "new"),
        ("Unverified Issues", "unverified")
    ]:
        print(f"\n{label}:", len(analysis[key]))

        for check_id, resource in analysis[key]:
            print(check_id, "-", resource)