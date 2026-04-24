"""
FastAPI Backend — Rafid.

Endpoints المتوقَّعة:
    - GET  /health                → فحص الخدمة.
    - POST /grade                  → تقييم مقال (body: essay + metadata).
    - GET  /grade/{id}/trace       → مسار تنفيذ الوكلاء.
    - POST /human-review/{id}      → إنهاء مراجعة بشرية.

ملاحظة: في الـ MVP، Streamlit قد يستدعي LangGraph مباشرةً
دون الحاجة للـ API. الـ API للإنتاج اللاحق.
"""

# TODO(#api): تعريف endpoints عند تثبيت الـ Graph.
