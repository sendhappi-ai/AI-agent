from fastapi import APIRouter, Depends

from app.agents.executor_agent import ExecutorAgent
from app.api.deps import get_current_user
from app.models.entities import User

router = APIRouter(prefix="/actions", tags=["actions"])
executor = ExecutorAgent()


@router.post("/request")
def request_action(action: str, payload: dict, current_user: User = Depends(get_current_user)):
    return executor.execute(current_user.permission_mode, action=action, payload=payload)
