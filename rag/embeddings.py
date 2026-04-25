"""OpenAI embeddings wrapper — text-embedding-3-small (1536-d)."""
from __future__ import annotations

from openai import OpenAI
from config.settings import settings

EMBED_MODEL = "text-embedding-3-small"
EMBED_DIM = 1536


class Embedder:
    def __init__(self) -> None:
        self._client = OpenAI(api_key=settings.openai_api_key)

    def encode(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []
        response = self._client.embeddings.create(model=EMBED_MODEL, input=texts)
        return [item.embedding for item in response.data]

    def encode_single(self, text: str) -> list[float]:
        return self.encode([text])[0]
