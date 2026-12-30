"""Tests for the AI Text Cleaner engine and FastAPI endpoint."""

from __future__ import annotations

from fastapi.testclient import TestClient

from app import app
from cleaner import clean_ai_text


def test_removes_dashes_backslashes_and_markdown() -> None:
    dirty = "### Heading\n**AI systems** — when built well — help students\\! Avoid \\\\ clutter and “curly quotes”."
    res = clean_ai_text(dirty)
    cleaned = res["cleaned_text"]

    assert "—" not in cleaned
    assert "\\" not in cleaned
    assert "**" not in cleaned
    assert "###" not in cleaned
    assert "“" not in cleaned
    assert "AI systems, when built well, help students!" in cleaned
    assert res["stats"]["dashes_removed"] == 2
    assert res["stats"]["backslashes_removed"] >= 2
    assert res["stats"]["semantic_retention_pct"] == 100.0


def test_preserves_normal_hyphenated_words() -> None:
    sample = "This is a real-time, well-documented study tool."
    res = clean_ai_text(sample)
    assert res["cleaned_text"] == sample
    assert res["stats"]["dashes_removed"] == 0


def test_api_clean_endpoint() -> None:
    client = TestClient(app)
    res = client.post("/api/clean", json={"text": "**Hello** — world\\\\!"})
    assert res.status_code == 200
    body = res.json()
    assert body["cleaned_text"] == "Hello, world!"
    assert body["stats"]["total_artifacts_removed"] >= 3
