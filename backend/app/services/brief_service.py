from datetime import datetime

from app.integrations.google_client import GoogleClient
from app.integrations.news_client import NewsClient
from app.integrations.plaid_client import PlaidClient


google_client = GoogleClient()
plaid_client = PlaidClient()
news_client = NewsClient()


async def generate_daily_brief(user_id: int) -> dict:
    events = await google_client.list_events(user_id, days_ahead=14)
    emails = await google_client.list_priority_emails(user_id)
    finance = await plaid_client.monthly_summary(user_id)
    headlines = await news_client.top_headlines()

    prep_alerts = [
        f"Prepare materials for: {event.title}" for event in events if "Parent" in event.title or "child" in event.title.lower()
    ]

    return {
        "generated_at": datetime.utcnow(),
        "calendar_summary": [f"{event.title} ({event.start})" for event in events],
        "financial_snapshot": [
            f"Monthly spend: ${finance['total_spent']}",
            f"Budget status: {finance['budget_status']}",
        ],
        "preparation_alerts": prep_alerts or ["No child-related preparation alerts in next 14 days."],
        "email_priority_summary": emails,
        "news_highlights": [f"{h['title']} [{h['category']}]" for h in headlines],
        "suggested_actions": [
            "Review approval queue before 9 AM.",
            "Confirm weekly budget categories.",
            "Reply to school-related messages.",
        ],
    }
