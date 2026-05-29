# Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health

## Metadata

- Citation key: zhao-2025-wgs-metabolic-health
- Journal/year: Nature Genetics, 2025
- DOI: https://doi.org/10.1038/s41588-025-02364-2
- Study type: population-scale WGS rare coding variant gene-based burden/collapsing analysis, replication, PheWAS, sensitivity analysis
- Phenotype: type 2 diabetes (T2D), body mass index (BMI), downstream metabolic/renal phenotypes including CKD and eGFR
- Ancestry/population: UK Biobank WGS discovery across all available ancestries; All of Us WGS replication; ALSPAC IRS2 lookup
- Sample size: UKBB WGS discovery N = 490,640; BMI analysis N = 481,137; T2D analysis N = 489,941; AoU replication N = 219,015; combined UKBB + AoU WGS N = 708,956
- Source files:
  - `C:\Users\86460\Desktop\Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health.pdf`
  - `C:\Users\86460\Downloads\Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health.pdf`
  - `D:\PhDResearch\LiuLab\Projects\GWAS-KG-skills\knowledge-base\sources\zhao-2025-wgs-metabolic-health.md`
- Extraction date: 2026-05-26

## Main Idea

- Evidence location: main text, abstract and introduction, page 1 in extracted PDF text.

### English Evidence

> In addition to its coverage of the noncoding genome, whole-genome sequencing (WGS) may better capture the coding genome than exome sequencing. Here we sought to exploit this and identify new rare, protein-coding variants associated with metabolic health in WGS data (n = 708,956) from the UK Biobank and All of Us studies. Identified genes highlight new biological mechanisms, including protein-truncating variants (PTVs) in the DNA double-strand break repair gene RIF1 that have a substantial effect on body mass index. UBR3 is an intriguing example where PTVs independently increase body mass index and type 2 diabetes risk. Furthermore, PTVs in IRS2 have a substantial effect on type 2 diabetes and were also associated with chronic kidney disease independent of diabetes status, suggesting an important role for IRS2 in maintaining renal health.

> Genome-wide, hypothesis-free interrogation of the association between genomic variants and human traits and diseases in large populations has resulted in many key insights into the pathogenesis of common cardiometabolic disorders. The power of this approach has increased with the availability of population-scale whole-exome sequencing (WES) data. In contrast to earlier common-variant genome-wide association studies (GWAS), where most associated variants are noncoding and the causal gene is often unclear, studies leveraging rare protein-coding variation in gene-based collapsing tests more confidently identify causal genes and directions of effect relative to gene function.

> Here we sought to leverage the increased sample size and purported enhanced capture of rare coding variation from UK Biobank (UKBB) WGS data to provide new insight into the genetic basis of two cardiometabolic traits of principal significance to population health: type 2 diabetes (T2D) and body mass index (BMI).

### Chinese Interpretation

本文的核心问题是：WGS 不仅覆盖 noncoding genome，也可能比 WES 更完整地捕获 coding variation。作者利用 UKBB 和 AoU 的 population-scale WGS 数据，对 BMI 和 T2D 做 rare protein-coding variant 的 gene-based collapsing/burden test，以更直接地定位 causal genes 和与 gene function 对应的 effect direction。主要生物学发现包括 RIF1 PTVs 对 BMI 的影响、UBR3 PTVs 同时增加 BMI 和 T2D 风险，以及 IRS2 PTVs 对 T2D 和 CKD/renal health 的影响。

### Main Contribution

- 使用 UKBB WGS all-ancestry discovery 和 AoU WGS replication，扩展 rare coding variant burden test 的样本量和 carrier discovery。
- 建立 WGS gene-mask burden test 工作流，使用 LOFTEE high-confidence PTV、REVEL missense thresholds 等 masks。
- 通过 replication、leave-one-out、PRS/common-variant adjustment 和 regional common variant adjustment 验证 rare variant burden signals 的稳健性。
- 用 gene-mask PheWAS 发现 IRS2 PTVs 与 CKD/eGFR 的独立关联，提供 metabolic health 的机制线索。

## Method Modules Identified

| Module | Present | Evidence location | Notes |
|---|---:|---|---|
| variant-annotation | yes | Methods: UKBB WGS data processing | Graphtyper, Hail, VEP v108.2, LOFTEE, CADD v1.7, REVEL |
| gene-based-burden-test | yes | Methods: Genome-wide gene-burden testing in the UKBB | BOLT-LMM v2.4.1 with dummy gene-mask genotypes |
| rare-variant-replication | yes | Methods: Replication in AoU study | STAARpipeline v0.9.7 on AoU WGS v7.1 protein-coding exome subset |
| gene-mask-phewas | yes | Results and Methods: PheWAS of identified genes | UKBB gene carrier phenotype association scan; AoU All by All lookup for IRS2 |
| rare-variant-sensitivity-analysis | yes | Results sensitivity analyses; Methods common-variant independence checks | PRS covariate, regional common variant adjustment, leave-one-out |
| cojo | auxiliary | Methods sensitivity analysis | GCTA-COJO selected independent GWAS variants for PRS covariate |
| ld-clumping | auxiliary | Methods sensitivity analysis | Regional common variants clumped at r2 < 0.001 within +/-500 kb |
| variant-to-gene-mapping | auxiliary | Results: TNK2; Methods: BMI and T2D GWAS lookup | GWAS to Genes pipeline; proximal BMI/T2D GWAS lookup; includes TNK2 eQTL colocalization as supporting evidence |
| sequencing-platform-comparison | auxiliary | Results: Increased power using an all-ancestry WGS approach; Methods: UKBB WES processing | WGS vs WES coding variant carrier and burden-test power comparison |

## Paper-Level Workflow

1. Process UKBB WGS variants, split/normalize multi-allelic sites, filter low-quality variants, and annotate coding consequences.
2. Define rare coding gene masks: high-confidence PTVs, missense REVEL > 0.5 and missense REVEL > 0.7.
3. Encode each gene-mask combination as a dummy genotype and run BOLT-LMM burden tests for BMI and T2D across all available ancestries.
4. Validate discovered associations through leave-one-out tests and common-variant independence sensitivity analyses.
5. Replicate selected UKBB discoveries in AoU WGS using STAARpipeline.
6. Run gene-mask PheWAS in UKBB and use AoU All by All lookup to support IRS2 renal/CKD associations.
7. Compare WGS with WES carrier discovery and association strength to quantify WGS power gain.
8. Query BMI/T2D common-variant GWAS signals with the GWAS to Genes pipeline to assess whether rare-variant genes have common-variant/functional support, including TNK2 eQTL colocalization evidence.

## Open Extraction Questions

- Supplementary tables contain the full gene-mask result lists, replication details and phenotype definitions; only main PDF evidence was entered here.
- Exact BOLT-LMM/STAAR command lines are not reported in extracted text.
- The paper mentions eQTL colocalization for TNK2, but the extracted text does not report a full eQTL mapping/colocalization workflow or thresholds; this is recorded as supporting evidence inside `variant-to-gene-mapping`, not as a standalone eQTL module.
