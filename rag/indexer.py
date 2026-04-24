"""
فهرسة بيانات المنهج والمعايير في Qdrant.

المدخلات:
    - ملفات في data/curriculum/  (PDF أو نصية)
    - ملفات في data/rubrics/     (JSON أو Markdown)

الخطوات:
    1) قراءة الملفات.
    2) تقطيع (chunking) — chunks 500-800 رمز مع تداخل 100.
    3) توليد Embeddings (BGE-M3).
    4) upsert إلى Qdrant.

الاستخدام كسكربت:
    $ python -m rag.indexer
"""

# TODO(#rag): تنفيذ خط الفهرسة الكامل.
