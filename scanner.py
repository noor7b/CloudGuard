import subprocess
import sys
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
REPORTS_DIR = BASE_DIR / "reports"
REPORT = REPORTS_DIR / "latest.json"
TEMP_REPORT = REPORTS_DIR / "temporary.json"


def run_scan():
    print("===== CloudGuard Automated Scanner =====")
    print("Starting security scan...", flush=True)

    try:
        REPORTS_DIR.mkdir(exist_ok=True)

        if TEMP_REPORT.exists():
            TEMP_REPORT.unlink()

        command = [
            sys.executable,
            str(BASE_DIR / ".venv" / "Scripts" / "checkov"),
            "-d", str(BASE_DIR / "terraform"),
            "--framework", "terraform",
            "-o", "cli",
            "-o", "json",
            "--output-file-path",
            f"console,{TEMP_REPORT}"
        ]

        result = subprocess.run(command, cwd=BASE_DIR)

        if result.returncode not in (0, 1):
            raise RuntimeError("Checkov execution failed.")

        with TEMP_REPORT.open(encoding="utf-8-sig") as file:
            data = json.load(file)

        summary = data["summary"]
        results = data["results"]

        if summary["parsing_errors"] > 0:
            raise RuntimeError("Terraform parsing errors detected.")

        if summary["resource_count"] == 0:
            raise RuntimeError("No resources scanned.")

        if len(results["passed_checks"]) != summary["passed"]:
            raise ValueError("Incomplete passed checks.")

        if len(results["failed_checks"]) != summary["failed"]:
            raise ValueError("Incomplete failed checks.")

        TEMP_REPORT.replace(REPORT)

        print("\nReport saved:", REPORT.name)
        print("Passed:", summary["passed"])
        print("Failed:", summary["failed"])

        return 0

    except (OSError, ValueError, KeyError, TypeError, RuntimeError) as error:
        print("CloudGuard Error:", error)
        return 1


if __name__ == "__main__":
    sys.exit(run_scan())