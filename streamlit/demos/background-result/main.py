"""Watch one local report without starting its worker on a Streamlit rerun."""

import json
from pathlib import Path

import streamlit as st

report = Path(__file__).with_name("result.json")


@st.fragment(run_every=2)
def wait_for_result():
    st.button("Check now")
    if report.is_file():
        # A full rerun removes this fragment and its timer.
        st.rerun()
    st.info("Waiting for result.json. You can close this tab and come back.")


st.title("Background report")
try:
    data = json.loads(report.read_text(encoding="utf-8"))
except FileNotFoundError:
    wait_for_result()
except (OSError, ValueError):
    st.error("Cannot read the report. Check the worker output and reload.")
else:
    st.success("Report ready")
    st.json(data)
