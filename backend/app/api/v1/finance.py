from fastapi import APIRouter, Depends

from app.api.deps import get_current_user
from app.integrations.plaid_client import PlaidClient
from app.models.entities import User

router = APIRouter(prefix="/finance", tags=["finance"])
plaid_client = PlaidClient()


@router.get("/transactions")
async def transactions(current_user: User = Depends(get_current_user)):
    txns = await plaid_client.fetch_transactions(current_user.id)
    return [txn.__dict__ for txn in txns]


@router.get("/monthly-summary")
async def monthly_summary(current_user: User = Depends(get_current_user)):
    return await plaid_client.monthly_summary(current_user.id)
