"""Qdrant wrapper — stores and retrieves rubric criteria."""
from __future__ import annotations

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams

from config.settings import settings
from rag.embeddings import EMBED_DIM


class QdrantStore:
    def __init__(self) -> None:
        self._client = QdrantClient(url=settings.qdrant_url, timeout=10)
        self.collection = settings.qdrant_collection

    def ensure_collection(self) -> None:
        existing = {c.name for c in self._client.get_collections().collections}
        if self.collection not in existing:
            self._client.create_collection(
                collection_name=self.collection,
                vectors_config=VectorParams(size=EMBED_DIM, distance=Distance.COSINE),
            )

    def count(self) -> int:
        try:
            return self._client.count(self.collection).count
        except Exception:
            return 0

    def upsert(
        self,
        texts: list[str],
        vectors: list[list[float]],
        payloads: list[dict],
        id_offset: int = 0,
    ) -> None:
        points = [
            PointStruct(
                id=i + id_offset,
                vector=vec,
                payload={"text": text, **meta},
            )
            for i, (text, vec, meta) in enumerate(zip(texts, vectors, payloads))
        ]
        self._client.upsert(collection_name=self.collection, points=points)

    def search(self, query_vector: list[float], top_k: int = 5) -> list[dict]:
        hits = self._client.search(
            collection_name=self.collection,
            query_vector=query_vector,
            limit=top_k,
        )
        return [{"score": h.score, **h.payload} for h in hits]
