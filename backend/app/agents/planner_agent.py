class PlannerAgent:
    def decompose_goal(self, goal: str) -> list[str]:
        return [
            f"Define objective for: {goal}",
            "Identify required data sources",
            "Create executable tasks",
            "Sequence tasks by urgency and dependencies",
        ]
