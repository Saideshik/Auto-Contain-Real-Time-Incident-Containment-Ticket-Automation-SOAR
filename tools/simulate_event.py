import argparse, json, uuid
from datetime import datetime, timezone
from autocontain.orchestrator import run_event

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--type", required=True, help="event type, e.g., suspicious_console_login or ec2_compromise")
    ap.add_argument("--user", default="alice")
    ap.add_argument("--ip", default="203.0.113.50")
    ap.add_argument("--resource_id", default="i-0123456789abcdef0")
    ap.add_argument("--attacker_ip", default="198.51.100.77")
    args = ap.parse_args()

    evt = {
        "event_id": f"evt-{uuid.uuid4()}",
        "type": args.type,
        "severity": "high",
        "user": args.user,
        "ip": args.ip,
        "resource_id": args.resource_id,
        "attacker_ip": args.attacker_ip,
        "source": "simulator",
        "ts": datetime.now(timezone.utc).isoformat()
    }
    result = run_event(evt)
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
