"""Index rubric and curriculum files into Qdrant.

Usage:
    python -m rag.indexer
"""
from __future__ import annotations

import json

from config.settings import settings
from rag.embeddings import Embedder
from rag.vector_store import QdrantStore


def index_rubrics(force: bool = False) -> int:
    store = QdrantStore()
    store.ensure_collection()

    if not force and store.count() > 0:
        return store.count()

    embedder = Embedder()
    texts: list[str] = []
    payloads: list[dict] = []

    for f in settings.rubrics_dir.glob("*.json"):
        data = json.loads(f.read_text(encoding="utf-8"))
        for criterion in data.get("criteria", []):
            levels_str = " | ".join(
                f"{k}: {v}" for k, v in criterion.get("levels", {}).items()
            )
            text = (
                f"المعيار: {criterion['name']}. "
                f"الوصف: {criterion['description']}. "
                f"المستويات: {levels_str}"
            )
            texts.append(text)
            payloads.append(
                {
                    "source": f.name,
                    "criterion_name": criterion["name"],
                    "max_score": criterion["max_score"],
                    "grade_levels": data.get("grade_levels", []),
                    "task_types": data.get("task_types", []),
                }
            )

    if not texts:
        return 0

    vectors = embedder.encode(texts)
    store.upsert(texts, vectors, payloads)
    return len(texts)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Index rubrics into Qdrant.")
    parser.add_argument("--force", action="store_true", help="Re-index even if data already exists.")
    args = parser.parse_args()

    n = index_rubrics(force=args.force)
    print(f"Indexed {n} criteria." if n else "Nothing to index (already up-to-date). Use --force to re-index.")
