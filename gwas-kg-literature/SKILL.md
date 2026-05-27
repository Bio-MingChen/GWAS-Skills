---
name: gwas-kg-literature
description: Extract, compare, and update a GWAS literature knowledge base from papers, PDFs, supplements, and extracted text. Use when Codex needs to parse GWAS, PheWAS, statistical genetics, eQTL, TWAS, fine-mapping, SuSiE, colocalization, COJO, SNP clumping, meta-analysis, ancestry-specific analysis, or related genetic association literature into method modules with original evidence, Chinese interpretation, parameters, software, inputs, outputs, upstream/downstream steps, and paper-level research ideas.
---

# GWAS KG Literature

## Purpose

Maintain a literature-derived GWAS knowledge base for both human comparison and agent reuse. Prefer faithful extraction over synthesis. Preserve enough original English evidence for later checking, and add concise Chinese interpretation that makes parameters, inputs, outputs, and workflow position easy to compare.

## Workflow

1. Create a paper record under `knowledge-base/papers/` using `references/paper-template.md`.
2. Extract the main idea from the introduction, usually the second paragraph or the paragraph that motivates the study gap and contribution. Add it to `knowledge-base/ideas.md` and the paper record.
3. Identify analysis modules actually used by the paper. Do not force a fixed ontology. Create a new file under `knowledge-base/methods/` when the paper uses a method not already represented, such as `eqtl.md`, `twas.md`, or `colocalization.md`.
4. For each method, record original English evidence, Chinese interpretation, parameters, software, upstream step, input, output, and notes about how it differs from existing papers.
5. If a method already exists, compare against prior entries. Record differences in population, input data, thresholds, model/software, reference panel, parameters, output, or analysis purpose. If the method is essentially the same, state that briefly and avoid duplicate commentary.
6. Update `knowledge-base/registry/papers.yaml` and `knowledge-base/registry/method-modules.yaml` so future agents can find existing records.

## Evidence Rules

- Keep original English evidence complete enough for human audit. Longer quoted passages are acceptable in the local knowledge base when needed for accuracy.
- Always label evidence source: main text, methods, supplement, table, figure, page, section, or filename when available.
- Do not invent missing parameters. Write `Not reported in extracted text` when absent.
- Keep Chinese interpretation faithful and shorter than the evidence. Explain what the authors did, not what they might have done.
- Separate `fine-mapping` as a broad workflow only when the paper describes it broadly. Prefer specific modules such as `susie`, `colocalization`, `finemap`, `credible-set-construction`, or `functional-annotation` when the paper names them.

## Knowledge Base Layout

- `knowledge-base/ideas.md`: cross-paper idea and contribution comparison.
- `knowledge-base/papers/`: one paper-level record per article.
- `knowledge-base/methods/`: one method module per analysis topic, created as needed.
- `knowledge-base/registry/`: lightweight indexes for paper and method lookup.
- `knowledge-base/sources/`: extracted text or intermediate evidence files when useful.

## References

Read these only as needed:

- `references/extraction-schema.md`: required fields and extraction standards.
- `references/module-template.md`: method module markdown template.
- `references/paper-template.md`: paper record template.
- `references/update-rules.md`: comparison and update policy for new papers.

## Scripts

- `scripts/extract_pdf_text.py`: extract PDF text into a markdown/text evidence file.
- `scripts/check_module_overlap.py`: compare candidate method names against existing module filenames and aliases.
- `scripts/add_paper_record.py`: create a paper markdown record and update paper registry from a JSON metadata file.
