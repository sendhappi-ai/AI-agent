class NewsClient:
    async def top_headlines(self) -> list[dict]:
        return [
            {"title": "Global markets open higher", "category": "finance"},
            {"title": "AI policy update impacts enterprise tools", "category": "technology"},
            {"title": "Education reform bill advances", "category": "family"},
            {"title": "Local weather alerts for weekend travel", "category": "logistics"},
            {"title": "Healthcare cost trend update", "category": "health"},
        ]
