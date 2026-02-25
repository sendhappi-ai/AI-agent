from fastapi import APIRouter, Depends

from app.api.deps import get_current_user
from app.models.entities import User
from app.schemas.common import BriefResponse
from app.services.brief_service import generate_daily_brief

router = APIRouter(prefix="/brief", tags=["brief"])


@router.get("/daily", response_model=BriefResponse)
async def daily_brief(current_user: User = Depends(get_current_user)):
    return await generate_daily_brief(current_user.id)
