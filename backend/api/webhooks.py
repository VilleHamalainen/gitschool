from fastapi import APIRouter, Depends, Header, Request
from sqlalchemy.orm import Session
from backend.db.session import get_db
from backend.services.github_webhooks import GitHubWebhookHandler
from typing import Optional

router = APIRouter(prefix="/webhooks", tags=["webhooks"])

@router.post("/github")
async def github_webhook(
    request: Request,
    x_github_event: Optional[str] = Header(None),
    db: Session = Depends(get_db)
):
    payload = await request.json()
    # If the user tests it from a tool, x_github_event may be missing - let's default or check options
    event_type = x_github_event or payload.get("event_type", "push")
    
    success = GitHubWebhookHandler.handle_webhook(db, event_type, payload)
    return {"status": "processed" if success else "ignored"}
