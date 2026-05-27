# Mendelian Randomization

## Module Summary

- Purpose: use genetic instruments to evaluate whether an exposure may causally affect an outcome.
- Typical upstream step: GWAS summary statistics and lead/instrument variant selection.
- Typical input: exposure GWAS summary statistics, outcome GWAS summary statistics, LD information and instrument sets.
- Typical software: MendelianRandomization R package, MRLocus, MR-Egger, MR-link-2, MR-PCA.
- Typical output: MR estimates, confidence intervals, sensitivity analyses and target-gene causal interpretation.
- Typical downstream use: drug target evaluation and causal hypothesis prioritization.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Genetic analysis of circulating metabolic traits in 619,372 individuals | Evaluate causal links from 249 metabolic traits to CAD/T2D and target-gene effects via cis-MR | Metabolic trait GWAS, CAD/T2D GWAS, lead variants, cis-region variants and LD | MendelianRandomization, MRLocus, MR-Egger, MR-link-2, MR-PCA | Genome-wide MR: 498 analyses; greedy LD pruning r2 < 0.01; IVW-MR. Cis-MR: +/-200 kb gene body, MAF > 1%, P threshold, r2 < 0.01; MR-link-2/MR-PCA defaults include MAF > 0.005, +/-250 kb, LD variance explained 99% | Genome-wide MR and cis-MR estimates for metabolic traits and disease outcomes | First record |

## Paper Records

### Genetic analysis of circulating metabolic traits in 619,372 individuals

- Citation key: tambets-2026-metabolic-traits
- Evidence location: Results, "Rethinking causality in metabolomics"; Methods, "Genome-wide Mendelian randomization" and "Cis-Mendelian randomization".
- Analysis purpose: test whether circulating metabolic traits have causal effects on CAD/T2D and whether specific metabolic gene targets have disease-relevant effects.
- Upstream step: GWAS/meta-analysis, lead variant definition and LD pruning.
- Input: 249 metabolic trait GWAS results; CAD and T2D GWAS summary statistics; cis-region variants around target genes; UKBB/Pan-UKBB EUR LD information.
- Software: MendelianRandomization R package; MRLocus; MR-Egger; MR-link-2; MR-PCA.
- Parameters: genome-wide MR used 249 traits x 2 diseases = 498 analyses; instruments from lead variants with greedy LD pruning at r2 < 0.01; multiplicative random-effects IVW-MR. Cis-MR used variants within +/-200 kb of target gene body, MAF > 1%, P threshold and r2 < 0.01; IVW-MR weights = delta; MR-link-2/MR-PCA harmonized to UK10K and used defaults including MAF > 0.005, +/-250 kb region, instrument threshold and 99% LD matrix variance explained.
- Output: MR estimates for metabolic trait-disease and target gene-disease relationships.
- Downstream use: drug target evaluation for BCAA catabolism pathway and interpretation of observational metabolite-disease associations.
- Comparison to existing records: First record.
- Confidence: high.

#### English Evidence

> We performed genome-wide Mendelian randomization between all 249 metabolic traits and two diseases, CAD and T2D, resulting in a total of 498 analyses. For each metabolic trait, we identified instrumental variables using a greedy LD pruning approach applied to its lead variants with MAF > 1%. This involved: (1) assigning the lead with the lowest P value in the initial set to the instrument set; (2) discarding that variant and all variants in LD with it (r2 > 0.01) from the initial set; and (3) repeating steps A and B until no variants remained in the initial set. For the Mendelian randomization analysis itself, we used multiplicative random-effects inverse-variance weighted Mendelian randomization (IVW-MR) (implemented in MendelianRandomization R package) as recommended in recent guidelines.

> For the primary cis-Mendelian randomization analysis, we included only variants from the +/-200 kb region around the gene body of the target gene that had MAF > 1%. For instrument selection, we used the LD information from the UKBB Genomics England imputation (Pan-UKBB EUR subset, n = 413,897) and used greedy pruning strategy to only retain variants with P < 5e-8 and r2 < 0.01. We performed the primary cis-Mendelian randomization analysis using two pleiotropy-robust methods that we found to perform well in the cis-Mendelian randomization context in our previous benchmark study: multiplicative random-effects IVW-MR implemented in the MendelianRandomization R package and MRLocus. For the IVW-MR method, we also specified weights = delta. We also repeated the same analysis using MR-Egger.

> To further assess the robustness of our Mendelian randomization results, we also tested two other cis-Mendelian randomization methods: MR-link-2 and MR-PCA. The advantage of these methods is that instead of requiring instrument selection via LD pruning, they explicitly model the LD between all associated variants in the cis region.

#### Chinese Interpretation

本文有两层 MR。第一层是 genome-wide MR：以 249 个 metabolic traits 为 exposures、CAD 和 T2D 为 outcomes，总共 498 个分析；工具变量来自每个代谢性状的 lead variants，并用 greedy LD pruning 保留相互独立的 instruments，阈值为 r2 < 0.01，分析方法为 multiplicative random-effects IVW-MR。第二层是 cis-MR：围绕候选 target gene 的 cis 区域选择变异，用更强调局部机制的方式评估 drug target 或 pathway 对疾病的影响；主方法包括 IVW-MR 和 MRLocus，并用 MR-Egger、MR-link-2、MR-PCA 做稳健性分析。

#### Parameter Notes

- Reported: 498 genome-wide MR analyses; MAF > 1% for instruments; greedy pruning r2 < 0.01; IVW-MR; cis +/-200 kb; MRLocus; MR-Egger; MR-link-2; MR-PCA; UK10K harmonization; MR-link-2/MR-PCA default settings including MAF > 0.005, +/-250 kb and 99% LD variance explained.
- Not reported: exact R command lines in extracted text.
