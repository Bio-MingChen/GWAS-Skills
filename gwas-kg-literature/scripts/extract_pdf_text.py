#!/usr/bin/env python
"""Extract text from a PDF into a markdown evidence file."""
from __future__ import annotations

import argparse
from pathlib import Path


def extract_with_pymupdf(pdf_path: Path) -> list[tuple[int, str]]:
    import fitz  # type: ignore

    doc = fitz.open(pdf_path)
    pages: list[tuple[int, str]] = []
    for index, page in enumerate(doc, start=1):
        pages.append((index, page.get_text("text")))
    return pages


def extract_with_pypdf(pdf_path: Path) -> list[tuple[int, str]]:
    from pypdf import PdfReader  # type: ignore

    reader = PdfReader(str(pdf_path))
    pages: list[tuple[int, str]] = []
    for index, page in enumerate(reader.pages, start=1):
        pages.append((index, page.extract_text() or ""))
    return pages


def extract_pages(pdf_path: Path) -> list[tuple[int, str]]:
    try:
        return extract_with_pymupdf(pdf_path)
    except Exception as first_error:
        try:
            return extract_with_pypdf(pdf_path)
        except Exception as second_error:
            raise RuntimeError(
                "Could not extract PDF text. Install PyMuPDF or pypdf. "
                f"PyMuPDF error: {first_error}; pypdf error: {second_error}"
            ) from second_error


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract PDF text for GWAS KG literature curation.")
    parser.add_argument("pdf", type=Path, help="Input PDF path")
    parser.add_argument("output", type=Path, help="Output .md or .txt path")
    parser.add_argument("--title", default=None, help="Optional paper/source title")
    args = parser.parse_args()

    pages = extract_pages(args.pdf)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    title = args.title or args.pdf.stem
    with args.output.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(f"# Extracted Text: {title}\n\n")
        handle.write(f"Source file: `{args.pdf}`\n\n")
        for page_number, text in pages:
            handle.write(f"## Page {page_number}\n\n")
            handle.write(text.strip())
            handle.write("\n\n")


if __name__ == "__main__":
    main()
