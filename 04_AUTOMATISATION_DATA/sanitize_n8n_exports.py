#!/usr/bin/env python3
"""
sanitize_n8n_exports.py - Assainissement deterministe hors-ligne d'exports JSON n8n.
Remplace tout motif de cle API, jeton Bearer ou parametre secret d'URL par [REDACTED]
avant archivage dans un dossier _LEGACY_READONLY/. Ne supprime jamais les originaux.
"""
import argparse
import re
import sys
from pathlib import Path

SECRET_PATTERNS = [
    (re.compile(r"sk-[A-Za-z0-9_-]{16,}"), "[REDACTED_OPENAI_KEY]"),
    (re.compile(r"AIza[0-9A-Za-z_-]{25,}"), "[REDACTED_GOOGLE_KEY]"),
    (re.compile(r"Bearer\s+[A-Za-z0-9._-]{16,}"), "Bearer [REDACTED_TOKEN]"),
    (re.compile(r"pplx-[A-Za-z0-9]{16,}"), "[REDACTED_PPLX_KEY]"),
    (re.compile(r"ntn_[A-Za-z0-9]{16,}"), "[REDACTED_NOTION_KEY]"),
    (re.compile(r"secret_[A-Za-z0-9]{16,}"), "[REDACTED_SECRET_KEY]"),
    (re.compile(r"apify_api_[A-Za-z0-9]{16,}"), "[REDACTED_APIFY_KEY]"),
    (
        re.compile(r"([?&](?:apikey|api_key|key|token|access_token)=)[^&\s\"']+", re.IGNORECASE),
        r"\1[REDACTED_QUERY_SECRET]",
    ),
]


def sanitize_text(raw: str) -> tuple[str, int]:
    total_hits = 0
    cleaned = raw
    for pattern, replacement in SECRET_PATTERNS:
        cleaned, count = pattern.subn(replacement, cleaned)
        total_hits += count
    return cleaned, total_hits


def main() -> int:
    parser = argparse.ArgumentParser(description="Sanitize n8n JSON exports for cold read-only archiving.")
    parser.add_argument("--input", required=True, help="Fichier JSON ou dossier source a analyser")
    parser.add_argument("--output-dir", help="Dossier de sortie pour les copies assainies (optionnel en mode --check-only)")
    parser.add_argument("--check-only", action="store_true", help="Scan en lecture seule sans ecriture")
    args = parser.parse_args()

    src = Path(args.input)
    if not src.exists():
        print(f"[FAIL] Chemin introuvable : {src}", file=sys.stderr)
        return 1

    files = [src] if src.is_file() else sorted(src.rglob("*.json"))
    total_files = 0
    redacted_files = 0
    total_redactions = 0

    for fpath in files:
        raw = fpath.read_text(encoding="utf-8", errors="replace")
        cleaned, hits = sanitize_text(raw)
        total_files += 1
        if hits > 0:
            redacted_files += 1
            total_redactions += hits

        if not args.check_only and args.output_dir:
            rel = fpath.name if src.is_file() else fpath.relative_to(src)
            dest = Path(args.output_dir) / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(cleaned, encoding="utf-8")

    mode_label = "CHECK-ONLY" if args.check_only else "SANITIZE"
    print(f"[PASS] {mode_label} : {total_files} fichier(s) inspecte(s), {redacted_files} fichier(s) contenant des secrets ({total_redactions} occurrence(s) masquees).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
