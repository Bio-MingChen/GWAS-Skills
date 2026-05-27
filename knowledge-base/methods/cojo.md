# COJO

## Module Summary

- Purpose: identify statistically independent association signals while accounting for LD among nearby variants.
- Typical upstream step: GWAS or cross-ancestry GWAS meta-analysis.
- Typical input: GWAS summary statistics plus ancestry-matched or ancestry-relevant genotype reference data for LD.
- Typical software: GCTA COJO.
- Typical output: conditionally independent SNPs/signals used for locus counting, interval definition, and downstream fine-mapping.
- Typical downstream use: define fine-mapping intervals, compare loci across ancestries, connect conditionally independent SNPs to enhancer-gene links.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Biological insights into schizophrenia from ancestrally diverse populations | Resolve genome-wide significant associations into statistically independent signals | Single- and multi-ancestry GWAS results; MVP AFR/EUR reference genotyping data; CONVERGE EAS reference data | GCTA COJO v1.94.1 | Default COJO parameters; ancestry-specific LD references | Average 354 independent signals in three-ancestry meta-analysis; 1,204 unique SNPs spanning 370 autosomal loci | First record |
| Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health | Select independent common GWAS variants for PRS covariate sensitivity analysis | Existing single-variant GWAS summary statistics for each trait | GCTA-COJO | Independent genome-wide significant variants, P < 5e-8 | Trait PRS used as additional covariate in burden analysis | Auxiliary sensitivity step, not main discovery COJO |

## Paper Records

### Biological insights into schizophrenia from ancestrally diverse populations

- Citation key: biological-insights-schizophrenia-diverse-populations
- Evidence location: Results, "Cross-ancestry GWAS of schizophrenia"; Methods, "GWASs, replication and meta-analysis"; reporting summary.
- Analysis purpose: collapse dense genome-wide significant association results into conditionally independent signals using LD-aware conditional/joint analysis.
- Upstream step: primary GWAS and fixed-effects cross-ancestry meta-analysis.
- Input: single- and multi-ancestry GWAS results; ancestry-specific reference genotyping data for AFR/EUR from MVP and EAS from CONVERGE.
- Software: GCTA COJO; reporting summary states GCTA v1.94.1.
- Parameters: default COJO parameters; specific COJO thresholds not otherwise reported in extracted text.
- Output: COJO SNPs/conditionally independent variants.
- Downstream use: SuSiE fine-mapping intervals, enhancer-promoter ABC-MAX filtering, reporting independent signals.
- Confidence: high.

#### English Evidence

> We resolved 22,035 genome-wide significant associations (excluding 4,535 mapping to the extended MHC region) into an average of 354 statistically independent signals (346 in EUR, 353 in EAS and 363 in AFR LD reference panels; Supplementary Table 2) using conditional and joint (COJO) multi-SNP analysis (Fig. 2b and Methods), which accounts for LD among nearby variants.

> We applied COJO, as implemented in the genome-wide complex trait analysis (GCTA) software and using default parameters, to identify independent autosomal SNPs in single- and multi-ancestry GWAS results. We obtained COJO SNPs by ancestry, using MVP reference genotyping data for AFR and EUR; for EAS, we used available data from the CONVERGE study.

> Conditional analysis and heritability estimation: GCTA v1.94.1 (https://cnsgenomics.com/software/gcta)

#### Chinese Interpretation

本文在 GWAS/meta-analysis 后使用 GCTA 的 COJO 做条件和联合多 SNP 分析，目的是在考虑附近变异 LD 的情况下，把大量 genome-wide significant associations 解析为统计独立信号。该步骤使用 ancestry 对应的 LD/reference genotype 数据：AFR 和 EUR 来自 MVP，EAS 来自 CONVERGE。作者说明使用 default parameters，但主文抽取文本没有给出更细的 COJO 阈值。

#### Parameter Notes

- Reported: GCTA COJO; default parameters; ancestry-specific reference genotyping panels; GCTA v1.94.1.
- Not reported: exact COJO command line and any non-default threshold.

### Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health

- Citation key: zhao-2025-wgs-metabolic-health
- Evidence location: Methods, sensitivity analysis after "Genome-wide gene-burden testing in the UKBB".
- Analysis purpose: identify independent common-variant GWAS hits to build PRS covariates for rare variant burden sensitivity analysis.
- Upstream step: existing single-variant GWAS summary statistics for BMI/T2D traits.
- Input: independent genome-wide significant variants from existing single-variant GWAS summary statistics.
- Software: GCTA-COJO.
- Parameters: P < 5 x 10-8 variants; independent variant selection by GCTA-COJO.
- Output: variants used to calculate PRS covariates.
- Downstream use: PRS-adjusted BOLT-LMM burden analysis to test whether rare variant discoveries are tagged by common-variant associations.
- Comparison to existing records: Unlike the schizophrenia paper, COJO is not the main signal-definition step here. It is an auxiliary selection step for a sensitivity covariate.
- Confidence: high.

#### English Evidence

> To test whether our significant burden test results are independent of common-variant GWAS associations, we generated polygenic risk scores for each trait and included these as covariates in our linear mixed model. Independent genome-wide significant (P < 5 x 10-8) variants from existing single-variant GWAS summary statistics for each trait were first identified using GCTA-COJO.

#### Chinese Interpretation

本文中 COJO 只用于 sensitivity analysis：从 existing single-variant GWAS summary statistics 中筛选 independent genome-wide significant variants，再用这些 variants 构建 PRS covariate，加入 rare variant burden model。它不是本文 rare variant discovery 的主分析步骤。

#### Parameter Notes

- Reported: GCTA-COJO; P < 5e-8 independent variants.
- Not reported: COJO command line and LD reference details.
