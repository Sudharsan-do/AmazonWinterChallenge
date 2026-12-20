from __future__ import annotations

from typing import Any

from mangum import Mangum

from .main import app, store
from .mailer import process_sqs_invite_event

# API Gateway HTTP API v2 / REST API handler for Core FastAPI + Strands Agent routes
api_handler = Mangum(app, lifespan="off")


def sqs_mailer_handler(event: dict[str, Any], context: Any) -> dict[str, Any]:
    """AWS Lambda entrypoint triggered by SQS InviteQueue to send Amazon SES QR invitations."""
    return process_sqs_invite_event(event, store)
