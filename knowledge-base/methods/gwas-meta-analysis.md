# GWAS Meta-Analysis

## Module Summary

- Purpose: estimate variant-trait associations within cohorts/ancestries and combine summary statistics across cohorts or ancestries.
- Typical upstream step: genotype QC, imputation, phenotype definition, ancestry/PCA.
- Typical input: imputed allelic dosages, covariates, cohort GWAS summary statistics.
- Typical software: PLINK2, BCFtools/metal, METASOFT.
- Typical output: cohort/ancestry GWAS summary statistics and cross-ancestry meta-analysis summary statistics.
- Typical downstream use: COJO, fine-mapping, PRS construction, TWAS.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Biological insights into schizophrenia from ancestrally diverse populations | Build AFR and cross-ancestry schizophrenia GWAS resources | Imputed allelic dosages; age, sex, 10 ancestry PCs; cohort/ancestry summary statistics | PLINK2 v2.00a6LM; BCFtools/metal; METASOFT v2.0.1 | Logistic regression; inverse variance weighted fixed-effects meta-analysis; Han and Eskin RE2 secondary model | AFR GWAS and cross-ancestry meta-analysis up to 95,315 cases and 897,528 controls | First record |
| Genetic analysis of circulating metabolic traits in 619,372 individuals | Build ancestry-specific and meta-analysis GWAS for 249 NMR metabolic traits | Inverse-normalized NMR traits; imputed genotypes; sex, age, age squared and genotype PCs | regenie v3.1.1 | Step 1 whole-genome model; step 2 linear regression; MAF/MAC/HWE/missingness/INFO filters; fixed-effect IVW meta_EUR and meta_ALL | 88,127 common/low-frequency locus-trait associations from 8,398 loci | Different phenotype class and software; uses regenie and explicit meta_EUR/meta_ALL design rather than PLINK2/BCFtools schizophrenia case-control GWAS |
| Whole-genome sequencing of 490,640 UK Biobank participants | Meta-analyze variant-level PheWAS summary statistics across ancestry cohorts | REGENIE ancestry-specific summary statistics for 68 quantitative traits and 228 ICD-10 outcomes | Metal; GWAMA; genpwr | Fixed-effect IVW; random-effect meta-analysis; I2 heterogeneity; P <=5e-8 loci; +/-500 kb merge; MHC single region; novelty by GWAS Catalog/OpenTargets +/-250 kb | Multi-ancestry variant-level PheWAS loci and novel hits | Resource-wide PheWAS meta-analysis, not disease-specific GWAS |

## Paper Records

### Biological insights into schizophrenia from ancestrally diverse populations

- Citation key: biological-insights-schizophrenia-diverse-populations
- Evidence location: Methods, "GWASs, replication and meta-analysis"; Code availability/reporting summary.
- Analysis purpose: generate cohort/ancestry GWAS and combined cross-ancestry summary statistics.
- Upstream step: genotype imputation, QC, ancestry PCs.
- Input: imputed allelic dosages; schizophrenia case-control status; age, sex, ten ancestry PCs; cohort-level summary statistics.
- Software: PLINK2; BCFtools/metal; METASOFT.
- Parameters: logistic regression; adjust age, sex, ten ancestry PCs; inverse variance weighted/fixed-effects meta-analysis; secondary Han and Eskin RE2 random-effects model.
- Output: GWAS summary statistics used for COJO and downstream analyses.
- Confidence: high.

#### English Evidence

> We performed primary GWASs of schizophrenia in CSP/MVP, COGS, MGS, and PAARTNERS using imputed allelic dosages and logistic regression, as implemented in PLINK2, adjusting for age, sex and ten ancestry principal components (PCs).

> We meta-analysed results across cohorts and ancestries using inverse variance weighted or fixed-effects meta-analysis as implemented in BCFtools/metal, with secondary consideration of Han and Eskin's random-effects model (RE2) with heterogeneity, which is implemented in the METASOFT package.

> Data analysis QC, PCA, variant level descriptive statistics, association testing, polygenic scoring: PLINK2 v2.00a6LM. Meta-analysis: METASOFT v2.0.1.

#### Chinese Interpretation

作者先在 CSP/MVP、COGS、MGS、PAARTNERS 等队列中用 PLINK2 对 imputed dosage 做 schizophrenia case-control logistic regression，并调整 age、sex 和 10 个 ancestry PCs。随后跨 cohort 和 ancestry 使用 inverse variance weighted/fixed-effects meta-analysis 合并结果，主要实现为 BCFtools/metal；同时用 METASOFT 的 Han and Eskin RE2 heterogeneity model 做 secondary analysis。

#### Parameter Notes

- Reported: logistic regression; age, sex, ten ancestry PCs; fixed-effects IVW; RE2 heterogeneity secondary model; PLINK2 v2.00a6LM; METASOFT v2.0.1.
- Not reported: exact PLINK2/metal command line in extracted text.

### Genetic analysis of circulating metabolic traits in 619,372 individuals

- Citation key: tambets-2026-metabolic-traits
- Evidence location: Results, "Association testing and meta-analysis"; Methods, "Association testing and meta-analysis".
- Analysis purpose: perform GWAS for 249 circulating metabolic traits across EstBB and UKBB ancestry groups, then combine results into European-only and all-ancestry fixed-effect meta-analyses.
- Upstream step: NMR metabolic trait QC/normalization and genotype imputation.
- Input: inverse-normalized metabolic traits; genotype calls or genotyping data for regenie step 1; imputed genotypes for association testing; sex, age, age squared and genotype PCs.
- Software: regenie v3.1.1.
- Parameters: EstBB PC1-PC10; UKBB PC1-PC20; step 1 variants MAF >= 1%, MAC >= 20, HWE P threshold, missingness <= 0.1; step 2 variants MAC >= 20 and INFO >= 0.6; fixed-effect inverse-variance meta_EUR and meta_ALL.
- Output: ancestry-specific GWAS results; meta_EUR and meta_ALL summary statistics; lead variants and locus-trait associations.
- Downstream use: lead variant/locus definition, LDSC genetic correlation, SuSiE fine-mapping, colocalization and MR.
- Comparison to existing records: Unlike the schizophrenia paper's case-control PLINK2/BCFtools workflow, this paper uses quantitative NMR traits, regenie, explicit two-step mixed-model style association testing, and two fixed-effect meta-analysis scopes.
- Confidence: high.

#### English Evidence

> We conducted genome-wide association tests for each of the seven genetic ancestry groups separately using regenie v3.1.1, with sex, age, age squared and the top principal components (PCs) of the genotype data used as covariates (PC1-PC10 for EstBB, PC1-PC20 for UKBB). For step 1 (whole-genome model), we used genotype calls for UKBB and genotyping data for EstBB and included variants with a MAF of at least 1%, a minor allele count of at least 20, Hardy-Weinberg equilibrium exact test P values of 10-5 or less, and maximum per-variant and per-sample missing genotype rates of 0.1. For step 2 (association testing using a linear regression model), we used imputed genotypes and selected variants with a minor allele count of at least 20 and an imputation INFO score of at least 0.6.

> We performed two different inverse-variance weighted fixed-effect meta-analyses: meta_EUR on individuals of predominantly European genetic ancestry (EstBB cohort and EUR genetic ancestry group of UKBB), and meta_ALL which encompasses all seven genetic ancestry groups from UKBB and EstBB.

#### Chinese Interpretation

该文的 GWAS/meta-analysis 是定量代谢性状分析：先对 249 个 NMR metabolic traits 在 7 个 genetic ancestry groups 中分别用 regenie v3.1.1 做 GWAS，再做两个 fixed-effect IVW meta-analysis。meta_EUR 合并 EstBB 和 UKBB_EUR；meta_ALL 合并 EstBB 及 UKBB 的所有 ancestry groups。和上一篇 schizophrenia 文献相比，本篇的核心差异是 phenotype 为连续 NMR 分子性状、软件为 regenie、协变量包含 age squared 且 UKBB 使用前 20 个 PCs。

#### Parameter Notes

- Reported: regenie v3.1.1; sex, age, age squared; EstBB PC1-PC10; UKBB PC1-PC20; MAF/MAC/HWE/missingness/INFO filters; fixed-effect IVW meta-analysis.
- Not reported: exact regenie command line in extracted text.

### Whole-genome sequencing of 490,640 UK Biobank participants

- Citation key: ukbb-wgs-490640
- Evidence location: Supplementary Word Methods, "Multi-ancestry meta-analysis of variant-level PheWAS".
- Analysis purpose: combine ancestry-specific WGS variant-level association results to identify cross-ancestry loci and assess heterogeneity/novelty.
- Upstream step: single-variant association analysis by ancestry cohort.
- Input: GWAS summary statistics from five ancestries for 68 quantitative traits and 228 ICD-10 disease outcomes with cases >=200 in each ancestry.
- Software: Metal; GWAMA; genpwr.
- Parameters: fixed-effects inverse-variance weighted meta-analysis; random-effect meta-analysis; I2 statistic for heterogeneity; genome-wide significant variants P <=5e-8; flanking region +/-500 kb around each variant and iterative merging; most significant variant in merged region as sentinel variant; MHC chr6:25.5-34.0 Mb treated as a single region; novelty check against GWAS Catalog and OpenTargets by +/-250 kb around reported GWAS loci.
- Output: meta-analysis significant loci, sentinel variants, heterogeneity metrics and novel/reported locus labels.
- Downstream use: compare WGS to imputed array GWAS, identify ancestry-specific/non-NFE-driven associations and novel hits.
- Comparison to existing records: This is a broad UKB WGS PheWAS meta-analysis across many traits, whereas prior entries were disease or molecular-trait specific.
- Confidence: high.

#### English Evidence

> We meta-analyzed GWAS summary statistics from five ancestries for 68 quantitative traits and 228 ICD-10 disease outcomes with cases >=200 participants in each ancestry, representing a total of 482,329 UK Biobank participants. Power analysis was done with the genpwr R package under the following assumptions: additive genetic model, risk allele frequency 20%, alpha 5x10-8, difference in means 0.1 for quantitative traits, odds ratio 1.25 for binary disease outcomes. We performed the fixed-effects meta-analysis using Metal and the inverse-variance weighted method. We also conducted random-effect meta-analysis using GWAMA. We performed the heterogeneity analysis and used the I2 statistic to identify variants that have different effect sizes across populations.

> To define genome-wide significant loci for each trait, we first extracted all genome-wide significant variants (P <= 5 x 10-8) and the flanking region (+/-500 Kb) around each variant, we then iteratively merged all regions until no overlapping regions remained. The most significant variant in each merged region was defined as the sentinel variant. The whole MHC region (chr6:25.5-34.0Mb) was treated as a single genomic region.

#### Chinese Interpretation

本文的 meta-analysis 是 variant-level PheWAS 的跨 ancestry 汇总。作者先在各 ancestry cohort 内做 REGENIE 单变异关联，再对 68 个 quantitative traits 和 228 个 ICD-10 outcomes 做 fixed-effect IVW meta-analysis，同时用 GWAMA 做 random-effect analysis，并用 I2 评估 heterogeneity。显著 loci 的定义是以 P <=5e-8 variants 为中心取 +/-500 kb，并迭代合并重叠区域，区域内最显著 variant 作为 sentinel。

#### Parameter Notes

- Reported: five ancestries; 68 quantitative traits; 228 ICD-10 outcomes; Metal; GWAMA; IVW; random effects; I2; P <=5e-8; +/-500 kb; MHC chr6:25.5-34.0 Mb.
- Not reported: exact Metal/GWAMA command line.
