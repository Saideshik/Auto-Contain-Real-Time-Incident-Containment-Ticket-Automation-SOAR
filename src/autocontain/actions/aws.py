from ..config import settings
# from boto3 import client  # uncomment when wiring real AWS

def isolate_ec2_instance(instance_id: str) -> dict:
    """Stub: isolate an EC2 instance (e.g., detach from SG, kill sessions).
    Returns a dict with action status.
    """
    if settings.dry_run:
        return {"action": "aws.isolate_ec2_instance", "instance_id": instance_id, "status": "DRY_RUN"}
    # TODO: implement with boto3 (SSM automation, SG updates, etc.)
    return {"action": "aws.isolate_ec2_instance", "instance_id": instance_id, "status": "NOT_IMPLEMENTED"}
