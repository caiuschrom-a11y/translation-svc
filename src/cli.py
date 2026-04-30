"""translation-svc CLI."""

from __future__ import annotations

from pathlib import Path

import click

from .translate import translate_document


@click.group()
def cli() -> None:
    """Bulk document translation via local Qwen."""


@cli.command()
@click.argument("input_file", type=click.Path(exists=True, path_type=Path))
@click.option("--target", "target_lang", required=True, help="Target language (e.g. spanish, mandarin)")
@click.option("--source", "source_lang", default="auto")
@click.option("--preserve", help="Comma-separated terms to keep verbatim")
@click.option("--out", type=click.Path(path_type=Path), required=True)
def doc(input_file: Path, target_lang: str, source_lang: str, preserve: str | None, out: Path) -> None:
    """Translate a document end-to-end."""
    text = input_file.read_text(encoding="utf-8")
    preserve_terms = [t.strip() for t in (preserve or "").split(",") if t.strip()]
    translated = translate_document(
        text=text, target_lang=target_lang, source_lang=source_lang,
        preserve_terms=preserve_terms,
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(translated, encoding="utf-8")
    click.echo(f"wrote {out} ({len(translated):,} chars)")


if __name__ == "__main__":
    cli()
