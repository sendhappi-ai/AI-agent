from app.services.permission_manager import PermissionManager


class ExecutorAgent:
    def __init__(self) -> None:
        self.permission_manager = PermissionManager()

    def execute(self, mode: str, action: str, payload: dict) -> dict:
        decision = self.permission_manager.evaluate(mode, action)
        if not decision.allowed:
            return {
                "status": "pending_approval" if decision.requires_user_action else "blocked",
                "message": decision.message,
                "payload": payload,
            }
        return {"status": "executed", "message": decision.message, "payload": payload}
