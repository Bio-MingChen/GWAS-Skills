# UTR Collapsing Analysis

## Module Summary

- Purpose: aggregate rare UTR/non-coding variants by gene/region to test their contribution to phenotypes.
- Typical upstream step: WGS variant calling, UTR annotation and rare variant filtering.
- Typical input: rare 5'UTR/3'UTR variants, CADD or other deleteriousness scores, phenotypes and ancestry-specific carrier sets.
- Typical software: same region-based collapsing framework as gene-level PheWAS; Fisher exact, linear regression, CMH and IVW meta-analysis.
- Typical output: UTR-only and CDS+UTR rare-variant associations.
- Typical downstream use: identify non-coding rare variant contributions and compare with protein-coding-only collapsing results.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Whole-genome sequencing of 490,640 UK Biobank participants | Test rare UTR variants and combined CDS+UTR variants in region-based PheWAS | 5'UTR, 3'UTR and combined UTR variants from CCDS/ENSEMBL/MANE annotations | Region-based collapsing framework | Exclude UTR variants overlapping CDS; CADD >5 deleterious; six UTR-only models plus two CDS+UTR models; P <=1e-8 supported by n-of-1 permutation FDR | UTR-only and CDS+UTR PheWAS associations | First record |

## Paper Records

### Whole-genome sequencing of 490,640 UK Biobank participants

- Citation key: ukbb-wgs-490640
- Evidence location: main PDF "Rare-variant PheWAS of UTRs"; Supplementary Word Methods "Models" and "Defining an appropriate significance threshold for UTR region based PheWAS".
- Analysis purpose: evaluate whether rare UTR/non-coding variants contribute phenotype associations beyond protein-coding collapsing models.
- Upstream step: WGS variant annotation and region-based collapsing PheWAS framework.
- Input: UTRs of CCDS r22 transcript isoforms from ENSEMBL v92; CDS regions from CCDS r22, ENSEMBL v104 and MANE 1.0; rare UTR variants with CADD scores.
- Software: region-based collapsing framework; Fisher exact/linear regression with ancestry meta-analysis as in gene-level collapsing.
- Parameters: 5'UTR, 3'UTR and UTR combined categories; exclude UTR variants overlapping CDS; deleterious UTR variants defined by CADD >5; six UTR-only collapsing models plus two CDS+UTR models; p-value <=1e-8 selected using n-of-1 permutation and FDR estimates.
- Output: UTR-alone and CDS+UTR rare-variant PheWAS associations.
- Downstream use: identify rare non-coding associations and assess whether UTR variants augment protein-coding signals.
- Comparison to existing records: First UTR collapsing module.
- Confidence: high.

#### English Evidence

> To understand the contributions of rare UTR variants to phenotypes, we analysed 13.4 million rare (MAF < 0.1%) variants from both 5' and 3' UTRs of protein-coding genes across the 5 defined ancestries.

> For the UTR analysis, we used UTRs of all CCDS r22 transcript isoforms from ENSEMBL v92 annotation (gtf) and analysed 3 UTR categories - 5'UTR, 3'UTR and UTR combined. We excluded UTR variants that overlapped with any other CDS regions. The CDS regions are a combination of CCDS r22, ENSEMBL v104 and MANE 1.0. We defined UTR QVs according to their MAF and their predicted deleteriousness. Specifically, variants with a CADD score greater than 5 were classified as deleterious. We analysed the UTR QVs using six distinct UTR-only collapsing models, plus two additional models that combine CDS and UTR QVs.

> For the UTR region based PheWAS we performed an n-of-1 permutation approach previously described and used this data to calculate FDR at a significance threshold of p-value <= 1x10-8. For the UTR combined PheWAS, across all ancestries, the FDR is 0.001 for binary traits and 0.004 for quantitative traits. For the CDS + UTR PheWAS across all ancestries, the FDR is 0 for binary traits and 0 for quantitative traits. This supports our selection of p-value <= 1x10-8 as an appropriate significance threshold for the UTR PheWAS.

#### Chinese Interpretation

UTR collapsing 是本文相对前几篇文献的新模块。作者把 rare UTR variants 按 5'UTR、3'UTR 和 combined UTR 分类，排除与 CDS 重叠的 UTR variants，并用 CADD >5 定义 deleterious UTR QVs。随后使用与 region-based collapsing PheWAS 类似的框架分析六种 UTR-only models 和两种 CDS+UTR combined models。显著性阈值 P <=1e-8 由 n-of-1 permutation 的 FDR 结果支持。

#### UTR and CDS+UTR Model Notes From Table S13

| Model | gnomAD MAF | UKB MAF | UKB cohort no-call/QC fail | Variant type | CADD cut-off |
|---|---|---|---|---|---|
| UR, ultra-rare | 0% | <=0.002% | <=0.001% | UTR non-coding | none |
| Urcadd5, ultra-rare with CADD | 0% | <=0.002% | <=0.001% | UTR non-coding | CADD >5 |
| Flex, flexible | <=0.1% and <=0.1% popmax | <=0.1% | <=0.01% | UTR non-coding | none |
| flexcadd5, flexible with CADD | <=0.1% and <=0.1% popmax | <=0.1% | <=0.01% | UTR non-coding | CADD >5 |
| Flexindel, flexible indels | <=0.1% and <=0.1% popmax | <=0.1% | <=0.01% | UTR non-coding | none |
| rarecadd5, rare with CADD | <=0.01% | <=0.025% | <=0.005% | UTR non-coding | CADD >5 |
| PTVCDS + URUTR | PTV <=0.1% popmax and UR UTR = 0% | <=0.1% PTV; <=0.002% UTR | PTV <=0.01% and UR UTR <=0.001% | PTV + UTR | none |
| PTVCDS + FlexUTR | PTV <=0.1% popmax and Flex UTR <=0.1% and <=0.1% popmax | <=0.1% PTV; <=0.1% UTR | PTV <=0.01% and Flex UTR <=0.01% | PTV + UTR | none |

#### Parameter Notes

- Reported: MAF <0.1%; CADD >5; CCDS r22; ENSEMBL v92/v104; MANE 1.0; six UTR-only models; two CDS+UTR models; P <=1e-8.
- Reported in Table S13: model-specific gnomAD/UKB/no-call thresholds and CADD filters listed above.
