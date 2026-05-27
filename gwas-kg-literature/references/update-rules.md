# Update Rules

## Method Naming

Use the narrowest method name that is supported by the paper text. Examples:

- Use `susie` when the paper names SuSiE or SuSiE-derived credible sets.
- Use `colocalization` for coloc, eCAVIAR, HyPrColoc, SMR/HEIDI colocalization-style evidence, or other shared-causal-variant tests when that is the analysis goal.
- Use `eqtl` for eQTL lookup, enrichment, tissue prioritization, or integration when no transcriptome-wide association model is run.
- Use `twas` for transcriptome-wide association using expression prediction weights or named TWAS tools.
- Use `fine-mapping` only as a broad overview module when the paper describes fine-mapping generically or when several specific fine-mapping tools must be compared together.

## Adding a New Paper

1. Extract paper metadata and create `knowledge-base/papers/<citation-key>.md`.
2. Add or update the paper in `knowledge-base/registry/papers.yaml`.
3. Extract the idea and update `knowledge-base/ideas.md`.
4. List candidate method modules from methods, results, supplements, figures, and tables.
5. For each candidate, run `scripts/check_module_overlap.py` against `knowledge-base/methods/`.
6. If a module exists, append a paper record and update the comparison table.
7. If no module exists, create it from `references/module-template.md` and add the registry entry.

## Comparing Against Existing Records

Prioritize differences in:

- ancestry or cohort-specific execution;
- software/tool/version;
- LD reference or reference panel;
- threshold or parameter values;
- input type and preprocessing;
- output definition;
- how the output feeds downstream analyses;
- whether the method is confirmatory, discovery-oriented, prioritization-oriented, or sensitivity analysis.

If no meaningful difference is found, write: `Consistent with existing records in <module>; no distinct parameter or workflow difference found in extracted text.`

## Evidence Handling

The knowledge base is for local research use and human comparison. Preserve long enough English evidence blocks to support re-checking. Still avoid copying irrelevant full sections. Keep evidence method-specific and label source location.
