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
| Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health | Quantify coding rare-variant carrier and burden-test gain from WGS over WES | UKBB WGS and WES variants for BMI/T2D gene masks; samples with both WGS and WES data | Same BOLT-LMM burden framework; WES annotation pipeline | Similar variant masks; WGS analysis repeated using WES-only identified coding variants; WGS-only additional carriers tested separately; IRS2 WGS identifies 15 more PTVs than WES | WGS improves carrier counts, association strength and discovery power for several gene masks | Focused on rare coding burden-test power rather than broad WGS-vs-array top-hit discovery |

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

### Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health

- Citation key: zhao-2025-wgs-metabolic-health
- Evidence location: Results, "Increased power using an all-ancestry WGS approach"; Methods, "UKBB WES processing".
- Analysis purpose: determine whether WGS provides increased coding rare-variant carrier discovery and stronger gene-burden associations compared with WES.
- Upstream step: UKBB WGS gene-burden discovery and WES variant processing.
- Input: UKBB participants with WGS and WES data; coding variants and gene masks for BMI/T2D burden tests.
- Software: same BOLT-LMM burden framework for WGS/WES comparison; WES variants annotated with the same VEP/LOFTEE/CADD/REVEL pipeline.
- Parameters: compare WGS to 450,000 original quality functional equivalence UKBB WES release; WES variants annotated identically to WGS; WGS-only additional carriers tested separately; gene masks with at least five carriers evaluated for WGS-only/WES-only additional carrier contribution.
- Output: WGS versus WES carrier differences, association strength comparisons and examples such as IRS2 PTV carrier gain.
- Downstream use: support the paper's claim that WGS improves rare coding variant discovery and burden-test power.
- Comparison to existing records: Unlike the UKBB WGS resource paper's broad WGS-vs-array/WES comparison, this comparison is focused on BMI/T2D gene-mask burden tests.
- Confidence: high.

#### English Evidence

> Using the UKBB sample with both WGS and WES data available, WGS provided on average 13 more carriers per 1,000 individuals across PTV masks and included (median = 11.5, quartile 1 to quartile 3: 4.5-16.5) more variants compared to WES.

> Moreover, sensitivity gene-burden tests considering only those additional carriers identified by WGS (that is, not identified by WES data), 16 of the 23 gene masks with at least five carriers showed a nominally significant association with the target phenotype, suggesting that the additional coding variants identified by WGS are likely to be functionally relevant.

> To quantify the gain from WGS versus WES in UKBB, we compared variant counts between our WGS data with those from the 450,000 original quality functional equivalence release of the UKBB WES data.

> Variants were annotated using the identical VEP pipeline, LOFTEE, CADD and REVEL annotations as described for WGS.

#### Chinese Interpretation

本文的 WGS-vs-WES comparison 是一个独立的辅助分析：作者不是只声称 WGS 更好，而是在具有 WGS 和 WES 的 UKBB 样本中比较 coding variant capture、carrier counts 和 burden-test association strength。关键结论是 WGS 在 PTV masks 中平均每 1,000 人多发现 13 个 carriers，并且 WGS-only additional carriers 在多数有足够 carriers 的 gene masks 中仍显示 nominal association，支持这些额外 WGS coding variants 具有功能相关性。

#### Parameter Notes

- WES comparison dataset: UKBB 450,000 original quality functional equivalence WES release.
- WES annotation: same VEP, LOFTEE, CADD and REVEL pipeline as WGS.
- Additional carrier test: WGS-only variants not identified by WES; evaluated in gene masks with at least five carriers.
- IRS2 example: WGS identifies 15 more IRS2 PTVs than WES, a 79% increase, resulting in almost 50% larger sample size for this mask.
