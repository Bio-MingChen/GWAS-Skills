# Sequencing Platform Comparison

## Module Summary

- Purpose: compare WGS against WES or array-imputed genotypes for variant discovery, top-hit discovery and association signal resolution.
- Typical upstream step: matched WGS/WES/array variant calling, phenotype harmonization and association testing.
- Typical input: WGS association results, imputed-array association results, WES/WGS variant annotations, shared sample sets and coverage metrics.
- Typical software: association software from upstream modules plus platform comparison rules; no single dedicated package named in this paper.
- Typical output: WGS-only hits, new WGS lead variants, WGS/WES association concordance, coverage differences and platform-specific discoveries.
- Typical downstream use: evaluate WGS added value, interpret rare/non-coding discoveries and prioritize follow-up signals.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Whole-genome sequencing of 490,640 UK Biobank participants | Estimate discovery gain from WGS over imputed array and WES | WGS GWAS, imputed-array GWAS subset, WGS/WES protein-coding and UTR annotations, matched WES/WGS collapsing results | Upstream REGENIE/collapsing framework; comparison rules not named as software | Imputed array subset INFO >0.3; WGS top-hit novelty by no overlap within at least +/-500 kb; WES/WGS same 460,552 samples for collapsing; coverage >=10X gene informativeness | 3,991 WGS-novel GWAS associations; 2,984 new WGS lead variants; WGS/WES collapsing concordance and WGS/WES-unique genes | First record; method is comparative evaluation rather than a standalone association test |

## Paper Records

### Whole-genome sequencing of 490,640 UK Biobank participants

- Citation key: ukbb-wgs-490640
- Evidence location: main PDF "Genome-wide association analysis", "Loss-of-function variants in WGS", "Rare-coding-variant association studies with WES and WGS"; Supplementary Methods "Association analysis" and Table S12.
- Analysis purpose: quantify what WGS adds beyond imputed array GWAS and WES-based rare-variant analyses.
- Upstream step: single-variant WGS GWAS, imputed-array GWAS, WES/WGS variant annotation and rare-variant collapsing PheWAS.
- Input: WGS top hits; subset of WGS variants that were genotyped and well-imputed in UKB V3 array data; WES/WGS variant counts and matched rare-variant collapsing results.
- Software: not a dedicated package; uses outputs from REGENIE, WES/WGS annotation and collapsing frameworks.
- Parameters: array-imputed subset INFO >0.3; WGS top hit considered novel if no array-imputed top hit overlaps within at least +/-500 kb or wider merged region; WES/WGS rare-variant collapsing on identical 460,552 individuals; gene informativeness by percent of protein-coding sites with >=10X coverage.
- Output: WGS-novel top hits, new WGS lead variants, WGS/WES gene-phenotype concordance, WGS/WES-unique significant genes and coverage-based interpretation.
- Downstream use: assess WGS discovery gain and explain signals missed by WES/array.
- Comparison to existing records: This paper uses platform comparison as a central analysis; it should not be treated as only variant annotation.
- Confidence: high.

#### English Evidence

> For the NFE cohort, we estimated the gain in discovery and improvement of fine mapping in association signals observed with the WGS call set versus variants observed in the imputed array genetic dataset using equivalent analysis results with the same cohort and phenotyping strategy.

> To estimate the gain in the number of top hits in the WGS GWAS compared to imputed array GWAS, we calculate the number of top hits for each phenotype using 1) all variants from the WGS GWAS and 2) the subset of variants in the WGS GWAS that were previously genotyped and well-imputed (INFO > 0.3) from the V3 imputed array data.

> A top hit is considered novel in WGS if it is found in 1) and does not overlap with any top hit in 2). Here, an overlap is defined as the WGS GWAS top hit being within at least a +/-500KB window (or wider if multiple significant variants were merged during the distance-based top hit procedure) of the imputed array GWAS top hit.

> We performed two collapsing analysis-based phenome-wide association studies (PheWAS) on an identical sample of 460,552 individuals using both WES- and WGS-based protein-coding regions.

#### Chinese Interpretation

本文把 WGS 的增益作为一个独立分析问题来处理。单变异 GWAS 中，作者用同一 NFE cohort 和同一 phenotype strategy 比较 WGS call set 与 array-imputed variants；array 对照只保留 V3 imputed array 中已 genotyped 且 INFO >0.3 的 WGS subset。rare coding collapsing 中，作者在同一批 460,552 个 WES+WGS participants 上分别运行 WES 和 WGS protein-coding PheWAS，比较显著 gene-phenotype associations 和覆盖度差异。

#### Parameter Notes

- Array comparison: INFO >0.3 for V3 imputed array subset.
- Novel WGS top hit: WGS top hit does not overlap imputed-array top hit within at least +/-500 kb, or wider if the distance-based top-hit procedure merged multiple significant variants.
- Reported outputs: 3,991 WGS-novel associations; 2,984 associations with a different more significant WGS lead variant; Table S12 reports total and novel top hits by phenotype group.
- WES/WGS collapsing comparison: identical 460,552 individuals; WES and WGS DRAGEN datasets; protein-coding regions.
- Coverage interpretation: gene informativeness based on protein-coding sites with >=10X coverage across 460,552 UKB European participants.
