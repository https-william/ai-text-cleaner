"""FastAPI Web Server for the AI Text Cleaner."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from cleaner import clean_ai_text

APP_DIR = Path(__file__).resolve().parent
STATIC_DIR = APP_DIR / "static"

app = FastAPI(
    title="AI Text Cleaner",
    description="CSC 331 AI Project 3: Strips AI formatting artifacts (dashes, backslashes, markdown) while preserving meaning.",
    version="1.0.0",
)
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


class CleanRequest(BaseModel):
    text: str
    remove_dashes: bool = True
    remove_backslashes: bool = True
    remove_markdown: bool = True
    normalize_quotes: bool = True
    remove_invisible: bool = True


@app.get("/")
def serve_home() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/clean")
def clean_endpoint(req: CleanRequest) -> dict[str, object]:
    return clean_ai_text(
        req.text,
        remove_dashes=req.remove_dashes,
        remove_backslashes=req.remove_backslashes,
        remove_markdown=req.remove_markdown,
        normalize_quotes=req.normalize_quotes,
        remove_invisible=req.remove_invisible,
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app:app", host="127.0.0.1", port=8003, reload=False)
