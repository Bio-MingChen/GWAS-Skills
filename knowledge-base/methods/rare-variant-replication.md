# Rare Variant Replication

## Module Summary

- Purpose: test whether rare variant gene-level discoveries replicate in an independent cohort.
- Typical upstream step: discovery gene-based burden tests and independent cohort WGS/WES annotation.
- Typical input: selected genes/masks, independent cohort genotypes, phenotypes and covariates.
- Typical software: STAARpipeline for AoU replication in this knowledge base.
- Typical output: replication effect estimates, P values and replicated/nonreplicated gene-mask associations.
- Typical downstream use: prioritize robust genes and assess power or population-composition limitations.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health | Replicate UKBB WGS BMI/T2D gene-burden discoveries in AoU WGS | AoU WGS v7.1 protein-coding exome subset; selected UKBB genes and masks | STAARpipeline v0.9.7; STAAR | MAF <0.001 variants; age, age2, sex, age x sex, first 16 PCs; P <0.05 replication evidence | RIF1/UBR3 BMI replication; IRS2/UBR3/HNF4A T2D replication | First record |

## Paper Records

### Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health

- Citation key: zhao-2025-wgs-metabolic-health
- Evidence location: Results, "Replication in AoU of five new genes associated with BMI and/or T2D"; Methods, "Replication in AoU study"; Reporting Summary.
- Analysis purpose: independently test UKBB rare variant gene-mask discoveries in a demographically different WGS cohort.
- Upstream step: UKBB WGS discovery and AoU WGS variant annotation.
- Input: AoU WGS v7.1 short-read data subsetted to protein-coding exome; BMI and T2D phenotypes; UKBB significant genes/masks.
- Software: STAARpipeline v0.9.7, STAAR.
- Parameters: 219,015 unrelated AoU participants; variants with MAF <0.001; covariates age, age2, sex, age x sex and first 16 PCs; replication evidence P <0.05 in results.
- Output: replicated and nonreplicated UKBB gene-mask findings.
- Downstream use: confirm robustness of rare variant discoveries and assess winner's curse/power for nonreplication.
- Comparison to existing records: First rare variant replication module.
- Confidence: high.

#### English Evidence

> To replicate our findings in UKBB WGS data, we implemented an identical variants annotation workflow for genes identified from UKBB and ran gene-burden testing using WGS data derived from 219,015 participants in the AoU studies. Two of the three new gene associations with BMI (RIF1 and UBR3) were replicated in AoU (at P < 0.05), whereas three of the seven gene associations with T2D (IRS2, UBR3 and HNF4A) were replicated in AoUs. All of these associations remained significant (P < 0.05) after adjustment for BMI.

> We conducted our analysis on short-read WGS data (v.7.1) subsetted to the protein-coding exome, focusing on two phenotypes: BMI and T2D. The analysis encompassed 219,015 unrelated people, including 112,526 of European ancestry, 46,414 of African/African American ancestry, 34,865 of American Admixed/Latino and 25,210 various other ancestries.

> Gene-based burden tests were applied to variants with MAF <0.001 that met prespecified bioinformatic criteria and were in selected genes (for example, those significant in UKBB discovery). Burden tests were conducted using STAAR (variant-set test for association using annotation information) implemented in STAARpipeline (R package v.0.9.7), with covariates adjustments for age, age2, sex, age x sex, and the first 16 principal components.

#### Chinese Interpretation

作者用 AoU WGS 作为独立 replication cohort，只对 UKBB discovery 中识别出的 genes/masks 做 burden tests。AoU 分析使用 WGS v7.1 的 protein-coding exome subset，样本为 219,015 unrelated participants，软件为 STAARpipeline。和 UKBB discovery 相比，AoU replication 的 covariates 使用前 16 个 PCs，variant MAF 阈值为 MAF <0.001。结果层面，BMI 的 RIF1 和 UBR3、T2D 的 IRS2、UBR3 和 HNF4A 在 AoU 达到 P <0.05 replication evidence。

#### Parameter Notes

- Reported: AoU WGS v7.1; N=219,015; STAARpipeline v0.9.7; MAF <0.001; age, age2, sex, age x sex, 16 PCs; P <0.05 replication.
- Not reported: full STAARpipeline command line.
