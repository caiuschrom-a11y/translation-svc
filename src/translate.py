"""Bulk translation via Qwen (multilingual-strong).

Splits long documents into chunks, translates each, stitches back.
Preserves formatting (Markdown headers, lists, code blocks).
"""

from __future__ import annotations

from openai import OpenAI
from tenacity import retry, stop_after_attempt, wait_exponential

DEFAULT_BASE_URL = "http://localhost:11434/v1"
DEFAULT_MODEL = "qwen3-30b"

# Qwen 3 supports 100+ languages. Quality strongest in: English, Mandarin,
# Japanese, Korean, German, French, Spanish, Portuguese, Russian, Arabic.

MAX_CHUNK_CHARS = 8000


def chunk(text: str, *, max_chars: int = MAX_CHUNK_CHARS) -> list[str]:
    """Split on paragraph boundaries to keep formatting intact."""
    parts: list[str] = []
    current = ""
    for para in text.split("\n\n"):
        if not para.strip():
            continue
        candidate = (current + "\n\n" + para).strip() if current else para
        if len(candidate) > max_chars and current:
            parts.append(current)
            current = para
        else:
            current = candidate
    if current:
        parts.append(current)
    return parts


@retry(stop=stop_after_attempt(3), wait=wait_exponential(min=1, max=4))
def translate_chunk(*, text: str, target_lang: str, source_lang: str = "auto",
                    preserve_terms: list[str] | None = None,
                    client: OpenAI | None = None) -> str:
    c = client or OpenAI(base_url=DEFAULT_BASE_URL, api_key="lm-studio")
    preserve_block = ""
    if preserve_terms:
        preserve_block = "\n\nDo NOT translate these terms (keep verbatim): " + ", ".join(preserve_terms)

    sys_msg = (
        f"You translate text from {source_lang} to {target_lang}. Output ONLY the "
        f"translated text. Preserve Markdown formatting, code blocks, links, "
        f"and inline emphasis exactly as in the source.{preserve_block}"
    )

    resp = c.chat.completions.create(
        model=DEFAULT_MODEL,
        messages=[
            {"role": "system", "content": sys_msg},
            {"role": "user", "content": text},
        ],
        max_tokens=8000, temperature=0.0,
    )
    return (resp.choices[0].message.content or "").strip()


def translate_document(*, text: str, target_lang: str, source_lang: str = "auto",
                        preserve_terms: list[str] | None = None) -> str:
    """End-to-end: chunk + translate + stitch."""
    out = []
    for c in chunk(text):
        out.append(translate_chunk(
            text=c, target_lang=target_lang, source_lang=source_lang,
            preserve_terms=preserve_terms,
        ))
    return "\n\n".join(out)
