import json
from autocontain.orchestrator import run_event

def test_suspicious_console_login():
    evt = {
        "event_id": "evt-test-1",
        "type": "suspicious_console_login",
        "severity": "high",
        "user": "alice",
        "ip": "203.0.113.50",
        "source": "pytest"
    }
    res = run_event(evt)
    assert res["event"]["type"] == "suspicious_console_login"
    assert any(a.get("action") == "okta.disable_user" for a in res["actions"])

def test_ec2_compromise():
    evt = {
        "event_id": "evt-test-2",
        "type": "ec2_compromise",
        "severity": "critical",
        "resource_id": "i-0123456789abcdef0",
        "attacker_ip": "198.51.100.77",
        "source": "pytest"
    }
    res = run_event(evt)
    acts = [a.get("action") for a in res["actions"]]
    assert "aws.isolate_ec2_instance" in acts
    assert "firewall.block_ip" in acts
