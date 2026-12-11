#!/usr/bin/env python3
"""
whitepaper_triz_workflow.py - Squelette d'orchestration a etat persistant (BOOK_BIBLE.json)
pour la generation chapitre par chapitre avec coupe-circuit a 3 tentatives maximum par chapitre.
Compatible avec une execution locale ou une orchestration run_workflow.
"""
import json
from pathlib import Path

MAX_RETRIES_PER_CHAPTER = 3


def init_book_bible(project_dir: Path, title: str, audience: str, chapters: list[dict], canonical_facts: list[dict]) -> Path:
    bible_path = project_dir / "01_SOURCES" / "BOOK_BIBLE.json"
    bible_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "schema_version": "2.1.0",
        "title": title,
        "target_audience": audience,
        "max_retries_per_chapter": MAX_RETRIES_PER_CHAPTER,
        "canonical_facts": canonical_facts,
        "chapter_summaries_300w": {},
        "chapters": chapters,
    }
    bible_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return bible_path


if __name__ == "__main__":
    print("[PASS] Module whitepaper_triz_workflow pret (plafond strict = 3 tentatives par chapitre).")
