from __future__ import annotations

import json
from datetime import datetime, timezone
from typing import Any

import httpx
import streamlit as st

GENERAL_FILTERS = ["TAB_1_RESEARCH_DU_AN_GOC", "TAB_2_RESEARCH_NHA_QUANG_CAO_MO"]
FOREX_FILTERS = ["research forex"]


def _default_request_id() -> str:
    return f"ui-run-{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S')}"


def _branch_to_filters(branch: str, custom_filters: str) -> list[str]:
    if branch == "general":
        return GENERAL_FILTERS
    if branch == "forex":
        return FOREX_FILTERS
    if branch == "both":
        return GENERAL_FILTERS + FOREX_FILTERS

    parsed = [item.strip() for item in custom_filters.split(",") if item.strip()]
    return parsed if parsed else GENERAL_FILTERS + FOREX_FILTERS


def _post_run(api_base: str, payload: dict[str, Any]) -> tuple[bool, dict[str, Any]]:
    try:
        with httpx.Client(timeout=30.0) as client:
            resp = client.post(f"{api_base}/api/v1/pipeline/run-full", json=payload)
            data = resp.json() if resp.headers.get("content-type", "").startswith("application/json") else {}
            if resp.status_code >= 400:
                return False, {"status_code": resp.status_code, "error": data}
            return True, data
    except Exception as exc:  # noqa: BLE001
        return False, {"error": str(exc)}


def _get_run(api_base: str, run_id: str) -> tuple[bool, dict[str, Any]]:
    try:
        with httpx.Client(timeout=30.0) as client:
            resp = client.get(f"{api_base}/api/v1/pipeline/runs/{run_id}")
            data = resp.json() if resp.headers.get("content-type", "").startswith("application/json") else {}
            if resp.status_code >= 400:
                return False, {"status_code": resp.status_code, "error": data}
            return True, data
    except Exception as exc:  # noqa: BLE001
        return False, {"error": str(exc)}


def main() -> None:
    st.set_page_config(page_title="AGV3 Tool", page_icon="⚙️", layout="wide")

    st.title("AGV3 Pipeline Console")
    st.caption("Manual trigger for General / Forex branches with run tracking")

    if "last_run_id" not in st.session_state:
        st.session_state.last_run_id = ""

    with st.sidebar:
        st.header("Connection")
        api_base = st.text_input("API Base URL", value="http://127.0.0.1:3000")
        st.markdown("---")
        st.markdown("**Tips**")
        st.markdown("- Start API first: `python -m agv3.main`")
        st.markdown("- Then run UI: `streamlit run src/agv3/ui/dashboard.py`")

    st.subheader("Run Pipeline")
    with st.form("run_form", clear_on_submit=False):
        col1, col2, col3 = st.columns(3)
        request_id = col1.text_input("Request ID", value=_default_request_id())
        run_mode = col2.selectbox("Run Mode", ["AUTO_FULL", "MANUAL_GATE"], index=0)
        scope = col3.selectbox("Scope", ["FULL", "DELTA", "KEYS"], index=1)

        col4, col5 = st.columns(2)
        branch = col4.selectbox("Branch", ["general", "forex", "both", "custom"], index=2)
        source_filters_csv = col5.text_input(
            "Custom Source Filters (comma-separated)",
            value="TAB_1_RESEARCH_DU_AN_GOC,TAB_2_RESEARCH_NHA_QUANG_CAO_MO,research forex",
            disabled=branch != "custom",
        )

        keys_csv = st.text_input("Keys (comma-separated, optional)", value="")
        col6, col7 = st.columns(2)
        max_cases = col6.number_input("max_cases", min_value=1, max_value=100000, value=1000, step=1)
        stop_on_error = col7.checkbox("stop_on_error", value=False)

        submitted = st.form_submit_button("Run Full Pipeline", type="primary")

    if submitted:
        source_filters = _branch_to_filters(branch, source_filters_csv)
        keys = [item.strip() for item in keys_csv.split(",") if item.strip()]

        payload: dict[str, Any] = {
            "request_id": request_id,
            "run_mode": run_mode,
            "scope": scope,
            "source_filters": source_filters,
            "keys": keys,
            "options": {
                "max_cases": int(max_cases),
                "stop_on_error": stop_on_error,
            },
        }

        ok, result = _post_run(api_base, payload)
        if ok:
            run_id = str(result.get("run_id", ""))
            st.session_state.last_run_id = run_id
            st.success(f"Run started: {run_id}")
            st.json(result)
        else:
            st.error("Failed to start run")
            st.json(result)

    st.markdown("---")
    st.subheader("Run Status")

    col8, col9 = st.columns([3, 1])
    run_id_lookup = col8.text_input("Run ID", value=st.session_state.last_run_id)
    refresh = col9.button("Refresh Status")

    if refresh and run_id_lookup.strip():
        ok, result = _get_run(api_base, run_id_lookup.strip())
        if ok:
            st.success(f"Current status: {result.get('status')}")
            stages = result.get("stages", [])
            if isinstance(stages, list):
                st.write("Stages")
                st.table(stages)
            st.write("Raw")
            st.code(json.dumps(result, indent=2, ensure_ascii=False), language="json")
        else:
            st.error("Failed to fetch run status")
            st.json(result)


if __name__ == "__main__":
    main()
