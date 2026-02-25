from collections import Counter


class ReflectionAgent:
    def weekly_reflection(self, feedback_items: list[dict]) -> dict:
        accepted = sum(1 for item in feedback_items if item.get("acceptable"))
        rejected = len(feedback_items) - accepted
        task_breakdown = Counter(item.get("task_type", "unknown") for item in feedback_items)

        return {
            "accepted": accepted,
            "rejected": rejected,
            "task_breakdown": dict(task_breakdown),
            "recommendations": [
                "Increase automation for repeatedly accepted tasks.",
                "Add approval checkpoints for frequently rejected task types.",
            ],
        }
