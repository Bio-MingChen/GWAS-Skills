# GWAS-KG Skills

[English](README.md) | [中文](README.zh-CN.md)

GWAS-KG Skills is a knowledge-base and agent-skill project for GWAS, PheWAS, and statistical genetics literature. Its purpose is not to produce short paper summaries. Instead, it preserves research ideas, analysis workflows, software, parameters, inputs, outputs, and original English evidence in a structured format so that humans can review papers, compare methods across studies, and let AI agents reuse analysis patterns with a clear intent.

## Project Goals

This project is designed to answer three practical questions:

1. How should paper ideas be compared?
   Each paper's core question, motivation, and main contribution are recorded in `knowledge-base/ideas.md` and in the corresponding paper record. Original English evidence and Chinese interpretation are kept together for traceability.

2. How should analysis methods be reused?
   Each analysis method is maintained as a separate method module, such as `ld-clumping.md`, `cojo.md`, `gene-based-burden-test.md`, `colocalization.md`, and `variant-annotation.md`. A module records all papers that used the method, source evidence, interpretation, parameters, software, upstream inputs, downstream outputs, and differences from other papers.

3. How should new papers be added?
   When adding a paper, first identify the methods the paper actually used. If a method module already exists, append the new record and compare differences. If no module exists, create a new method module. The project avoids assigning analyses to a paper when the paper did not report using them.

## Current Contents

The knowledge base currently includes four paper records:

- `Biological insights into schizophrenia from ancestrally diverse populations`
- `Genetic analysis of circulating metabolic traits in 619,372 individuals`
- `Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health`
- `Whole-genome sequencing of 490,640 UK Biobank participants`

Current method modules cover topics including:

- GWAS / meta-analysis / single-variant association
- LD clumping, LD pruning, lead variant and locus definition
- COJO, SuSiE / fine-mapping, colocalization
- TWAS, enhancer-gene links, genetic correlation, Mendelian randomization
- PRS-PheWAS, gene-mask / carrier PheWAS
- gene-based burden test, rare variant replication, rare variant sensitivity analysis
- variant annotation, ancestry assignment, WGS processing QC, genotype concordance QC
- UTR collapsing, structural variant analysis, clinical variant carrier analysis
- WGS vs WES / imputed-array sequencing platform comparison

## Repository Layout

```text
GWAS-KG-skills/
├── README.md
├── README.zh-CN.md
├── gwas-kg-literature/
│   ├── SKILL.md
│   ├── references/
│   │   ├── extraction-schema.md
│   │   ├── module-template.md
│   │   ├── paper-template.md
│   │   └── update-rules.md
│   └── scripts/
│       ├── extract_pdf_text.py
│       ├── check_module_overlap.py
│       └── add_paper_record.py
└── knowledge-base/
    ├── ideas.md
    ├── papers/
    ├── methods/
    ├── registry/
    └── sources/
```

## Key Files

- `gwas-kg-literature/SKILL.md`
  Core operating instructions for AI agents using this project. It defines the rules for paper extraction, evidence preservation, module creation, and cross-paper comparison.

- `knowledge-base/ideas.md`
  Records the main idea, motivation, and contribution of each paper. It prioritizes original English evidence from paper introductions that explains the research question.

- `knowledge-base/papers/`
  Contains one paper record per paper, including metadata, main idea, identified method modules, paper-level workflow, and unresolved questions.

- `knowledge-base/methods/`
  Contains one Markdown file per analysis topic. This is the main body of the knowledge graph and supports comparison of how the same method is used across different papers.

- `knowledge-base/registry/`
  Lightweight indexes for paper records and method modules, allowing scripts and agents to quickly locate existing content.

- `knowledge-base/sources/`
  Raw text evidence extracted from PDFs, Word supplements, or other source material. Evidence in method modules should be traceable to these files or the original papers.

## Method Module Format

Each method module usually contains:

- `Module Summary`: the method's purpose, typical upstream context, inputs, software, outputs, and downstream usage.
- `Cross-Paper Comparison`: the core differences in how the same method is used across papers.
- `Paper Records`: per-paper evidence, interpretation, parameters, software, inputs, outputs, and confidence.
- `Parameter Notes`: which parameters were reported and which were not found in the extracted text.

Writing principles:

- Faithfully reflect the paper. Do not add claims that the paper did not make.
- Preserve enough English evidence for manual verification.
- Use Chinese interpretation to explain what the authors did, without over-inference.
- If a method is only an auxiliary step, label that explicitly. For example, COJO or LD clumping may be used only as a sensitivity analysis rather than as the main discovery workflow.
- Separate methods with similar names but different purposes. For example, PRS-PheWAS and gene-mask carrier PheWAS should not be merged into one module.

## Adding a New Paper

1. Extract PDF or supplement text into `knowledge-base/sources/`.
2. Add a paper record under `knowledge-base/papers/`.
3. Update `knowledge-base/ideas.md` with the paper's core idea and contribution.
4. Check existing method modules against the paper's actual methods.
5. Append the paper to existing modules and compare parameter or workflow differences.
6. Create new method modules for methods not yet covered.
7. Update `knowledge-base/registry/papers.yaml` and `knowledge-base/registry/method-modules.yaml`.
8. Run validation and overlap checks.

## Common Commands

Extract PDF text:

```powershell
python gwas-kg-literature\scripts\extract_pdf_text.py <paper.pdf> knowledge-base\sources\<citation-key>.md
```

Check whether a candidate method already has a module:

```powershell
python gwas-kg-literature\scripts\check_module_overlap.py knowledge-base\methods "burden test"
python gwas-kg-literature\scripts\check_module_overlap.py knowledge-base\methods "LD pruning"
python gwas-kg-literature\scripts\check_module_overlap.py knowledge-base\methods "WGS vs WES"
```

Validate the skill structure:

```powershell
python C:\Users\86460\.codex\skills\.system\skill-creator\scripts\quick_validate.py gwas-kg-literature
```

## Guidance for AI Agents

When handing this project to an AI agent, ask the agent to:

1. Read `gwas-kg-literature/SKILL.md` first.
2. Check `knowledge-base/registry/method-modules.yaml` and `knowledge-base/methods/` before extracting a new paper.
3. Avoid putting all genetic analyses under GWAS/meta-analysis. Split methods according to the paper's actual workflow.
4. Record input, software, parameters, output, upstream context, and downstream usage for every method.
5. Focus on differences when updating existing methods, while summarizing shared points briefly.
6. Preserve enough English evidence and write faithful Chinese interpretations.

## Current Status

This project is currently a local knowledge-base development project and has not yet been formally installed as a Codex skill. The current focus is to stabilize the literature extraction rules, knowledge-base structure, and method module format. After validation, `gwas-kg-literature/` can be added to Codex skills for reuse.
