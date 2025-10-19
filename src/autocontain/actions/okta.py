from ..config import settings

def disable_user(username: str) -> dict:
    """Stub: disable Okta user via API.
    """
    if settings.dry_run:
        return {"action": "okta.disable_user", "user": username, "status": "DRY_RUN"}
    # TODO: implement Okta API call with requests
    return {"action": "okta.disable_user", "user": username, "status": "NOT_IMPLEMENTED"}
