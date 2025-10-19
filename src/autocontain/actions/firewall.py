from ..config import settings

def block_ip(ip: str) -> dict:
    """Stub: block IP on pfSense or AWS NACLs.
    """
    if settings.dry_run:
        return {"action": "firewall.block_ip", "ip": ip, "status": "DRY_RUN"}
    # TODO: implement pfSense API or AWS EC2 NACL update
    return {"action": "firewall.block_ip", "ip": ip, "status": "NOT_IMPLEMENTED"}
