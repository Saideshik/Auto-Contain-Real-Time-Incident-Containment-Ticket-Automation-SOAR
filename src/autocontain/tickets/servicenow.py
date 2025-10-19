from ..config import settings

def create_ticket(summary: str, details: dict) -> dict:
    if settings.dry_run:
        return {"backend": "servicenow", "action": "create", "summary": summary, "status": "DRY_RUN", "ticket_id": "SN-DUMMY-1"}
    # TODO: implement REST to ServiceNow /api/now/table/incident
    return {"backend": "servicenow", "action": "create", "summary": summary, "status": "NOT_IMPLEMENTED"}

def close_ticket(ticket_id: str, resolution: str) -> dict:
    if settings.dry_run:
        return {"backend": "servicenow", "action": "close", "ticket_id": ticket_id, "status": "DRY_RUN"}
    # TODO: implement update to close incident
    return {"backend": "servicenow", "action": "close", "ticket_id": ticket_id, "status": "NOT_IMPLEMENTED"}
