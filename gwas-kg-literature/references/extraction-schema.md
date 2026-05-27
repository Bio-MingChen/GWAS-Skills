# Extraction Schema

Use this schema for every paper. Fields can be `Not reported in extracted text` when the source does not state them.

## Paper Metadata

- `citation_key`: stable lowercase key, usually first author or short title plus year.
- `title`: full article title.
- `journal_year`: journal and year.
- `doi`: DOI if available.
- `study_type`: GWAS, PheWAS, meta-analysis, fine-mapping, functional follow-up, multi-ancestry analysis, etc.
- `phenotype`: primary trait or disease.
- `ancestry_population`: ancestry groups and cohorts.
- `sample_size`: total and subgroup sizes when reported.
- `source_files`: PDFs, supplements, tables, extracted text files.

## Idea Record

- `evidence_location`: introduction paragraph, page, section, or extracted text line range if available.
- `english_evidence`: keep enough original text to support the interpretation.
- `chinese_interpretation`: faithful Chinese explanation of the motivation and gap.
- `main_contribution`: one to three concise bullets.
- `scope_limits`: limitations stated by the paper, not external critique.

## Method Module Record

- `module_name`: lowercase method topic, e.g. `snp-clumping`, `cojo`, `susie`, `colocalization`, `eqtl`, `twas`.
- `paper`: title or citation key.
- `analysis_purpose`: why this method was used in this paper.
- `upstream_step`: immediately preceding analysis step.
- `input`: exact input data if stated, such as GWAS summary statistics, LD reference, significant loci, credible sets, eQTL weights.
- `software`: tool, package, command, version if reported.
- `parameters`: thresholds, windows, p-value cutoffs, LD r2, ancestry-specific references, priors, model settings.
- `output`: what the method produced.
- `downstream_use`: how the output was used next.
- `english_evidence`: original method text, table notes, or supplement evidence.
- `chinese_interpretation`: concise explanation of what was done.
- `comparison_to_existing`: differences or same-as notes against previous module entries.
- `confidence`: high, medium, or low based on evidence clarity.

## Evidence Quality Labels

- `high`: direct method text with parameters/software.
- `medium`: direct method text but missing some parameters.
- `low`: inferred from figure/table labels or indirect mentions. Mark the inference explicitly.
