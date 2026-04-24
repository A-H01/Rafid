"""
إدارة Qdrant — إنشاء Collection، upsert، وبحث.

المكوّن الأساسي:
    - ``QdrantStore`` يغلّف qdrant_client.
    - ``ensure_collection()`` تُنشئ الـ collection إذا لم توجد،
      بأبعاد BGE-M3 (1024).
    - ``upsert_documents()`` لإضافة نصوص مع metadata.
    - ``search()`` يُعيد أعلى-k نتائج مع score.

يُستخدم من:
    - ``rag.indexer`` للفهرسة الأولية للمنهج.
    - ``agents.rubric_agent`` لاسترجاع السياق وقت التشغيل.
"""

# TODO(#rag): تنفيذ QdrantStore.
