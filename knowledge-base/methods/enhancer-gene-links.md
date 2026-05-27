# Enhancer-Gene Links

## Module Summary

- Purpose: connect credible GWAS variants to putative target genes through cell-type-specific enhancer-promoter maps.
- Typical upstream step: fine-mapping and conditionally independent SNP definition.
- Typical input: credible variants, E-P maps, snATAC-seq/snRNA-seq/Hi-C-derived regulatory maps.
- Typical software: ABC-MAX / ABC-Max pipeline.
- Typical output: enhancer-promoter links and prioritized genes.
- Typical downstream use: causal gene prioritization and comparison with TWAS.
- Notes on overlap with other modules: This is a functional regulatory linking module. It should not be recorded as eQTL colocalization unless the paper actually performs eQTL colocalization.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Biological insights into schizophrenia from ancestrally diverse populations | Prioritize causal genes from fine-mapped schizophrenia variants using brain cell-type regulatory maps | E-P maps from developing brain multiomics; credible variants from ancestry-specific or cross-ancestry fine-mapping | ABC-MAX / ABC-Max v0.2 | Filter ABC score > 0.015; remove ubiquitously expressed genes, Y chromosome genes, genes not expressed in major brain cell types; retain links overlapping credible variants; one E-P per conditionally independent SNP | 34,232 E-P links before ABC-MAX; 1,511 E-P links after ABC-MAX; 771 unique genes | First record |

## Paper Records

### Biological insights into schizophrenia from ancestrally diverse populations

- Citation key: biological-insights-schizophrenia-diverse-populations
- Evidence location: Results, "Identification of putative causal genes"; Methods, "Prediction of enhancer-gene interactions"; reporting summary.
- Analysis purpose: overcome limitations of eQTL-only causal gene nomination by using long-range enhancer-promoter regulatory maps.
- Upstream step: credible variant identification from fine-mapping; conditionally independent SNP definition.
- Input: cell-type-specific E-P maps from joint snATAC-seq, snRNA-seq and FANS Hi-C developing brain data; credible variants from fine-mapping.
- Software: ABC-MAX / ABC-Max pipeline v0.2.
- Parameters: ABC score > 0.015; remove ubiquitously expressed genes, Y chromosome genes, and genes not expressed in major brain cell types; retain links overlapping credible variants; allow only one E-P per conditionally independent SNP.
- Output: E-P links and putative causal genes.
- Confidence: high.

#### English Evidence

> Expression quantitative trait loci (eQTL) mapping and colocalization with GWAS variants is a common method for nominating credible causal genes; however, eQTLs explain only a small fraction of GWAS signals owing to their clustering near transcription start sites and association with genes that have simpler regulatory landscapes. To address this limitation, cell-specific enhancer-promoter (E-P) models were trained using single-nucleus multiomics data (single-nucleus assay for transposase accessible chromatin with sequencing (snATAC-seq), single-nucleus RNA sequencing (snRNA-seq) and fluorescence-activated nuclear sorting (FANS) Hi-C data) from human brains encompassing the early postnatal period to late adulthood.

> To study E-P interactions affected by schizophrenia GWAS variants, we used cell-type-specific E-P maps from a multiomics dataset (joint snATAC-seq and snRNA-seq and cell-specific Hi-C) of developing brains using an activity-by-contact (ABC) model. In line with the authors' instructions, we filtered out E-P interactions that (i) had an ABC score < 0.015; (ii) involved ubiquitously expressed genes or genes on the Y chromosome; and (iii) included genes not expressed in major brain cell types. To further refine our focus on schizophrenia GWASs, we decided to retain only E-P links that overlapped with credible variants identified in any ancestry-specific or cross-ancestry GWAS fine-mapping analysis, resulting in 34,232 E-P links. To limit the number of causal genes per conditionally independent SNP, we applied the ABC-MAX approach, allowing only one E-P per conditionally independent SNP, resulting in 1,511 E-P links.

> Enhancer-Gene links: ABC-Max v.0.2 (https://github.com/EngreitzLab/ABC-Max-pipeline)

#### Chinese Interpretation

这篇文章没有把 eQTL colocalization 作为主要执行模块，而是明确指出 eQTL/colocalization 是常见 causal gene nomination 方法但覆盖 GWAS signals 有局限。作者选择用细胞类型特异的 enhancer-promoter maps 和 ABC-MAX，把 fine-mapping credible variants 连接到调控序列和候选基因。关键过滤包括 ABC score 阈值、去除泛表达/Y 染色体/非主要脑细胞表达基因，并限制每个 conditionally independent SNP 只保留一个 E-P link。

#### Parameter Notes

- Reported: ABC score threshold 0.015; one E-P per conditionally independent SNP; overlap with credible variants; ABC-Max v0.2.
- Not reported: full ABC-MAX command line in extracted text.
- Important distinction: record this under enhancer-gene links, not eQTL or colocalization, unless supplement later shows explicit eQTL colocalization analysis.
