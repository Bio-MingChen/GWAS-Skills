# Variant Annotation

## Module Summary

- Purpose: convert raw WGS/WES variants into analysis-ready functional classes and annotations.
- Typical upstream step: WGS/WES sequencing and joint variant calling.
- Typical input: jointly called variants, genotype QC metrics and transcript annotations.
- Typical software: Graphtyper, Hail, VEP, LOFTEE, CADD, REVEL.
- Typical output: filtered SNP/indel sets and functional categories such as PTV, missense and synonymous variants.
- Typical downstream use: variant mask creation for gene-based burden tests, replication and carrier lookups.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health | Process and annotate UKBB WGS coding variants for gene-mask burden tests | UKBB WGS jointly called SNPs/indels | Graphtyper; Hail v0.2; VEP v108.2; LOFTEE; CADD v1.7; REVEL | WGS average depth 32.5x; split/normalize multi-allelic sites; filter AB/QD/QUAL/missingness; autosomes + chrX protein-coding transcripts only | PTV, missense and synonymous coding variant annotations | First record |
| Whole-genome sequencing of 490,640 UK Biobank participants | Generate and annotate UKB WGS SNP/indel/SV resources and compare coding/UTR variant capture with WES | UKB WGS CRAM/gVCF data; GraphTyper and DRAGEN call sets; WES comparison data | GraphTyper v2.7.5; DRAGEN v3.7.8; Hail; Plink2; VEP release 101; LOFTEE; ClinVar; CADD; REVEL; MTR | GraphTyper reliable variants by AAscore and duplicate inconsistencies; DRAGEN release 2 PASS biallelic variants; pLoF gnomAD AF <1%; LOFTEE HC pLoF canonical transcripts | WGS SNP/indel call sets, PASS DRAGEN variants, pLoF/P/LP variants and coding/UTR comparison to WES | Broader resource-level variant calling/annotation workflow; includes SV and UTR/coding comparison rather than only burden-test masks |

## Paper Records

### Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health

- Citation key: zhao-2025-wgs-metabolic-health
- Evidence location: Methods, "UKBB WGS data processing"; Reporting Summary.
- Analysis purpose: define high-confidence coding variant classes for downstream rare variant burden masks.
- Upstream step: UKBB WGS sequencing and joint variant calling.
- Input: UKBB WGS variants from 490,640 participants.
- Software: Graphtyper; Hail v0.2; VEP v108.2; LOFTEE; CADD v1.7; REVEL.
- Parameters: Illumina NovaSeq 6000 average depth 32.5x; split and normalize multi-allelic sites; filter ABHet <0.175, ABHom <0.9, QD <6, QUAL <10 and call rate <90%; European cohort HWE P <1e-100 removed for European-only analysis; include autosomes and chromosome X variants within Ensembl protein-coding transcripts.
- Output: annotated coding variants including PTV, missense and synonymous classes.
- Downstream use: BOLT-LMM gene-based burden masks, AoU replication masks, ALSPAC IRS2 carrier lookup.
- Comparison to existing records: First variant annotation module.
- Confidence: high.

#### English Evidence

> The WGS of UKBB participants is described in detail in ref. 7. In brief, 490,640 UKBB participants were sequenced to an average depth of 32.5x using Illumina NovaSeq 6000 platform. Variants were jointly called using Graphtyper, which resulted in 1,037,556,156 and 101,188,713 high-quality single-nucleotide polymorphisms (SNPs) and indels, respectively.

> We further processed the jointly called genotype data in Hail v.0.2, where multi-allelic sites were first split and normalized. Variants were then filtered based on low allelic balance (ABHet <0.175, ABHom <0.9), low quality-by-depth (QD) normalized score (QD <6), low phred-scaled quality score (QUAL <10) and high missingness (call rate <90%).

> Variants were annotated using Ensembl variant effect predictor (VEP) v.108.2 with the LOFTEE plugin. Combined annotation-dependent depletion (CADD) annotations were based on precomputed CADD v.1.7 annotations for all SNPs and gnomAD v.4 indels. REVEL annotations were obtained from the 3 May 2021 release of precomputed REVEL scores for all SNPs. The PTV category is the combination of stop-gained, frameshift, splice acceptor and splice donor variants. The missense and synonymous variants were adopted directly from VEP. Only the variants on autosomes and chromosome X, which were within ENSEMBL protein-coding transcripts, were included in our downstream analysis.

#### Chinese Interpretation

该模块负责从 UKBB WGS joint calls 得到可用于 burden test 的 coding variant annotations。作者用 Graphtyper joint calling，随后在 Hail 中 split/normalize multi-allelic sites 并按 allele balance、quality-by-depth、QUAL 和 missingness 过滤。功能注释使用 VEP v108.2 与 LOFTEE，CADD 和 REVEL 提供 deleteriousness/missense 评分。下游 masks 依赖这些注释，尤其是 LOFTEE high-confidence PTV 和 REVEL missense thresholds。

#### Parameter Notes

- Reported: Graphtyper; Hail v0.2; VEP v108.2; LOFTEE; CADD v1.7; REVEL; ABHet, ABHom, QD, QUAL and call-rate filters.
- Not reported: exact Hail script.

### Whole-genome sequencing of 490,640 UK Biobank participants

- Citation key: ukbb-wgs-490640
- Evidence location: Supplementary Word Methods: "SNP and indel calling with GraphTyper", "DRAGEN aggregated dataset processing and QC", "Putative LoF (Loss-of-function), Pathogenic/Likely pathogenic (P/LP) variant annotation"; main PDF "SNPs and indels".
- Analysis purpose: create high-quality WGS variant call sets and annotate coding/clinical variant classes for downstream association analyses.
- Upstream step: WGS sequencing and CRAM/gVCF processing.
- Input: 491,559 samples for GraphTyper joint calling; DRAGEN single-sample and aggregated WGS datasets; WES comparison data.
- Software: GraphTyper v2.7.5; DRAGEN v3.7.8; Hail; Plink2; VEP release 101; LOFTEE; ClinVar; CADD; REVEL; MTR.
- Parameters: GraphTyper reliable SNPs/indels by AAscore >0.5 and <5 duplicate inconsistencies in main text; DRAGEN release 2 split multi-allelic variants into biallelic variants and applied cohort-level ML filtering; pLoF defined as high-impact stop lost/gained, start lost, frameshift, splice donor/acceptor variants with gnomAD AF <1%; only LOFTEE HC pLoF in canonical transcript used for analysis; P/LP from ClinVar pathogenic/likely pathogenic without conflicting classification.
- Output: SNP/indel call sets, DRAGEN PASS variants, pLoF/P/LP variants, and WGS-vs-WES annotation comparison.
- Downstream use: single variant association, rare-variant collapsing analysis, UTR analysis and clinical variant carrier summaries.
- Comparison to existing records: This paper is a resource-generation workflow with multiple call sets. The Zhao 2025 burden paper used a narrower variant annotation workflow for BMI/T2D gene masks.
- Confidence: high.

#### English Evidence

> We called 1,037,556,156 SNPs and 101,188,713 indels using GraphTyper. Most variants, 1,025,188,151 (98.80%) SNPs and 97,190,353 (96.05%) indels, were reliable (AAscore >0.5 and <5 duplicate inconsistencies; Supplementary Methods). All GraphTyper analyses are restricted to this set unless otherwise noted.

> We ran GraphTyper (v2.7.5) using the `genotype` subcommand.

> Release 2 was further processed with the aim of reducing the data footprint and applying QC filters to improve genotyping rate and genotype consistency. This created the 500K WGS DRAGEN aggregated dataset release 2 (May 2024). First, multi-allelic variants are split into bi-allelic variants. For each of these, the DRAGEN ML cohort level filtering is applied.

> The pLoF variants were defined as alterations with high function impact (stop lost/gained, start lost, frameshift, splice donor/acceptor) in WES target region using VEP (release 101, hg38), with gnomAD allele frequency <1%. LOFTEE was used to distinguish high-confidence (HC) pLoF variants from potential annotation artifacts by applying stringent filtering criteria. Only the LOFTEE-predicted HC pLoF variants in the canonical transcript were considered for analysis.

#### Chinese Interpretation

本文的 variant annotation/calling 范围比前一篇 rare burden paper 更广，是 UKB WGS resource 的基础层。作者提供 GraphTyper joint calling、DRAGEN single-sample calling 和 DRAGEN aggregated release 2 等多个 SNP/indel call sets，并用 VEP/LOFTEE/ClinVar 等注释 pLoF/P/LP variants。下游 association 分析根据不同任务使用不同 call set：single variant GWAS 主要用 GraphTyper，rare collapsing 使用 DRAGEN datasets，SV analysis 使用 SV caller 与 GraphTyper genotyping。

#### Parameter Notes

- Reported: GraphTyper v2.7.5; DRAGEN v3.7.8; VEP release 101; LOFTEE; AAscore >0.5; duplicate inconsistencies <5; gnomAD AF <1%; LOFTEE HC canonical pLoF.
- Not reported in extracted text: full GraphTyper/DRAGEN commands beyond command fragments and pipeline descriptions.
