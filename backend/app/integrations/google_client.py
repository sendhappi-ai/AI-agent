from dataclasses import dataclass


@dataclass
class CalendarEvent:
    title: str
    start: str
    end: str


class GoogleClient:
    """Scaffold for Gmail + Calendar integration via OAuth2."""

    async def list_priority_emails(self, user_id: int) -> list[str]:
        return ["[stub] CEO email marked urgent", "[stub] School notice requires response"]

    async def create_draft(self, user_id: int, subject: str, body: str) -> dict:
        return {"status": "draft_created", "subject": subject, "body": body}

    async def send_email(self, user_id: int, to: str, subject: str, body: str) -> dict:
        return {"status": "sent", "to": to, "subject": subject}

    async def list_events(self, user_id: int, days_ahead: int = 14) -> list[CalendarEvent]:
        return [
            CalendarEvent("Parent-Teacher Conference", "2026-03-01T09:00:00", "2026-03-01T10:00:00"),
            CalendarEvent("Quarterly Planning", "2026-03-03T13:00:00", "2026-03-03T14:00:00"),
        ]

    async def create_event(self, user_id: int, title: str, start: str, end: str) -> dict:
        return {"status": "event_created", "title": title, "start": start, "end": end}
