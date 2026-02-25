from dataclasses import dataclass


@dataclass
class PlaidTransaction:
    plaid_txn_id: str
    amount: float
    merchant_name: str
    category: str
    txn_date: str


class PlaidClient:
    """Scaffold for Plaid transaction retrieval and budget analytics."""

    async def fetch_transactions(self, user_id: int) -> list[PlaidTransaction]:
        return [
            PlaidTransaction("txn_1", 24.50, "Coffee House", "Dining", "2026-02-24"),
            PlaidTransaction("txn_2", 180.00, "Grocer", "Food", "2026-02-23"),
            PlaidTransaction("txn_3", 65.00, "Bookstore", "Education", "2026-02-20"),
        ]

    async def monthly_summary(self, user_id: int) -> dict:
        return {
            "total_spent": 269.50,
            "top_categories": ["Food", "Dining", "Education"],
            "budget_status": "on_track",
        }
