from dataclasses import dataclass


@dataclass
class PermissionDecision:
    allowed: bool
    requires_user_action: bool = False
    message: str = ""


class PermissionManager:
    """Central gatekeeper for all external actions."""

    def evaluate(self, mode: str, action: str) -> PermissionDecision:
        if mode == "observe":
            return PermissionDecision(False, False, f"Observe mode: blocked action '{action}'.")
        if mode == "ask":
            return PermissionDecision(False, True, f"Approval required for '{action}'.")
        return PermissionDecision(True, False, f"Autonomous execution approved for '{action}'.")
