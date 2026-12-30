# AI Text Cleaner (Web App + Chrome/Edge Extension)

**Student:** Popoola William Ariseoluwa  
**Course:** Financial Technology (CSC 331 — Artificial Intelligence)  
**Matric Number:** `24AG034864`

A deterministic text cleaner built for **CSC 331 (Artificial Intelligence)** that removes formatting artifacts commonly left in AI-generated drafts while keeping the original words and meaning intact.

## What it removes

- Em dashes, en dashes, and spaced double hyphens (replaced cleanly with natural commas, while leaving normal hyphenated words like `real-time` alone).
- Stray backslashes and escaped markdown characters.
- Markdown headings, bold/italic markers, horizontal rules, and inline code backticks.
- Invisible zero-width unicode characters, non-breaking spaces, and curly quotes.

## Two ways to use it

### 1. Local web app

```bash
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:8003`, paste any AI-generated draft, and click **Clean Text**. You get the cleaned output, an artifact breakdown, and a semantic retention percentage.

### 2. Chrome or Edge browser extension

1. Open `chrome://extensions` (or `edge://extensions`).
2. Turn on **Developer mode**.
3. Click **Load unpacked** and select the `extension/` folder inside this repository.
4. Click the extension icon on any webpage to clean pasted text or clean the active text box directly.

## Run tests

```bash
pytest -v
```
