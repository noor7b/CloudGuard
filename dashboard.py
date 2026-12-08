import streamlit as st
import pandas as pd
import subprocess
import sys
from analyzer import analyze_reports, load_report, REPORTS_DIR, BASE_DIR

st.set_page_config(
    page_title="CloudGuard",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ CloudGuard")
st.subheader("Automated Cloud Infrastructure Security Scanner")

if st.button("Run Security Scan", type="primary"):
    with st.spinner("Scanning infrastructure..."):
        result = subprocess.run(
            [sys.executable, str(BASE_DIR / "scanner.py")],
            cwd=BASE_DIR,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace"
        )

    if result.returncode == 0:
        st.success("Security scan completed successfully!")

        with st.expander("View Scan Logs"):
            st.code(result.stdout, language=None)

    else:
        st.error("Security scan failed.")
        st.code(result.stderr or result.stdout)
        st.stop()

try:
    analysis = analyze_reports()
    report = load_report("latest.json")

except (OSError, ValueError, KeyError, TypeError) as error:
    st.error(f"Unable to load security reports: {error}")
    st.stop()

before = analysis["before"]
latest = analysis["latest"]

passed = latest["passed"]
failed = latest["failed"]
total = passed + failed

st.divider()
st.header("Security Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Checks", total)
c2.metric("Passed Checks", passed)
c3.metric("Failed Checks", failed)
c4.metric("Pass Rate", f"{analysis['latest_rate']:.2f}%")

st.divider()
st.header("Before vs After Comparison")

comparison = pd.DataFrame({
    "Stage": ["Before", "Latest"],
    "Passed": [before["passed"], passed],
    "Failed": [before["failed"], failed]
})

st.bar_chart(
    comparison.set_index("Stage"),
    color=["#22c55e", "#ef4444"]
)

c1, c2 = st.columns(2)

reduction = analysis["reduction"]

c1.metric(
    "Failed Checks Reduction",
    f"{reduction:.2f}%" if reduction is not None else "N/A"
)

c2.metric(
    "Pass Rate Improvement",
    f"{analysis['rate_change']:.2f} pp"
)

st.caption("Scan results are indicators, not a guarantee of security.")

st.divider()
st.header("Security Findings")

findings = []

for check in report["results"]["failed_checks"]:
    findings.append({
        "Check ID": check["check_id"],
        "Description": check["check_name"],
        "Resource": check["resource"],
        "Status": "FAILED"
    })

if findings:
    st.dataframe(pd.DataFrame(findings), hide_index=True)
else:
    st.success("No failed checks found.")

st.divider()
st.header("Remediation Summary")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Fixed Issues", len(analysis["fixed"]))
c2.metric("Remaining Issues", len(analysis["remaining"]))
c3.metric("New Issues", len(analysis["new"]))
c4.metric("Unverified Issues", len(analysis["unverified"]))

with st.expander("View Fixed Issues"):
    for check_id, resource in analysis["fixed"]:
        st.write(f"{check_id} - {resource}")

st.divider()
st.header("Download Security Reports")

d1, d2 = st.columns(2)

d1.download_button(
    "Download Before Report",
    data=(REPORTS_DIR / "before.json").read_bytes(),
    file_name="before.json",
    mime="application/json"
)

d2.download_button(
    "Download Latest Report",
    data=(REPORTS_DIR / "latest.json").read_bytes(),
    file_name="latest.json",
    mime="application/json"
)