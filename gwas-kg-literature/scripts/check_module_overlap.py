#!/usr/bin/env python
"""Suggest existing GWAS KG method modules that may match a candidate method name."""
from __future__ import annotations

import argparse
import difflib
import re
from pathlib import Path

ALIASES = {
    "clumping": "ld-clumping",
    "snp clumping": "ld-clumping",
    "ld clumping": "ld-clumping",
    "ld pruning": "ld-clumping",
    "ld-pruned variants": "ld-clumping",
    "top hit": "ld-clumping",
    "sentinel variant": "ld-clumping",
    "distance based locus": "ld-clumping",
    "conditional analysis": "conditional-analysis",
    "gcta cojo": "cojo",
    "gcta-cojo": "cojo",
    "fine mapping": "fine-mapping",
    "fine-mapping": "fine-mapping",
    "coloc": "colocalization",
    "co-localization": "colocalization",
    "co localization": "colocalization",
    "eqtl colocalization": "variant-to-gene-mapping",
    "expression quantitative trait loci": "variant-to-gene-mapping",
    "e-qtl": "variant-to-gene-mapping",
    "gwas to genes": "variant-to-gene-mapping",
    "gwas2genes": "variant-to-gene-mapping",
    "variant to gene mapping": "variant-to-gene-mapping",
    "variant-to-gene mapping": "variant-to-gene-mapping",
    "gwas gene prioritization": "variant-to-gene-mapping",
    "transcriptome wide association study": "twas",
    "transcriptome-wide association study": "twas",
    "phewas": "gene-mask-phewas",
    "carrier phewas": "gene-mask-phewas",
    "gene-mask phewas": "gene-mask-phewas",
    "gene mask phewas": "gene-mask-phewas",
    "prs phewas": "prs-phewas",
    "prs-phewas": "prs-phewas",
    "gene based analysis": "gene-based-burden-test",
    "gene-based analysis": "gene-based-burden-test",
    "gene based burden": "gene-based-burden-test",
    "gene-level collapsing": "gene-based-burden-test",
    "collapsing analysis": "gene-based-burden-test",
    "single variant association": "single-variant-association",
    "single-variant association": "single-variant-association",
    "variant-level association": "single-variant-association",
    "regenie": "single-variant-association",
    "utr collapsing": "utr-collapsing-analysis",
    "utr phewas": "utr-collapsing-analysis",
    "cds utr": "utr-collapsing-analysis",
    "structural variant": "structural-variant-analysis",
    "sv analysis": "structural-variant-analysis",
    "dragen sv": "structural-variant-analysis",
    "ancestry assignment": "ancestry-assignment",
    "ancestry classification": "ancestry-assignment",
    "wgs processing": "wgs-processing-qc",
    "sequence processing": "wgs-processing-qc",
    "sample qc": "wgs-processing-qc",
    "verifybamid": "wgs-processing-qc",
    "read haps": "wgs-processing-qc",
    "genotype concordance": "genotype-concordance-qc",
    "non reference discordance": "genotype-concordance-qc",
    "nrd": "genotype-concordance-qc",
    "wgs vs wes": "sequencing-platform-comparison",
    "wgs versus wes": "sequencing-platform-comparison",
    "wgs vs array": "sequencing-platform-comparison",
    "imputed array comparison": "sequencing-platform-comparison",
    "platform comparison": "sequencing-platform-comparison",
    "clinical variant carrier": "clinical-variant-carrier-analysis",
    "plof carrier": "clinical-variant-carrier-analysis",
    "p lp carrier": "clinical-variant-carrier-analysis",
    "acmg genes": "clinical-variant-carrier-analysis",
}


def slugify(value: str) -> str:
    value = value.strip().lower()
    value = ALIASES.get(value, value)
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-")


def main() -> None:
    parser = argparse.ArgumentParser(description="Check candidate method names against existing modules.")
    parser.add_argument("methods_dir", type=Path)
    parser.add_argument("candidate", nargs="+", help="Candidate method name")
    args = parser.parse_args()

    candidate_text = " ".join(args.candidate)
    candidate_slug = slugify(candidate_text)
    existing = sorted(p.stem for p in args.methods_dir.glob("*.md") if not p.name.startswith("_"))
    close = difflib.get_close_matches(candidate_slug, existing, n=5, cutoff=0.45)

    print(f"candidate: {candidate_text}")
    print(f"suggested_slug: {candidate_slug}")
    if candidate_slug in existing:
        print(f"exact_match: {candidate_slug}.md")
    elif close:
        print("possible_matches:")
        for item in close:
            print(f"- {item}.md")
    else:
        print("possible_matches: none")
        print(f"recommended_new_module: {candidate_slug}.md")


if __name__ == "__main__":
    main()
