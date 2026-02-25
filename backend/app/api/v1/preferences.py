from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.entities import Feedback, User
from app.schemas.common import FeedbackRequest, PermissionUpdate

router = APIRouter(prefix="/preferences", tags=["preferences"])


@router.get("/mode")
def get_mode(current_user: User = Depends(get_current_user)):
    return {"mode": current_user.permission_mode}


@router.patch("/mode")
def update_mode(
    payload: PermissionUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    current_user.permission_mode = payload.mode
    db.add(current_user)
    db.commit()
    return {"mode": current_user.permission_mode}


@router.post("/feedback")
def submit_feedback(
    payload: FeedbackRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    feedback = Feedback(
        user_id=current_user.id,
        task_type=payload.task_type,
        acceptable=payload.acceptable,
        comments=payload.comments,
    )
    db.add(feedback)
    db.commit()
    return {"message": "Feedback stored"}
