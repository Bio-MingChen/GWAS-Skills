# Genetic analysis of circulating metabolic traits in 619,372 individuals

## Metadata

- Citation key: tambets-2026-metabolic-traits
- Journal/year: Nature, 2026
- DOI: https://doi.org/10.1038/s41586-026-10532-5
- Study type: GWAS meta-analysis of circulating NMR metabolic traits, statistical fine-mapping, phenome-wide colocalization, Mendelian randomization
- Phenotype: 249 circulating metabolic traits measured by NMR spectroscopy
- Ancestry/population: Estonian Biobank and UK Biobank; EstBB plus six UKBB genetic ancestry groups (EUR, AFR, AMR, CSA, EAS, MID)
- Sample size: up to 619,372 individuals; EstBB n = 85,352 and UKBB_EUR n = 413,897 are clearly reported in extracted text; meta_ALL includes all seven ancestry groups from UKBB and EstBB
- Source files:
  - `C:\Users\86460\Downloads\Documents\s41586-026-10532-5.pdf`
  - `D:\PhDResearch\LiuLab\Projects\GWAS-KG-skills\knowledge-base\sources\s41586-026-10532-5.md`
- Extraction date: 2026-05-26

## Main Idea

- Evidence location: main text, abstract and introduction, page 1 in extracted PDF text.

### English Evidence

> Although genome-wide association studies (GWAS) for complex diseases routinely profile over one million individuals, studies of molecular traits have lagged behind. Here we performed a GWAS meta-analysis for 249 circulating metabolic traits in the Estonian Biobank and the UK Biobank in up to 619,372 individuals. We identified 88,127 common and low-frequency locus-trait associations from 8,398 loci that converged on shared genes and pathways. Using statistical fine mapping, systematic phenome-wide colocalization and cis-Mendelian randomization, we explored putative causal links between metabolic traits and disease outcomes.

> Recent large-scale GWAS of metabolic traits have continued to uncover novel associations and biological insights. However, for more than half of the metabolic traits that are captured by nuclear magnetic resonance (NMR) spectroscopy, the proportion of heritability explained by genome-wide significant variants remains below 50%, indicating that much larger sample sizes are needed to identify the remaining genetic effects. Furthermore, most existing association studies using the Nightingale Health NMR platform have been limited to common variants and exome sequencing, leaving the full genome-wide spectrum of low-frequency genetic variation unexplored.

### Chinese Interpretation

本文的核心问题是：复杂疾病 GWAS 样本量已经很大，但分子性状，尤其 NMR 代谢性状的 GWAS 仍然样本不足，并且对 low-frequency variants 的覆盖不够。作者整合 EstBB 和 UKBB 的 NMR 代谢组数据，对 249 个 circulating metabolic traits 做大规模 GWAS/meta-analysis，然后用 SuSiE fine-mapping、gpu-coloc phenome-wide colocalization 和 genome-wide/cis Mendelian randomization 解释代谢性状、分子 QTL 和疾病之间的潜在因果关系。

### Main Contribution

- 将 NMR metabolic trait GWAS 扩展到 up to 619,372 individuals，识别 88,127 common/low-frequency locus-trait associations 和 8,398 loci。
- 使用 UKBB_EUR in-sample LD 对 meta_EUR signals 做 SuSiE fine-mapping，强调 low-frequency variants 在可信 fine-mapped variants 中的贡献。
- 构建大规模 phenome-wide colocalization 图谱，将 metabolic traits 与 disease GWAS、eQTL/sQTL、pQTL 等资源连接。
- 用 genome-wide MR 和 cis-MR 对 metabolic traits 与 CAD/T2D 等疾病的因果解释做进一步筛选。

## Method Modules Identified

| Module | Present | Evidence location | Notes |
|---|---:|---|---|
| gwas-meta-analysis | yes | Methods: Association testing and meta-analysis | regenie v3.1.1; fixed-effect inverse-variance meta_EUR and meta_ALL |
| genetic-correlation | yes | Methods: Genetic correlations | LDSC with 1000 Genomes EUR LD scores |
| lead-variant-locus-definition | yes | Methods: Lead variant and locus definition | P thresholds, 2 Mb loci, LD merging and PLINK clustering |
| susie | yes | Methods: Statistical fine mapping | SuSiE v0.14.2; susie_rss; in-sample UKBB_EUR LD |
| colocalization | yes | Results and Methods: Colocalization | gpu-coloc; PP.H4 > 0.9 for broad scan; CLPP for credible-set colocalization |
| mendelian-randomization | yes | Methods: Genome-wide and cis-Mendelian randomization | IVW-MR, MRLocus, MR-Egger, MR-link-2, MR-PCA |
| eqtl | input resource only | Colocalization methods | eQTL/sQTL LBFs are inputs to colocalization, not standalone eQTL mapping by this paper |

## Paper-Level Workflow

1. QC and normalize NMR metabolic traits, including inverse normal transformation.
2. Run ancestry-specific GWAS for 249 traits using regenie with sex, age, age squared and genotype PCs.
3. Perform fixed-effect inverse-variance meta-analyses: meta_EUR and meta_ALL.
4. Define lead variants and loci using genome-wide significance thresholds, 2 Mb windows and LD clustering.
5. Estimate pairwise genetic correlations among metabolic traits and between biobanks using LDSC.
6. Fine-map meta_EUR lead variant regions with SuSiE using UKBB_EUR in-sample LD.
7. Run large-scale colocalization with disease GWAS and molecular QTL resources using gpu-coloc, and credible-set colocalization with Open Targets using CLPP.
8. Evaluate metabolic trait-disease causality with genome-wide MR and cis-MR.

## Open Extraction Questions

- Some mathematical symbols and a few sample-size digits in extracted text are garbled; exact thresholds and meta_EUR n should be checked against the PDF/tables if used in a manuscript.
- Supplementary notes may contain additional phenotype QC and imputation details not fully captured here.
