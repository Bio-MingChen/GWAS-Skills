#!/usr/bin/env python
"""Create a paper record from JSON metadata and update the paper registry."""
from __future__ import annotations

import argparse
import json
import re
from datetime import date
from pathlib import Path


def slugify(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-") or "paper"


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def write_paper(path: Path, data: dict) -> None:
    title = data.get("title", "<Paper Title>")
    citation_key = data.get("citation_key") or slugify(title)[:80].strip("-")
    source_files = data.get("source_files", [])
    source_text = "\n".join(f"- {item}" for item in source_files) if source_files else "- Not recorded"
    content = f"""# {title}

## Metadata

- Citation key: {citation_key}
- Journal/year: {data.get('journal_year', 'Not reported in extracted text')}
- DOI: {data.get('doi', 'Not reported in extracted text')}
- Study type: {data.get('study_type', 'Not reported in extracted text')}
- Phenotype: {data.get('phenotype', 'Not reported in extracted text')}
- Ancestry/population: {data.get('ancestry_population', 'Not reported in extracted text')}
- Sample size: {data.get('sample_size', 'Not reported in extracted text')}
- Source files:
{source_text}
- Extraction date: {date.today().isoformat()}

## Main Idea

- Evidence location: Not extracted yet

### English Evidence

> Not extracted yet.

### Chinese Interpretation

Not extracted yet.

### Main Contribution

- Not extracted yet.

## Method Modules Identified

| Module | Present | Evidence location | Notes |
|---|---:|---|---|

## Paper-Level Workflow

1. Not extracted yet.

## Open Extraction Questions

- Fill idea and method evidence from source text.
"""
    path.write_text(content, encoding="utf-8", newline="\n")


def update_registry(registry_path: Path, data: dict, paper_file: Path) -> None:
    registry_path.parent.mkdir(parents=True, exist_ok=True)
    title = data.get("title", paper_file.stem)
    citation_key = data.get("citation_key") or paper_file.stem
    entry = (
        f"- citation_key: {citation_key}\n"
        f"  title: {json.dumps(title, ensure_ascii=False)}\n"
        f"  file: {paper_file.as_posix()}\n"
    )
    if registry_path.exists():
        text = registry_path.read_text(encoding="utf-8")
    else:
        text = "papers:\n"
    if f"citation_key: {citation_key}\n" in text:
        return
    if text.strip() == "papers: []":
        text = "papers:\n"
    if not text.endswith("\n"):
        text += "\n"
    registry_path.write_text(text + entry, encoding="utf-8", newline="\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a GWAS KG paper record from JSON metadata.")
    parser.add_argument("metadata_json", type=Path)
    parser.add_argument("knowledge_base", type=Path)
    args = parser.parse_args()

    data = load_json(args.metadata_json)
    citation_key = data.get("citation_key") or slugify(data.get("title", "paper"))[:80].strip("-")
    paper_file = args.knowledge_base / "papers" / f"{citation_key}.md"
    paper_file.parent.mkdir(parents=True, exist_ok=True)
    if paper_file.exists():
        raise FileExistsError(f"Paper record already exists: {paper_file}")
    write_paper(paper_file, data)
    update_registry(args.knowledge_base / "registry" / "papers.yaml", data, paper_file)
    print(paper_file)


if __name__ == "__main__":
    main()
