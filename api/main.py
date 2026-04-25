"""FastAPI backend for Rafid — serves the UI and runs the grading pipeline."""
from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

UI_DIR = Path(__file__).resolve().parent.parent / "ui"

app = FastAPI(title="Rafid API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class GradeRequest(BaseModel):
    essay: str
    student_id: str = "STU-001"
    grade_level: str = "ثانوي-2"
    subject: str = "اللغة العربية"
    task_type: str = "مقال حجاجي"


@app.get("/", response_class=FileResponse)
async def index():
    return FileResponse(UI_DIR / "index.html")


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/api/grade")
async def grade_essay(req: GradeRequest) -> Any:
    if not req.essay.strip():
        raise HTTPException(status_code=400, detail="Essay text is required.")

    from graph.state import EssayMetadata, empty_state
    from graph.workflow import get_graph

    metadata: EssayMetadata = {
        "student_id": req.student_id,
        "grade_level": req.grade_level,
        "subject": req.subject,
        "task_type": req.task_type,
        "word_count": len(req.essay.split()),
    }

    state = empty_state(raw_essay=req.essay, metadata=metadata)

    loop = asyncio.get_event_loop()
    try:
        result = await loop.run_in_executor(None, get_graph().invoke, state)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

    return JSONResponse(content=dict(result))
