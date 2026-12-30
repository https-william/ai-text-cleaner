# ai-text-cleaner

[![CI](https://github.com/https-william/ai-text-cleaner/actions/workflows/ci.yml/badge.svg)](https://github.com/https-william/ai-text-cleaner/actions/workflows/ci.yml)

Rule-based text cleaner and Manifest V3 Chrome/Edge extension that strips common AI formatting artifacts without rewriting the wording.

## What it cleans

- Em dashes, en dashes, and spaced double hyphens (`--`), replaced with commas while leaving normal hyphenated words like `real-time` untouched.
- Stray backslashes, escaped characters, Markdown headings, bold/italic markers, horizontal rules, and inline code backticks.
- Zero-width spaces, non-breaking spaces, soft hyphens, and curly quotes.

The web UI lets you toggle individual rules, inspect removed characters inline, undo a clean pass, and export the result as `.txt`.

## Endpoints

- `GET /api/health` returns server status.
- `POST /api/clean` takes `{ text, options? }` and returns the cleaned string, artifact counts, and word retention percentage.

## Local web app

```bash
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:8003` in a browser.

## Browser extension

1. Open `chrome://extensions` or `edge://extensions`.
2. Turn on Developer mode.
3. Click Load unpacked and select the `extension/` folder.

## Tests

```bash
python -m pytest -v
```

---

Popoola William Ariseoluwa (`24AG034864`) · Financial Technology · CSC 331 · [MIT License](LICENSE)
