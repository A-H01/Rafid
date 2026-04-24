"""
BGE-M3 wrapper للـ Embeddings.

لماذا BGE-M3:
    - متعدد اللغات، أداء ممتاز في العربية.
    - يدعم Dense + Sparse + ColBERT (نستخدم Dense في الـ MVP).
    - أبعاد: 1024.

الاستخدام المتوقع:
    embedder = Embedder()
    vectors = embedder.encode(["نص عربي", "نص آخر"])
"""

# TODO(#rag): تغليف sentence-transformers / FlagEmbedding.
