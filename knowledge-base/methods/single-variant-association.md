# Single-Variant Association

## Module Summary

- Purpose: test individual variants for association with quantitative or binary phenotypes.
- Typical upstream step: variant calling/QC, ancestry assignment and phenotype preparation.
- Typical input: genotype dosages or expected allele counts, phenotypes and covariates.
- Typical software: REGENIE, BOLT-LMM, logistic regression depending on variant class and trait.
- Typical output: variant-level association statistics, top hits and ancestry-specific summary statistics.
- Typical downstream use: meta-analysis, locus definition, novelty comparison, PRS or sensitivity covariates.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Whole-genome sequencing of 490,640 UK Biobank participants | Run WGS SNP/small indel association analysis across ancestry cohorts | GraphTyper joint VCF converted to biallelic BGEN; 764 ICD-10 outcomes, 64 molecular and 7 anthropomorphic traits | REGENIE; PLINK for Step 1 variant selection | Variant filters: AAScore, Pass ratio, ABhet/ABhom, QD, QUAL, MAC >=25, HWE P >=1e-100, missingness <=0.1; Step 1 PLINK `--maf 0.01 --indep-pairwise 1000kb 0.1`; covariates sex, age, sequencing centre, 20 PCs | Ancestry-specific variant-level PheWAS summary statistics | First record |

## Paper Records

### Whole-genome sequencing of 490,640 UK Biobank participants

- Citation key: ukbb-wgs-490640
- Evidence location: Supplementary Word Methods "Single variant association analysis"; main PDF "Genome-wide association analysis".
- Analysis purpose: test WGS SNPs and small indels against disease and quantitative phenotypes within ancestry cohorts.
- Upstream step: GraphTyper variant calling, genotype filtering, ancestry assignment and phenotype preparation.
- Input: biallelic BGEN files converted from GraphTyper joint VCFs; binary and quantitative phenotypes; covariates.
- Software: REGENIE; PLINK for Step 1 LD-pruned variant selection.
- Parameters: exclude variants by GraphTyper metrics and per-population metrics; MAC >=25; HWE P >=1e-100; missingness <=0.1; Step 1 common LD-pruned variants using PLINK options `--maf 0.01 --indep-pairwise 1000kb 0.1`; Step 2 covariates genotype-derived sex, age at baseline, sequencing centre and first 20 genotype ancestry PCs.
- Output: ancestry-specific variant-level association results for later meta-analysis and WGS-vs-array comparison.
- Downstream use: multi-ancestry meta-analysis, significant locus definition, novel WGS hit discovery and fine-mapping improvement comparison.
- Comparison to existing records: First single-variant association module. Different from `gwas-meta-analysis`, which records combining summary statistics across cohorts/ancestries.
- Confidence: high.

#### English Evidence

> Genome-wide association analysis for individual SNPs and small indels was performed within each of the five ancestry cohorts.

> Genetic datasets were prepared consistently for each population cohort. The joint VCF files from GraphTyper were converted to biallelic BGEN 1.2 format files. Variants were excluded based on GraphTyper metrics (AAScore < 0.15, Pass ratio < 0.05, ABhet < 0.175, ABhom < 0.9, QD > 6 and QUAL < 10) as well as per-population cohort metrics (minor allele count < 25, Hardy-Weinberg equilibrium test P < 1e-100, missingness rate > 0.1).

> Association analysis for SNPs and small indels in all autosomal and chromosome X were performed using REGENIE. For Step 1 of REGENIE, we selected a set of common LD-pruned variants for each population cohort using PLINK (options: --maf 0.01 --indep-pairwise 1000kb 0.1). The resulting predictors were including as covariates in the association analysis of Step 2 of REGENIE, in addition to genotype-derived sex, age at baseline, sequencing centre, and the first 20 genotype ancestry principal components.

#### Chinese Interpretation

本文的 single-variant association 是 SNP/small indel 层面的 WGS PheWAS。GraphTyper joint VCF 先转为 biallelic BGEN，并按 GraphTyper metrics、MAC、HWE 和 missingness 过滤。REGENIE Step 1 使用每个 ancestry cohort 的 common LD-pruned variants 建模，Step 2 加入 Step 1 predictors 以及 sex、age、sequencing centre 和前 20 个 ancestry PCs 做 association。

#### Parameter Notes

- Reported: REGENIE; PLINK; MAC >=25; HWE P >=1e-100; missingness <=0.1; `--maf 0.01 --indep-pairwise 1000kb 0.1`; 20 PCs.
- Note: Extracted Word text reports `QD > 6` among excluded GraphTyper metrics; this is recorded verbatim from source, although it may reflect source phrasing or extraction.
