import json
from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Network Test Dashboard", page_icon="🌐", layout="wide")
st.title("🌐 Network Testing & Automation Dashboard")
st.caption("Results are read from reports/summary.json. Run the test suite to refresh them.")

report_path = Path("reports/summary.json")
if not report_path.exists():
    st.warning("No report found yet. From the project root, run: python run_tests.py")
    st.stop()

try:
    report = json.loads(report_path.read_text(encoding="utf-8"))
except (OSError, json.JSONDecodeError) as exc:
    st.error(f"Could not read report: {exc}")
    st.stop()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total tests", report.get("total", 0))
c2.metric("Passed", report.get("passed", 0))
c3.metric("Failed", report.get("failed", 0))
c4.metric("Skipped", report.get("skipped", 0))

st.subheader("Execution details")
st.write(f"**Started:** {report.get('started_at', 'N/A')}")
st.write(f"**Finished:** {report.get('finished_at', 'N/A')}")
st.write(f"**Duration:** {report.get('duration_seconds', 0)} seconds")
st.write(f"**Process exit code:** {report.get('exit_code', 'N/A')}")

tests = report.get("tests", [])
if tests:
    frame = pd.DataFrame(tests)
    if "outcome" in frame.columns:
        st.subheader("Test outcomes")
        st.bar_chart(frame["outcome"].value_counts())
    st.subheader("Test case details")
    st.dataframe(frame, use_container_width=True, hide_index=True)
    csv = frame.to_csv(index=False).encode("utf-8")
    st.download_button("Download test details (CSV)", csv,
                       file_name="network-test-details.csv", mime="text/csv")
else:
    st.info(report.get("note", "No individual test results are available."))

st.subheader("How to refresh")
st.code("python run_tests.py\nstreamlit run dashboard/app.py", language="bash")
