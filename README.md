# Auto-Contain — Real-Time Incident Containment & Ticket Automation (SOAR)

**Goal:** Extend your Adaptive Threat Detection Pipeline with **response automation**, **ticketing**, and a **live dashboard**.

## Features
- Event-driven **orchestrator** that reads alert events (JSON) and runs **playbooks**.
- **Auto-containment** stubs:
  - Isolate EC2 via **AWS SSM / Lambda** (stubbed)
  - Disable user via **Okta API** (stubbed)
  - Block IP on **pfSense** or **AWS NACL** (stubbed)
- **Ticketing**: Create/close incidents in **ServiceNow** (stubbed; swap for TheHive/JIRA).
- **Dashboard (Streamlit)**: Active incidents, SLA timers, and response metrics.
- **DRY_RUN** mode to test without hitting real APIs.

> This is a starter framework with clean interfaces so you can replace stubs with real calls as you gain credentials.

## Quickstart

```bash
# 1) Clone & setup
python -m venv .venv && source .venv/bin/activate  # (Windows: .venv\Scripts\activate)
pip install -r requirements.txt
cp .env.example .env  # edit values as needed

# 2) Simulate an alert (dry-run)
python tools/simulate_event.py --type suspicious_console_login --user alice --ip 203.0.113.50

# 3) View dashboard
streamlit run dashboard/app.py
```

## Repo Structure
```
src/autocontain/
  actions/
    aws.py         # EC2 isolate
    okta.py        # disable user
    firewall.py    # pfSense / AWS NACL block
  tickets/
    servicenow.py  # create/close ticket
  config.py        # config loader & logger
  orchestrator.py  # main event processor
playbooks/
  playbooks.yml     # map event types -> actions
tools/
  simulate_event.py # feed sample events into orchestrator
dashboard/
  app.py            # Streamlit dashboard for live incidents
data/
  incidents.jsonl   # append-only log (created at runtime)
tests/
  test_orchestrator.py
```

## Event Model (example)
```json
{
  "event_id": "evt-123",
  "type": "suspicious_console_login",
  "severity": "high",
  "user": "alice",
  "ip": "203.0.113.50",
  "resource_id": "i-0123456789abcdef0",
  "source": "splunk",
  "ts": "2025-10-19T10:22:00Z"
}
```

## Adding a New Playbook
1. Add a new rule in `playbooks/playbooks.yml` with `when.type` and `then.actions`.
2. Implement any missing action in `src/autocontain/actions/`.
3. Re-run the simulator to test in **DRY_RUN**.
