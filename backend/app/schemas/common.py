from datetime import datetime
from typing import Literal

from pydantic import BaseModel, EmailStr


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class PermissionUpdate(BaseModel):
    mode: Literal["observe", "ask", "autonomous"]


class FeedbackRequest(BaseModel):
    task_type: str
    acceptable: bool
    comments: str | None = None


class BriefResponse(BaseModel):
    generated_at: datetime
    calendar_summary: list[str]
    financial_snapshot: list[str]
    preparation_alerts: list[str]
    email_priority_summary: list[str]
    news_highlights: list[str]
    suggested_actions: list[str]
