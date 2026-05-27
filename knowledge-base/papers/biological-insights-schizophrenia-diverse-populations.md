# Biological insights into schizophrenia from ancestrally diverse populations

## Metadata

- Citation key: biological-insights-schizophrenia-diverse-populations
- Journal/year: Nature, 2026 online publication metadata in extracted PDF; accepted 2025-12-03
- DOI: https://doi.org/10.1038/s41586-025-10000-6
- Study type: multi-ancestry schizophrenia GWAS, cross-ancestry meta-analysis, conditional analysis, fine-mapping, transcriptomic integration, PRS/PheWAS
- Phenotype: schizophrenia and related psychoses
- Ancestry/population: African ancestry, European ancestry, East Asian ancestry
- Sample size: AFR stage included 13,528 schizophrenia cases and 65,232 controls; cross-ancestry meta-analysis included up to 95,315 cases and 897,528 controls
- Source files:
  - `C:\Users\86460\Desktop\Phewas\Biological insights into schizophrenia from ancestrally diverse populations\Biological insights into schizophrenia from ancestrally diverse populations.pdf`
  - `D:\PhDResearch\LiuLab\Projects\GWAS-KG-skills\knowledge-base\sources\biological-insights-schizophrenia-diverse-populations-main.md`
  - `D:\PhDResearch\LiuLab\Projects\GWAS-KG-skills\knowledge-base\sources\biological-insights-schizophrenia-diverse-populations-esm1.md`
- Extraction date: 2026-05-26

## Main Idea

- Evidence location: main text, abstract and introduction, pages 1-2 in extracted PDF text.

### English Evidence

> Schizophrenia and related psychoses occur in all human populations, with the highest rates of diagnosis among Black individuals and those of mainly African ancestry. Decades of research have established a highly heritable and polygenic basis for schizophrenia, which is mostly shared across populations. However, a recruitment bias towards European cohorts has led to discoveries that are poorly generalizable to African populations. This exclusion of the world's most genetically diverse populations narrows our understanding of disease biology and risks exacerbating health disparities. Here we show that electronic health records linked with genomic data from the Million Veteran Program (MVP) enable a comprehensive assessment of schizophrenia genetics in populations of African ancestry in the USA. We identify ancestry-independent associations in African populations and expand the catalogue of implicated regions by more than 100 loci. Through statistical fine-mapping and integrative transcriptomic analyses, we refine disease-associated signals to consensus genes with convergent neurobiological functions.

> Building on our previous work characterizing and validating psychiatric diagnoses from electronic health records (EHRs), here we integrate genome-wide single-nucleotide polymorphism (SNP) genotyping data for more than 100,000 individuals of African ancestry (AFR) from the Million Veteran Program (MVP) and Cooperative Studies Program (CSP) #572. We comprehensively assess the replicability of major schizophrenia findings, and recapitulate characterizations of the genetic architecture that have previously been limited to populations of European (EUR) and East Asian (EAS) ancestry. Combining these results with updated results from four case-control studies and available summary statistics from the All of Us (AOU) Research Program culminated in a multi-stage genome-wide association study (GWAS) involving 13,528 individuals with schizophrenia and 65,232 control individuals of admixed African ancestry. Subsequent meta-analysis with European and East Asian data from AOU, CSP and MVP combined (CSP/MVP), FinnGen and the Psychiatric Genomics Consortium (PGC) yielded a total of 95,315 individuals with schizophrenia and 897,528 control individuals.

### Chinese Interpretation

本文针对精神分裂症 GWAS 长期偏向欧洲 ancestry 的问题，利用 MVP/CSP 等 EHR-linked genomic data 扩展非洲 ancestry schizophrenia genetics 研究，并将 AFR、EUR、EAS 数据进行跨 ancestry meta-analysis。核心贡献不是单一新方法，而是把多 ancestry GWAS、COJO 独立信号解析、SuSiE-family fine-mapping 和单细胞功能组学整合起来，用于改进 schizophrenia genetic architecture 和 causal gene 解释。

### Main Contribution

- 扩大 AFR schizophrenia GWAS 样本并进行跨 ancestry GWAS/meta-analysis。
- 用 COJO、LD-clumped interval 比较和 SuSiE-family fine-mapping 解析独立信号与 credible variants。
- 用 TWAS、ABC-MAX enhancer-gene links、scDRS 和 PRS/PheWAS 将 GWAS 信号连接到细胞类型、基因和临床表型。

## Method Modules Identified

| Module | Present | Evidence location | Notes |
|---|---:|---|---|
| gwas-meta-analysis | yes | Methods: GWASs, replication and meta-analysis | PLINK2 logistic regression; BCFtools/metal fixed effects; METASOFT RE2 secondary model |
| cojo | yes | Results cross-ancestry GWAS; Methods conditional analysis | GCTA COJO default parameters; ancestry-specific reference genotyping data |
| ld-clumping | yes | Results cross-ancestry GWAS | Used LD-clumped intervals and 250 kb ligation to compare with PGC loci |
| susie | yes | Results fine-mapping; Methods fine-mapping and credible sets | SuSiE-R, MESuSiE, SuSiEx; 95% credible sets; PIP > 0.5 tentative causal SNPs |
| twas | yes | Results EUR-AFR transcriptomic convergence; Methods TWAS concordance | PsychAD brain snRNA imputation models; S-PrediXcan; ancestry-matched TWAS |
| enhancer-gene-links | yes | Results causal genes; Methods prediction of enhancer-gene interactions | ABC-MAX with E-P maps |
| prs-phewas | yes | Methods PRS profiling and PheWASs | PRS-CSx, HapMap3 SNPs, 1000 Genomes LD, logistic regression |
| eqtl | no direct module | Results causal genes background | Mentioned as common causal gene nomination method but not recorded as performed here |
| colocalization | no direct module | Results causal genes background | Mentioned with eQTL mapping as common method, not a main executed analysis in extracted text |

## Paper-Level Workflow

1. Perform primary schizophrenia GWASs using imputed dosages and PLINK2 logistic regression.
2. Meta-analyze cohort and ancestry results using fixed-effects inverse variance weighting, with RE2 heterogeneity model as secondary analysis.
3. Apply GCTA COJO to identify conditionally independent autosomal SNPs.
4. Compare loci with previous PGC loci using LD-clumped intervals ligated within 250 kb.
5. Define fine-mapping intervals around COJO SNPs and estimate 95% credible sets with SuSiE-R, MESuSiE and SuSiEx.
6. Integrate fine-mapped variants with single-cell functional genomics through TWAS, scDRS and ABC-MAX enhancer-gene links.
7. Build PRSs with PRS-CSx and test schizophrenia/pleiotropic associations by PheWAS/LabWAS.

## Open Extraction Questions

- Supplementary notes and tables may contain exact command lines or additional thresholds not visible in the main extracted text.
- The extracted PDF text contains encoding artifacts around special characters; verify exact mathematical symbols against the PDF when publishing final notes.

