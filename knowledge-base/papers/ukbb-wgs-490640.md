# Whole-genome sequencing of 490,640 UK Biobank participants

## Metadata

- Citation key: ukbb-wgs-490640
- Journal/year: Nature, 2025
- DOI: https://doi.org/10.1038/s41586-025-09272-9
- Study type: population-scale WGS resource paper, variant calling/QC, single-variant GWAS/PheWAS, multi-ancestry meta-analysis, rare-variant collapsing analysis, UTR collapsing, SV analysis
- Phenotype: 764 ICD-10 disease outcomes, 64 molecular phenotypes, 7 anthropometric traits; rare-variant collapsing PheWAS used 687 binary and 64 quantitative phenotypes
- Ancestry/population: UK Biobank WGS; five ancestry cohorts used for association analysis (AFR, ASJ, EAS, NFE, SAS)
- Sample size: 490,640 successfully sequenced UKB participants; GraphTyper joint calling used 491,559 samples including primary samples, accidental replicates and technical replicates; region-based collapsing analysis after QC used 460,552 samples
- Source files:
  - `C:\Users\86460\Desktop\Phewas\Whole-genome sequencing of 490,640 UK Biobank participants\Whole-genome sequencing of 490,640 UK Biobank participants.pdf`
  - `C:\Users\86460\Desktop\Phewas\Whole-genome sequencing of 490,640 UK Biobank participants\41586_2025_9272_MOESM1_ESM.docx`
  - `D:\PhDResearch\LiuLab\Projects\GWAS-KG-skills\knowledge-base\sources\ukbb-wgs-490640-main.md`
  - `D:\PhDResearch\LiuLab\Projects\GWAS-KG-skills\knowledge-base\sources\ukbb-wgs-490640-supplementary-methods.md`
- Extraction date: 2026-05-26

## Main Idea

- Evidence location: main PDF, abstract/introduction, page 1; supplementary Word methods for analysis workflow details.

### English Evidence

> Whole-genome sequencing provides an unbiased and complete view of the human genome and enables the discovery of genetic variation without the technical limitations of other genotyping technologies. Here we report on whole-genome sequencing of 490,640 UK Biobank participants, building on previous genotyping effort. This advance deepens our understanding of how genetics associates with disease biology and further enhances the value of this open resource for the study of human biology and health.

> Coupling this dataset with rich phenotypic data, we surveyed within- and cross-ancestry genomic associations and identified novel genetic and clinical insights. Although most associations with disease traits were primarily observed in individuals of European ancestries, strong or novel signals were also identified in individuals of African and Asian ancestries. With the improved ability to accurately genotype structural variants and exonic variation in both coding and UTR sequences, we strengthened and revealed novel insights relative to whole-exome sequencing analyses.

> The aims of the current study are twofold: to describe and characterize the UKB 490,640 WGS resource; and to highlight some initial examples of unique insights and future avenues for exploration.

### Chinese Interpretation

本文的核心目标不是围绕某一个疾病做单一 GWAS，而是发布并系统表征 UK Biobank 490,640 人的 WGS 资源，并展示该资源相对 array imputation 和 WES 的增益。作者重点展示 WGS 对 rare variants、non-coding/UTR variants、SVs 和 coding variants 的更完整捕获，并结合丰富表型做单变异关联、多 ancestry meta-analysis、rare-variant collapsing PheWAS、UTR collapsing 和 SV association，从而发现新的遗传和临床线索。

### Main Contribution

- 构建并表征 UKB 490,640 人 WGS 资源，报告 SNP/indel、SV 和 DRAGEN/GraphTyper 等 call sets。
- 在 5 个 ancestry cohorts 中进行 single-variant association 和 multi-ancestry meta-analysis。
- 使用 WGS 和 WES 对 rare protein-coding collapsing analyses 进行对比，展示 WGS 对部分 gene-phenotype associations 的增益。
- 扩展 rare-variant collapsing 到 UTR/non-coding 区域，并开展 SV association analysis。

## Method Modules Identified

| Module | Present | Evidence location | Notes |
|---|---:|---|---|
| wgs-processing-qc | yes | Supplementary Methods: Sequence data processing; Supplementary Notes 1-3 | deCODE/Sanger pipelines, functional equivalence, CRAM/gVCF/BQSR outputs, sample QC thresholds |
| genotype-concordance-qc | yes | Supplementary Methods: Genotype Concordance Workflow; UK Biobank Array Data Preparation | NRD <2%, bcftools stats, PLINK/CrossMap array liftover to GRCh38 |
| variant-annotation | yes | Supplementary Methods: SNP/indel calling, DRAGEN processing, pLoF/P/LP annotation | GraphTyper, DRAGEN, VEP, LOFTEE, ClinVar, CADD, REVEL, MTR |
| clinical-variant-carrier-analysis | yes | Main: Loss-of-function variants in WGS; Supplementary Methods: pLoF/P/LP annotation | pLoF/P/LP carrier counts, ACMG genes, WGS-vs-WES carrier comparison |
| ancestry-assignment | yes | Supplementary Methods: Ancestry assignment | random forest classifier trained on gnomAD v3.1 using 16 PCs |
| single-variant-association | yes | Supplementary Methods: Single variant association analysis | REGENIE for SNPs/small indels, Step 1 LD-pruned variants, Step 2 covariates |
| ld-clumping | yes/auxiliary | Supplementary Methods: Single variant association analysis; Multi-ancestry meta-analysis | PLINK LD pruning for REGENIE Step 1 and distance-based top-hit/locus definition |
| gwas-meta-analysis | yes | Supplementary Methods: Multi-ancestry meta-analysis of variant-level PheWAS | Metal fixed-effect IVW and GWAMA random effects |
| sequencing-platform-comparison | yes | Main: Genome-wide association analysis; Rare-coding-variant association studies with WES and WGS | WGS vs imputed array top hits; WGS vs WES rare-variant collapsing and coverage comparison |
| gene-based-burden-test | yes | Supplementary Methods: Region-based PheWAS methods | rare variant collapsing/gene-level analysis using Fisher exact and linear regression |
| utr-collapsing-analysis | yes | Supplementary Methods: UTR analysis and UTR significance threshold | UTR-only and CDS+UTR models; CADD >5; P <= 1e-8 |
| structural-variant-analysis | yes | Supplementary Methods: SV calling and association testing | DRAGEN SV caller, svimmer, GraphTyper, BOLT-LMM/logistic regression |

## Paper-Level Workflow

1. Sequence UKB participants and process CRAM/gVCF/BQSR outputs at deCODE, Sanger and AstraZeneca-compatible pipelines with sample QC.
2. Check sample identity and platform concordance using WGS/WES/array genotype concordance workflows.
3. Call SNPs/indels with GraphTyper and DRAGEN workflows; call SVs with DRAGEN SV caller, svimmer and GraphTyper.
4. Annotate functional/clinical variant classes including pLoF/P/LP variants and perform ACMG/carrier summaries.
5. Assign participants to ancestry groups using gnomAD-trained random forest classification.
6. Run single-variant association analysis in ancestry cohorts with REGENIE, including PLINK LD-pruned variants for Step 1.
7. Define WGS top hits/loci and compare WGS against imputed-array GWAS for novel top hits and new lead variants.
8. Meta-analyze ancestry-specific variant-level PheWAS summary statistics with fixed-effect IVW and random-effect models.
9. Run WGS/WES rare coding collapsing PheWAS and compare platform-specific gene-phenotype associations.
10. Extend collapsing analysis to UTRs and combined CDS+UTR models.
11. Run SV association tests for quantitative and binary traits.

## Open Extraction Questions

- Some PDF text contains encoding artifacts around symbols, but the Word-extracted methods are mostly readable.
