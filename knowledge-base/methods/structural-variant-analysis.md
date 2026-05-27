# Structural Variant Analysis

## Module Summary

- Purpose: identify and test structural variants for association with phenotypes.
- Typical upstream step: WGS alignment, SV discovery/genotyping and SV QC.
- Typical input: SV call sets, quantitative/binary phenotypes and covariates.
- Typical software: DRAGEN SV caller, svimmer, GraphTyper, BOLT-LMM, logistic regression.
- Typical output: SV call set, SV phenotype associations and clinically relevant SV summaries.
- Typical downstream use: identify coding/non-coding SV effects, compare with ClinVar, and highlight WGS-specific mechanisms.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Whole-genome sequencing of 490,640 UK Biobank participants | Discover, genotype and associate SVs with UKB phenotypes | WGS data from 490,241 individuals for SV discovery/genotyping; phenotypes | DRAGEN v3.7.8 SV caller; svimmer; GraphTyper v2.7.5; BOLT-LMM; logistic regression | SVs >=50 bp; 4 genotyping models; reliable if one model PASS; quantitative LOCO residuals via BOLT-LMM then linear regression; binary logistic regression; covariates sequence center, sex, age, PCs | 1,926,132 PASS SVs and SV association examples | First record |

## Paper Records

### Whole-genome sequencing of 490,640 UK Biobank participants

- Citation key: ukbb-wgs-490640
- Evidence location: main PDF "SVs" and "SV associations"; Supplementary Word Methods "SV calling with Dragen SV caller and GraphTyper" and "Association testing for structural variants".
- Analysis purpose: call SVs at population scale and test SVs for quantitative/binary phenotype associations.
- Upstream step: WGS read processing and SV discovery/genotyping.
- Input: UKB WGS samples, DRAGEN SV calls, merged SV datasets, phenotypes and covariates.
- Software: DRAGEN v3.7.8 SV caller; svimmer; GraphTyper v2.7.5; BOLT-LMM; logistic regression.
- Parameters: DRAGEN SV caller run on 490,241 individuals in genotyping set; SVs merged with svimmer and genotyped with GraphTyper; 4 genotyping models run per variant; variant reliable if one model PASS; SVs defined as variants at least 50 bp in main text; quantitative traits tested using BOLT-LMM LOCO residuals followed by simple linear regression; binary traits tested with logistic regression; additive model using expected allele counts; covariates sequence center, sex, age and PCs; cohorts <10,000 use linear regression directly instead of BOLT-LMM; LD score regression intercept used as correction factor.
- Output: PASS SV call set and SV association statistics.
- Downstream use: PCSK9/MIP examples, ClinVar SV comparisons, noncoding/coding SV insight.
- Comparison to existing records: First structural variant analysis module.
- Confidence: high.

#### English Evidence

> We identified SVs in each individual using the DRAGEN SV caller and combined these with variants from a long-read study and the assembly-based TOPMed SV call set using svimmer. We genotyped all variants with GraphTyper and identified 1,926,132 PASS structural variants, including 517,118 duplications, 224,867 insertions and 1,184,147 deletions. SVs were defined as variants being at least 50 bp.

> We ran a structural variant (SV) genotyping pipeline similar to the one we had previously applied to 49,962 Icelanders and in for the first release of the WGS dataset, with the modification that the DRAGEN SV caller was run instead of Manta. In summary, we ran the SV caller within DRAGEN v3.7.8 to discover SVs on all 490,241 individuals in the genotyping set. We used svimmer to merge these different SV datasets and we called the resulting SVs using GraphTyper version 2.7.5.

> For each variant 4 different models for genotyping were run, a variant was considered reliable if one of them annotated the variants as PASS. When multiple models PASSed, we selected the model with the lowest duplicate error rate among them.

> We tested for association with quantitative traits based on the linear mixed model implemented in BOLT-LMM. We used BOLT-LMM to calculate leave-one-chromosome out (LOCO) residuals which we then tested for association using simple linear regression. We used logistic regression to test for the association between sequence variants and binary traits.

#### Chinese Interpretation

SV 模块覆盖 discovery、genotyping 和 association。作者用 DRAGEN v3.7.8 SV caller 在 490,241 个 genotyping set individuals 中发现 SVs，用 svimmer 合并不同 SV datasets，再用 GraphTyper v2.7.5 genotype。每个 variant 运行 4 个 genotyping models，只要一个 model PASS 就认为可靠；多个 model PASS 时选择 duplicate error rate 最低者。关联分析中，quantitative traits 先用 BOLT-LMM 计算 LOCO residuals，再用 simple linear regression；binary traits 用 logistic regression。

#### Parameter Notes

- Reported: DRAGEN v3.7.8; svimmer; GraphTyper v2.7.5; SV >=50 bp; 4 genotyping models; BOLT-LMM LOCO; logistic regression; sequence center/sex/age/PC covariates.
- Not reported: exact association command lines.
