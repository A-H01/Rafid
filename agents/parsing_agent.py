"""Parsing Agent — normalizes Arabic text using pyarabic."""
from __future__ import annotations

import re
import time
from datetime import datetime, timezone

try:
    import pyarabic.araby as araby
    _HAS_PYARABIC = True
except ImportError:
    _HAS_PYARABIC = False

from graph.state import RafidGraphState, TraceEvent


def _normalize(text: str) -> str:
    if _HAS_PYARABIC:
        text = araby.strip_tashkeel(text)
        text = araby.normalize_hamza(text)
        text = araby.normalize_lamalef(text)
    # Normalize ة→ه at word endings and ى→ي
    text = re.sub(r"ة\b", "ه", text)
    text = re.sub(r"ى\b", "ي", text)
    # Collapse repeated characters (جميييل → جميل)
    text = re.sub(r"(.)\1{2,}", r"\1\1", text)
    # Normalize whitespace
    text = re.sub(r"\s+", " ", text).strip()
    return text


def _has_arabizi(text: str) -> bool:
    latin = sum(1 for c in text if c.isascii() and c.isalpha())
    return latin > 5


def parsing_agent(state: RafidGraphState) -> dict:
    start = time.time()
    raw = state["raw_essay"]
    normalized = _normalize(raw)

    words = normalized.split()
    sentences = [s.strip() for s in re.split(r"[.،؟!]", normalized) if s.strip()]

    features = {
        "word_count": len(words),
        "sentence_count": max(len(sentences), 1),
        "avg_words_per_sentence": round(len(words) / max(len(sentences), 1), 1),
        "char_count": len(normalized),
        "has_arabizi": _has_arabizi(raw),
        "unique_words": len(set(words)),
    }

    duration_ms = int((time.time() - start) * 1000)
    trace: TraceEvent = {
        "agent": "Parsing",
        "action": f"Normalized {len(words)} words, {len(sentences)} sentences",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "duration_ms": duration_ms,
        "metadata": features,
    }

    return {
        "normalized_essay": normalized,
        "linguistic_features": features,
        "agent_trace": state.get("agent_trace", []) + [trace],
    }
