# translation-svc

Bulk document translation via local Qwen. Multilingual-strong (Qwen
supports 100+ languages with high quality on top 20). Preserves
Markdown formatting + code blocks + brand-term verbatim.

## Pricing

- $0.05/word (English ↔ Spanish/French/German/etc., top-tier languages)
- $0.08/word (English ↔ Japanese/Mandarin/Arabic)
- $0.15/word (less common pairs)
- $4,999 monthly retainer for unlimited (corporate buyer)

vs DeepL Pro ($30/user/mo limited words), GTX/Trados ($1,500+ year).
We're cheaper because Qwen runs locally — no per-word API cost to
upstream provider.

## Run

```powershell
cd C:\openclaw-products\translation-svc
python -m venv .venv
.\.venv\Scripts\activate
pip install -e .

translate doc README.md --target spanish --preserve "Acme,Pipely" --out README.es.md
```

## Roadmap
- [ ] Glossary file support (per-customer term dictionaries)
- [ ] Style guide enforcement (e.g. formal "vous" vs informal "tu" in French)
- [ ] Side-by-side review mode
- [ ] PDF / DOCX direct support (no manual conversion)
- [ ] Subtitle (.srt / .vtt) timing-preserving mode
