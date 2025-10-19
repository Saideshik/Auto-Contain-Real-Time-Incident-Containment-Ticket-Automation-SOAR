from pydantic import BaseModel
from dotenv import load_dotenv
import os, json, time
from datetime import datetime, timezone

load_dotenv()

class Settings(BaseModel):
    env: str = os.getenv("ENV", "dev")
    dry_run: bool = os.getenv("DRY_RUN", "true").lower() == "true"
    aws_region: str = os.getenv("AWS_REGION", "us-east-1")
    aws_profile: str = os.getenv("AWS_PROFILE", "default")

    okta_domain: str = os.getenv("OKTA_DOMAIN", "")
    okta_token: str = os.getenv("OKTA_TOKEN", "")

    pfsense_url: str = os.getenv("PFSENSE_URL", "")
    pfsense_api_key: str = os.getenv("PFSENSE_API_KEY", "")

    servicenow_instance: str = os.getenv("SERVICENOW_INSTANCE", "")
    servicenow_user: str = os.getenv("SERVICENOW_USER", "")
    servicenow_pass: str = os.getenv("SERVICENOW_PASS", "")
    ticket_backend: str = os.getenv("TICKET_BACKEND", "servicenow")

    incident_log_path: str = os.getenv("INCIDENT_LOG_PATH", "data/incidents.jsonl")

settings = Settings()

def utc_now_iso():
    return datetime.now(timezone.utc).isoformat()

def log_incident(record: dict):
    path = settings.incident_log_path
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")
