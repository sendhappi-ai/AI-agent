import chromadb

from app.core.config import settings


class MemoryAgent:
    def __init__(self) -> None:
        self.client = chromadb.PersistentClient(path=settings.chroma_persist_dir)
        self.collection = self.client.get_or_create_collection(name="executive_memory")

    def remember(self, user_id: int, text: str, metadata: dict | None = None) -> None:
        self.collection.add(
            documents=[text],
            metadatas=[metadata or {}],
            ids=[f"{user_id}-{abs(hash(text))}"],
        )

    def recall(self, query: str, limit: int = 5) -> list[str]:
        results = self.collection.query(query_texts=[query], n_results=limit)
        return results.get("documents", [[]])[0]
