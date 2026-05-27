# Gene-Mask PheWAS

## Module Summary

- Purpose: scan phenotypic consequences of carrying variants in a gene-mask burden set.
- Typical upstream step: gene-based burden discovery and carrier definition.
- Typical input: carrier status for gene masks, clinical/biomarker phenotypes and covariates.
- Typical software: R/GLM or cohort-specific PheWAS portals.
- Typical output: phenotype association profiles for gene/mask carriers.
- Typical downstream use: biological interpretation, pleiotropy assessment and clinical consequence prioritization.
- Notes on overlap with other modules: This is distinct from PRS-PheWAS. The predictor is gene-mask carrier status, not polygenic score.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health | Characterize broader phenotypic effects of BMI/T2D gene-mask discoveries | Carrier status for significant gene masks; UKBB representative phenotypes; AoU All by All IRS2 lookup | R v4.0.2; AstraZeneca PheWAS Portal; AoU All by All browser | Same covariates as UKBB burden tests; Bonferroni P = 2.35e-5 for 2,132 phenotype x mask associations; extract AZ portal P <0.05 | IRS2 PTV association with eGFR/CKD; metabolic/renal phenotype profiles | First record |

## Paper Records

### Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health

- Citation key: zhao-2025-wgs-metabolic-health
- Evidence location: Results, "A phenotypic association scan reveals a role for IRS2 in human kidney health"; Methods, "PheWAS of identified BMI-associated and T2D-associated genes in UKBB"; Fig. 3 legend.
- Analysis purpose: identify broader metabolic, renal and clinical phenotype associations for carriers of BMI/T2D-associated gene masks.
- Upstream step: UKBB gene-based burden discoveries.
- Input: gene-mask carrier status; UKBB representative phenotypes; AoU All by All public PheWAS lookup for IRS2.
- Software: R v4.0.2; AstraZeneca PheWAS Portal; AoU All by All browser.
- Parameters: same covariates as genome-wide gene-burden tests; Bonferroni threshold 2.35e-5 for 2,132 phenotype x mask associations; AZ PheWAS Portal version UKBB 470K WES v5; extracted associations P <0.05.
- Output: gene-mask phenotype associations, including IRS2 PTV associations with eGFR and CKD.
- Downstream use: biological interpretation of IRS2 in renal health and other gene-specific metabolic mechanisms.
- Comparison to existing records: First gene-mask PheWAS module. Do not merge with `prs-phewas.md`, where predictor is PRS rather than carrier status.
- Confidence: high.

#### English Evidence

> To explore the broader phenotypic effects of our identified BMI-raising and T2D risk genes, we conducted a phenotypic association scan (PheWAS) for each gene variant mask significantly associated with T2D and BMI in our discovery analysis.

> We were intrigued to observe a new, highly statistically significant association of IRS2 PTVs with lower Cystatin-C-derived estimated glomerular filtration rate (eGFR). This effect of IRS2 PTVs on renal function was consistently observed across three different methods of GFR estimation. This association does not simply reflect the consequences of T2D-mediated chronic hyperglycemia on renal function as it was also observed in carriers of PTVs in IRS2 without a diagnosis of T2D, and effects were still observed after including T2D status as a covariate in the model.

> We ran association tests between each identified genes carriers and a list of representative phenotypes available in the UKBB using R v.4.0.2 including the same covariates we used in our genome-wide gene-burden tests. We also extracted the phenotypic associations with P < 0.05 for all genes we identified in our analysis from AstraZeneca PheWAS Portal (version: UKBB 470 K WES v.5).

> Fig. 3 | PheWAS of BMI and T2D associated genes in UKBB. The solid horizontal lines represent a Bonferroni-corrected threshold for statistical significance of 2.35 x 10-5 (0.05/2,132 Phenotype x Mask associations).

#### Chinese Interpretation

本文的 PheWAS 是 gene-mask carrier PheWAS，不是 PRS-PheWAS。作者用显著 BMI/T2D gene masks 的 carrier status 作为 predictor，在 UKBB 的代表性表型上做 association scan，covariates 与 burden test 相同。该分析发现 IRS2 PTV carriers 有更低 eGFR、更高 CKD risk，并且这种 renal association 在无 T2D 诊断者和调整 T2D status 后仍存在，支持 IRS2 对 kidney health 的独立作用。

#### Parameter Notes

- Reported: R v4.0.2; same covariates as burden test; Bonferroni P = 2.35e-5; AZ portal P <0.05; AoU All by All IRS2 lookup.
- Not reported: complete phenotype list in main extracted text; full list is in Supplementary Tables 10 and 11.
