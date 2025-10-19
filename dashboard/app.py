import streamlit as st
import json, os
from datetime import datetime, timezone

st.set_page_config(page_title="Auto-Contain Dashboard", layout="wide")
st.title("🔒 Auto-Contain — Incident Dashboard")


log_path = os.getenv("INCIDENT_LOG_PATH", "data/incidents.jsonl")

incidents = []
if os.path.exists(log_path):
    with open(log_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                incidents.append(json.loads(line))
            except Exception:
                pass

st.caption(f"Loaded {len(incidents)} incident records from {log_path}")

cols = st.columns([2,2,2,2])
with cols[0]:
    st.metric("Total Incidents", len(incidents))
with cols[1]:
    auto_closed = sum(1 for i in incidents if any(a.get("action") == "close" for a in i.get("actions", [])))
    st.metric("Auto-Closed", auto_closed)
with cols[2]:
    blocked = sum(1 for i in incidents for a in i.get("actions", []) if a.get("action") == "firewall.block_ip")
    st.metric("IPs Blocked", blocked)
with cols[3]:
    isolated = sum(1 for i in incidents for a in i.get("actions", []) if a.get("action") == "aws.isolate_ec2_instance")
    st.metric("EC2 Isolated", isolated)

st.subheader("Recent Incidents")
for inc in reversed(incidents[-50:]):  # show last 50
    with st.expander(f"{inc['incident_id']} — {inc['event'].get('type')} — {inc['event'].get('severity')}"):
        st.json(inc)
