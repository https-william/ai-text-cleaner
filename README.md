# AI Text Cleaner (Web App + Chrome/Edge Extension)

[![CI](https://github.com/https-william/ai-text-cleaner/actions/workflows/ci.yml/badge.svg)](https://github.com/https-william/ai-text-cleaner/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115%2B-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Manifest V3](https://img.shields.io/badge/Extension-Manifest_V3-4285F4?logo=googlechrome&logoColor=white)](extension/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

A deterministic text-sanitization engine, proofreader web app, and **Manifest V3** browser extension that strips formatting artifacts commonly left behind by LLMs while preserving 100% of the author's original words and semantic meaning.

## Architecture

```mermaid
flowchart LR
    A[Raw LLM Draft] --> B[Deterministic Rule Pipeline]
    B --> C[Dash & Punctuation Normalizer]
    C --> D[Markdown & Backslash Stripper]
    D --> E[Unicode & Smart-Quote Sanitizer]
    E --> F[Cleaned Text + Artifact Audit + Retention %]
```

## What It Cleans (Without Rewriting Meaning)

- **Dashes:** Replaces em dashes (`—`), en dashes (`–`), and spaced double hyphens (`--`) with natural commas while preserving legitimate compound hyphens (`real-time`, `well-documented`).
- **Stray escapes & Markdown:** Strips stray backslashes (`\\`, `\!`), heading hashes (`###`), bold/italic markers (`**`, `*`), horizontal rules, and inline code backticks.
- **Hidden Unicode:** Removes zero-width spaces, soft hyphens, non-breaking spaces, and normalizes curly smart quotes to standard ASCII quotes.
- **Transparent inspection:** Includes an **Inspect Clutter** inline diff view, granular rule toggles, instant undo, `.txt` export, and a word-level semantic retention metric.

## API Reference

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/health` | Service health check |
| `POST` | `/api/clean` | Accepts `{ text, options? }` and returns `cleaned_text` plus per-category artifact counts and retention score |

## Usage

### 1. Local Web App

```bash
git clone https://github.com/https-william/ai-text-cleaner.git
cd ai-text-cleaner
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:8003`, paste any draft, and click **Clean Text**.

### 2. Chrome / Edge Browser Extension (Manifest V3)

1. Open `chrome://extensions` (or `edge://extensions`).
2. Enable **Developer mode**.
3. Click **Load unpacked** and select the `extension/` directory in this repository.
4. Click the toolbar icon on any page to clean clipboard text or sanitize the active input field in place.

## Run Tests

```bash
pytest -v
```

## Author & Context

Built by **Popoola William Ariseoluwa** (Financial Technology, Matric No: `24AG034864`) as part of applied AI systems coursework (`CSC 331`, Covenant University). Released under the [MIT License](LICENSE).
