# TWAS

## Module Summary

- Purpose: test genetically regulated expression associations with GWAS traits and compare transcriptomic convergence across ancestries.
- Typical upstream step: GWAS summary statistics and transcriptomic imputation model construction.
- Typical input: GWAS summary statistics, expression prediction/imputation models, cell-type-gene pairs.
- Typical software: S-PrediXcan / MetaXcan.
- Typical output: TWAS z-scores, gene-level associations, cross-ancestry concordance/correlation.
- Typical downstream use: prioritize genes and compare with enhancer-gene or other functional genomics approaches.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Biological insights into schizophrenia from ancestrally diverse populations | Perform ancestry-stratified schizophrenia TWAS and assess EUR-AFR convergence | PsychAD brain single-nucleus transcriptomic imputation models; schizophrenia GWASs | S-PrediXcan / MetaXcan | 31 cell-type-specific models; ancestry-matched TWAS; normalize TWAS z-scores within ancestry; Bonferroni-adjusted P < 0.05 for unique genes | EUR: 629 unique genes; AFR: 5 unique genes; high EUR-AFR correlation among top-ranked genes | First record |

## Paper Records

### Biological insights into schizophrenia from ancestrally diverse populations

- Citation key: biological-insights-schizophrenia-diverse-populations
- Evidence location: Results, "EUR-AFR transcriptomic convergence"; Methods, "TWAS concordance"; Code availability/reporting summary.
- Analysis purpose: identify schizophrenia-associated genetically regulated expression and compare ancestry concordance across cell types.
- Upstream step: GWAS summary statistics and PsychAD transcriptomic imputation model preparation.
- Input: brain single-nucleus transcriptomic imputation models from PsychAD; EUR and AFR schizophrenia GWASs; common cell-type-gene pairs for concordance.
- Software: S-PrediXcan; code availability links to MetaXcan.
- Parameters: 31 cell-type-specific models; z-scores normalized within ancestry; common cell-type-gene pairs retained; ranked by meta-analysis P-value; correlation trajectories by top genes; Bonferroni-adjusted P < 0.05 in results.
- Output: TWAS z-scores, unique gene counts, cross-ancestry correlation trajectories.
- Confidence: high.

#### English Evidence

> We used single-nucleus gene-expression data from the prefrontal cortex of 920 EUR and 321 AFR donors from the PsychAD cohort to perform an ancestry-stratified transcriptome-wide association study (TWAS). Across 31 cell-type-specific models, EUR models could confidently impute 18,219 unique genes across 112,474 gene-cell-type combinations, and AFR models could confidently impute 16,956 unique genes across 74,002 gene-cell-type combinations. Integrative analysis of the 31 cell-type-specific EUR models with the expanded EUR GWAS identified 629 unique genes (Bonferroni-adjusted P < 0.05). A similar analysis using the AFR models with the AFR GWAS identified only five unique genes at the same statistical threshold.

> To perform TWAS analysis, we used brain single-nucleus transcriptomic imputation models from the PsychAD cohort. S-PrediXcan was used to perform ancestry-matched TWASs for schizophrenia GWASs. Consequently, TWAS z-scores across all cell-type-gene pairs were normalized (mean = 0; s.d. = 1) within each ancestry to more easily compare results across ancestries. To assess concordance, only common cell-type-gene pairs were retained. Genes were ranked by meta-analysis P-value (performed on scaled z-scores). Correlation was calculated amongst all common genes in each cell type.

> TWAS: S-PrediXcan (https://github.com/hakyimlab/MetaXcan)

#### Chinese Interpretation

本文使用 PsychAD 前额叶单核表达数据建立的脑单细胞类型转录组 imputation models，对 schizophrenia GWAS 做 ancestry-matched TWAS。EUR 和 AFR 分别用匹配 ancestry 的模型和 GWAS，随后把所有 cell-type-gene pair 的 TWAS z-score 在 ancestry 内标准化，保留共同 cell-type-gene pairs 比较 EUR-AFR concordance。

#### Parameter Notes

- Reported: 31 cell-type-specific models; S-PrediXcan; z-score within-ancestry normalization; common cell-type-gene pairs; Bonferroni-adjusted P < 0.05.
- Not reported: detailed S-PrediXcan command and model training hyperparameters in extracted main text.
