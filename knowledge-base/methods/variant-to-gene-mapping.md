# Variant-to-Gene Mapping

## Module Summary

- Purpose: connect GWAS association signals to likely causal or functionally supported genes.
- Typical upstream step: single-variant GWAS lookup or GWAS/meta-analysis signal selection.
- Typical input: GWAS summary statistics, lead/proximal signals, gene coordinates and functional support datasets.
- Typical software: GWAS to Genes pipeline when named; underlying functional datasets can include eQTL colocalization.
- Typical output: prioritized GWAS genes and supporting evidence such as eQTL colocalization or other functional annotations.
- Typical downstream use: compare rare coding gene-burden findings with common-variant GWAS support and interpret gene mechanisms.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software / pipeline | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health | Query whether identified rare-variant BMI/T2D genes also have proximal common-variant GWAS support | Largest published BMI and T2D GWAS meta-analysis data; identified burden-test genes | GWAS to Genes pipeline | GIANT BMI GWAS up to 806,834 individuals; DIAGRAM T2D GWAS up to 428,452 cases and 2,107,149 controls; annotate genes whose start or end sites are within 500 kb of GWAS signals; overlay supporting functional datasets | GWAS support for genes such as TNK2; eQTL colocalization evidence for TNK2 directionally concordant with rare PTV effects | Auxiliary interpretation/lookup step, not the main rare-variant discovery method |

## Paper Records

### Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health

- Citation key: zhao-2025-wgs-metabolic-health
- Evidence location: Results, "Identification of new genetic risk factors for BMI"; Methods, "BMI and T2D GWAS lookup".
- Analysis purpose: evaluate whether rare coding burden-test genes have independent support from common-variant BMI/T2D GWAS and functional datasets.
- Upstream step: UKBB WGS gene-based burden testing and identification of significant BMI/T2D genes.
- Input: identified genes; BMI GWAS from GIANT; T2D GWAS from DIAGRAM; RefSeq GRCh37 gene map; supporting functional datasets used by the GWAS to Genes pipeline.
- Software / pipeline: GWAS to Genes pipeline, described in ref. 18 of the paper.
- Parameters: proximal annotation if gene start or end site was within 500 kb up- or downstream of GWAS signals; BMI GWAS up to 806,834 individuals; T2D GWAS up to 428,452 cases and 2,107,149 controls.
- Output: common-variant GWAS support and functional support for burden-test genes; TNK2 eQTL colocalization noted as an example.
- Downstream use: biological interpretation of new BMI/T2D genes and comparison between rare coding variant effects and common-variant regulatory evidence.
- Comparison to existing records: This differs from colocalization as a standalone method. The paper does not describe running a full eQTL mapping or large-scale colocalization analysis; it uses a variant-to-gene mapping pipeline and reports eQTL colocalization as supporting evidence.
- Confidence: high for method presence; medium for detailed eQTL parameters because they are delegated to ref. 18 and Supplementary Table 2 rather than fully described in extracted text.

#### English Evidence

> Previous GWAS also identified loci associated with BMI within 500 kb of TNK2 (BMI: rs34801745:C, beta = 0.013, s.e. = 0.002, P = 7 x 10-11) (Supplementary Table 2). Using a variant to gene mapping method (Methods), GWAS signals at both the TNK2 loci could be confidently linked to the function of this gene; for example, we observed colocalization between expression quantitative trait loci for TNK2, with decreased expression corresponding to increased BMI, directionally concordant with their rare PTV effects (Supplementary Table 2).

> Identified genes were queried for proximal BMI and T2D GWAS signals, using data from the largest published GWAS meta-analyses. For BMI, we used data from the GIANT consortium, which includes data on up to 806,834 individuals. For T2D, we used data from the DIAGRAM consortium, which included up to 428,452 T2D cases and 2,107,149 controls.

> For each of these GWAS, we performed signal selection and prioritized causal GWAS genes using the 'GWAS to Genes' pipeline as described elsewhere. The genes identified previously were annotated if their start or end sites were within 500 kb up- or downstream of GWAS signals in the two meta-analyses, using the National Center for Biotechnology Information RefSeq gene map for GRCh37, and overlayed with further supporting functional dataset information.

#### Chinese Interpretation

这篇文献确实提到了 eQTL，但不是把 eQTL mapping 或大规模 eQTL colocalization 作为主分析模块来做。作者在 `BMI and T2D GWAS lookup` 中使用 `GWAS to Genes` pipeline，把已发现的 rare-variant burden genes 与既有 BMI/T2D common-variant GWAS signals 做连接。TNK2 是明确例子：BMI GWAS locus 位于 TNK2 附近，variant-to-gene mapping 支持该 GWAS signal 指向 TNK2，并报告 TNK2 eQTL colocalization，方向上是 TNK2 expression 降低对应 BMI 增加，与 rare PTV effects 一致。

因此，本记录应归入 `variant-to-gene mapping`，并在说明中标注包含 eQTL colocalization supporting evidence；不应新增为本文的独立 `eQTL mapping` 主模块。

#### Parameter Notes

- BMI GWAS lookup: GIANT consortium, up to 806,834 individuals.
- T2D GWAS lookup: DIAGRAM consortium, up to 428,452 T2D cases and 2,107,149 controls.
- Gene proximity rule: gene start or end site within 500 kb up- or downstream of GWAS signals.
- Gene map: NCBI RefSeq gene map for GRCh37.
- Functional support: supporting functional datasets overlaid by GWAS to Genes pipeline; eQTL colocalization for TNK2 is explicitly mentioned.
- Not reported in extracted text: exact eQTL dataset, colocalization software, posterior probability threshold or full GWAS to Genes command line.
