import uuid, yaml, json
from datetime import datetime, timezone
from .config import log_incident, utc_now_iso
from .actions.aws import isolate_ec2_instance
from .actions.okta import disable_user
from .actions.firewall import block_ip
from .tickets import servicenow

ACTION_MAP = {
    "isolate_ec2": isolate_ec2_instance,
    "disable_user": disable_user,
    "block_ip": block_ip,
}

def _load_playbooks(path: str = "playbooks/playbooks.yml") -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def run_event(event: dict, playbook_path: str = "playbooks/playbooks.yml") -> dict:
    """Route event to actions based on playbook rules."""
    playbooks = _load_playbooks(playbook_path)
    event_type = event.get("type")
    matching = [p for p in playbooks.get("playbooks", []) if p.get("when", {}).get("type") == event_type]

    results = []
    ticket = None
    if not matching:
        results.append({"info": f"No playbook for type={event_type}"})
    else:
        # Create a ticket first
        ticket = servicenow.create_ticket(summary=f"Auto-Contain: {event_type}", details=event)

        for pb in matching:
            for action in pb.get("then", {}).get("actions", []):
                name = action.get("name")
                args = action.get("args", {})
                fn = ACTION_MAP.get(name)
                if not fn:
                    results.append({"error": f"Unknown action: {name}"})
                    continue

                # map args from event if value like "$event.user"
                call_args = {}
                for k, v in args.items():
                    if isinstance(v, str) and v.startswith("$event."):
                        call_args[k] = event.get(v.split(".", 1)[1])
                    else:
                        call_args[k] = v

                results.append(fn(**call_args))

        # Optionally close the ticket if playbook says auto_close
        if matching and matching[0].get("then", {}).get("auto_close", False) and ticket and ticket.get("ticket_id"):
            close_res = servicenow.close_ticket(ticket_id=ticket["ticket_id"], resolution="Automated containment complete")
            results.append(close_res)

    record = {
        "incident_id": event.get("event_id", str(uuid.uuid4())),
        "event": event,
        "ticket": ticket,
        "actions": results,
        "processed_at": utc_now_iso(),
    }
    log_incident(record)
    return record
