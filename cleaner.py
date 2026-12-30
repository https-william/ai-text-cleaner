"""Deterministic AI Text Cleaner that removes formatting artifacts while preserving meaning."""

from __future__ import annotations

import re
from typing import Any


INVISIBLE_RE = re.compile(r"[\u200b\u200c\u200d\ufeff\u2060]")
NBSP_RE = re.compile(r"[\u00a0\u202f]")
ESCAPED_PUNCT_RE = re.compile(r"\\([*_#`~\[\]()\-+.!>])")
STRAY_BACKSLASH_RE = re.compile(r"\\+")
HORIZONTAL_RULE_RE = re.compile(r"(?m)^\s*(?:[-*_]\s*){3,}$")
HEADING_RE = re.compile(r"(?m)^\s{0,3}#{1,6}\s+")
BOLD_ITALIC_RE = re.compile(r"\*\*\*(.+?)\*\*\*")
BOLD_RE = re.compile(r"\*\*(.+?)\*\*|__(.+?)__")
ITALIC_RE = re.compile(r"(?<!\w)\*(?!\s)(.+?)(?<!\s)\*(?!\w)")
INLINE_CODE_RE = re.compile(r"`([^`]+)`")
EM_EN_DASH_RE = re.compile(r"\s*[—–]\s*|\s+--+\s+")
WORD_TOKEN_RE = re.compile(r"[a-zA-Z0-9']+")


def _semantic_retention(original: str, cleaned: str) -> float:
    """Measure word-level retention to verify meaning was not altered."""
    orig_words = WORD_TOKEN_RE.findall(original.lower())
    clean_words = WORD_TOKEN_RE.findall(cleaned.lower())
    if not orig_words:
        return 100.0
    orig_set = set(orig_words)
    clean_set = set(clean_words)
    retained = len(orig_set & clean_set)
    return round((retained / len(orig_set)) * 100.0, 1)


def clean_ai_text(
    text: str,
    *,
    remove_dashes: bool = True,
    remove_backslashes: bool = True,
    remove_markdown: bool = True,
    normalize_quotes: bool = True,
    remove_invisible: bool = True,
) -> dict[str, Any]:
    """Strip AI formatting artifacts (dashes, backslashes, markdown, hidden chars) cleanly."""
    if not text:
        return {
            "cleaned_text": "",
            "stats": {
                "dashes_removed": 0,
                "backslashes_removed": 0,
                "markdown_cleaned": 0,
                "invisible_chars_removed": 0,
                "curly_quotes_normalized": 0,
                "total_artifacts_removed": 0,
                "semantic_retention_pct": 100.0,
            },
        }

    result = text

    # 1. Remove zero-width / invisible unicode characters and non-breaking spaces
    invisible_count = 0
    if remove_invisible:
        invisible_count = len(INVISIBLE_RE.findall(result)) + len(NBSP_RE.findall(result))
        result = INVISIBLE_RE.sub("", result)
        result = NBSP_RE.sub(" ", result)

    # 2. Normalize curly quotes and smart apostrophes
    curly_count = 0
    if normalize_quotes:
        curly_map = {
            "\u201c": '"',
            "\u201d": '"',
            "\u2018": "'",
            "\u2019": "'",
        }
        curly_count = sum(result.count(ch) for ch in curly_map)
        for bad, good in curly_map.items():
            result = result.replace(bad, good)

    # 3. Remove horizontal divider lines (---, ***, ___)
    hr_count = 0
    if remove_markdown:
        hr_count = len(HORIZONTAL_RULE_RE.findall(result))
        result = HORIZONTAL_RULE_RE.sub("", result)

    # 4. Unescape markdown backslashes (\*, \_, \#) and strip remaining stray backslashes
    backslashes_removed = 0
    if remove_backslashes:
        esc_count = len(ESCAPED_PUNCT_RE.findall(result))
        result = ESCAPED_PUNCT_RE.sub(r"\1", result)
        stray_bs_count = len(STRAY_BACKSLASH_RE.findall(result))
        result = STRAY_BACKSLASH_RE.sub("", result)
        backslashes_removed = esc_count + stray_bs_count

    # 5. Strip markdown headings, bold/italic wrappers, and backticks while preserving words
    md_count = hr_count
    if remove_markdown:
        md_count += len(HEADING_RE.findall(result))
        result = HEADING_RE.sub("", result)

        md_count += len(BOLD_ITALIC_RE.findall(result))
        result = BOLD_ITALIC_RE.sub(r"\1", result)

        md_count += len(BOLD_RE.findall(result))
        result = BOLD_RE.sub(lambda m: m.group(1) or m.group(2) or "", result)

        md_count += len(ITALIC_RE.findall(result))
        result = ITALIC_RE.sub(r"\1", result)

        md_count += len(INLINE_CODE_RE.findall(result))
        result = INLINE_CODE_RE.sub(r"\1", result)

    # 6. Replace em dashes, en dashes, and spaced double hyphens with natural commas
    dashes_removed = 0
    if remove_dashes:
        dashes_removed = len(EM_EN_DASH_RE.findall(result))
        result = EM_EN_DASH_RE.sub(", ", result)

    # 7. Clean punctuation collisions and extra whitespace
    result = re.sub(r",\s*,+", ", ", result)
    result = re.sub(r"\s+([,.;:!?])", r"\1", result)
    result = re.sub(r"[ \t]{2,}", " ", result)
    result = re.sub(r"\n{3,}", "\n\n", result)
    result = "\n".join(line.strip() for line in result.splitlines()).strip()

    total_removed = (
        dashes_removed
        + backslashes_removed
        + md_count
        + invisible_count
        + curly_count
    )

    return {
        "cleaned_text": result,
        "stats": {
            "dashes_removed": dashes_removed,
            "backslashes_removed": backslashes_removed,
            "markdown_cleaned": md_count,
            "invisible_chars_removed": invisible_count,
            "curly_quotes_normalized": curly_count,
            "total_artifacts_removed": total_removed,
            "semantic_retention_pct": _semantic_retention(text, result),
        },
    }
