#!/usr/bin/env python3
"""
sanitize_n8n_exports.py - Assainissement deterministe hors-ligne d'exports JSON n8n.
Remplace tout motif de cle API, jeton Bearer ou parametre secret d'URL par [REDACTED]
avant archivage dans un dossier _LEGACY_READONLY/. Ne supprime jamais les originaux.
"""
import argparse
import json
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
    (re.compile(r"hf_[A-Za-z0-9]{16,}"), "[REDACTED_HF_KEY]"),
    (re.compile(r"tvly-[A-Za-z0-9_-]{16,}"), "[REDACTED_TAVILY_KEY]"),
    (
        re.compile(
            r'("name"\s*:\s*"(?:x-api-key|api-key|apikey|blotato-api-key)"\s*,\s*"value"\s*:\s*")([^"\[][^"]{8,})(")',
            re.IGNORECASE,
        ),
        r"\1[REDACTED_HEADER_KEY]\3",
    ),
    (
        re.compile(r"([?&](?:apikey|api_key|key|token|access_token)=)(?!\[REDACTED)[^&\s\"']+", re.IGNORECASE),
        r"\1[REDACTED_QUERY_SECRET]",
    ),
]

TENANT_ISOLATED_FILES = {"chatsolidarite.json"}


def sanitize_text(raw: str) -> tuple[str, int]:
    total_hits = 0
    cleaned = raw
    for pattern, replacement in SECRET_PATTERNS:
        cleaned, count = pattern.subn(replacement, cleaned)
        total_hits += count
    return cleaned, total_hits


def main() -> int:
    parser = argparse.ArgumentParser(description="Sanitize n8n JSON exports for cold read-only archiving.")
    parser.add_argument("--input", help="Fichier JSON ou dossier source a analyser")
    parser.add_argument("--file-list", help="Fichier JSON contenant un tableau explicite de chemins JSON a traiter")
    parser.add_argument("--output-dir", help="Dossier de sortie pour les copies assainies (optionnel en mode --check-only)")
    parser.add_argument("--check-only", action="store_true", help="Scan en lecture seule sans ecriture")
    args = parser.parse_args()

    if args.file_list:
        raw_list = json.loads(Path(args.file_list).read_text(encoding="utf-8"))
        files = [Path(p) for p in raw_list]
        missing = [str(p) for p in files if not p.exists()]
        if missing:
            print(f"[FAIL] Fichier(s) introuvable(s) dans --file-list : {missing}", file=sys.stderr)
            return 1
        src = None
    elif args.input:
        src = Path(args.input)
        if not src.exists():
            print(f"[FAIL] Chemin introuvable : {src}", file=sys.stderr)
            return 1
        files = [src] if src.is_file() else sorted(src.rglob("*.json"))
    else:
        print("[FAIL] Specifier --input ou --file-list.", file=sys.stderr)
        return 1

    total_files = 0
    redacted_files = 0
    total_redactions = 0
    manifest_entries = []

    for fpath in files:
        if fpath.name == "ARCHIVE_MANIFEST.json":
            continue
        raw = fpath.read_text(encoding="utf-8", errors="replace")
        cleaned, hits = sanitize_text(raw)
        total_files += 1
        if hits > 0:
            redacted_files += 1
            total_redactions += hits

        is_isolated = fpath.name.lower() in TENANT_ISOLATED_FILES
        bucket = "tenant_isolated_external" if is_isolated else f"harvest_and_freeze/{fpath.parent.name}"

        if not args.check_only and args.output_dir:
            if src is not None and src.is_dir():
                rel = fpath.relative_to(src)
            elif src is not None and src.is_file():
                rel = Path(fpath.name)
            else:
                rel = Path(bucket) / fpath.name
            dest = Path(args.output_dir) / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            cleaned_out = cleaned.replace("\u2014", "-").replace("\u2013", "-")
            dest.write_text(cleaned_out, encoding="utf-8")
            manifest_entries.append(
                {
                    "file": fpath.name,
                    "archive_rel_path": str(rel).replace("\\", "/"),
                    "lifecycle_status": "TENANT_ISOLATED" if is_isolated else "HARVEST_AND_FREEZE",
                    "secrets_redacted": hits,
                }
            )

    if not args.check_only and args.output_dir and args.file_list:
        manifest_path = Path(args.output_dir) / "ARCHIVE_MANIFEST.json"
        manifest_path.write_text(
            json.dumps(
                {
                    "total_workflows_archived": total_files,
                    "files_with_redacted_secrets": redacted_files,
                    "total_secret_occurrences_redacted": total_redactions,
                    "originals_untouched": True,
                    "entries": manifest_entries,
                },
                indent=2,
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )

    mode_label = "CHECK-ONLY" if args.check_only else "SANITIZE"
    print(f"[PASS] {mode_label} : {total_files} fichier(s) inspecte(s), {redacted_files} fichier(s) contenant des secrets ({total_redactions} occurrence(s) masquees).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
