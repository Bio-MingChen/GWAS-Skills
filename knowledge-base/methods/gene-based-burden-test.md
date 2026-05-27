# Gene-Based Burden Test

## Module Summary

- Purpose: aggregate rare variants by gene and functional mask to test gene-level association with traits.
- Typical upstream step: WGS/WES variant calling, QC, functional annotation and mask definition.
- Typical input: gene-mask dummy genotypes, phenotypes, covariates and a null model genotype set.
- Typical software: BOLT-LMM, STAAR/STAARpipeline for replication in this knowledge base.
- Typical output: gene x mask burden associations, effect estimates and exome-wide significant genes.
- Typical downstream use: replication, PheWAS, sensitivity analysis, biological interpretation and drug target prioritization.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health | Discover rare coding gene associations with BMI and T2D using WGS | UKBB WGS variants encoded as gene-mask dummy genotypes; BMI/T2D phenotypes; covariates | BOLT-LMM v2.4.1; PLINK2; R v4.0.2 | Null model from common MAF > 0.01 LD-pruned r2 < 0.1 variants; masks: MAF < 0.1% HC PTV, missense REVEL > 0.5, missense REVEL > 0.7; lmmInfOnly; exome-wide P < 6.15e-7 | BMI and T2D gene x mask associations; 27 significant associations in UKBB | First record |
| Whole-genome sequencing of 490,640 UK Biobank participants | Compare WGS and WES rare-variant collapsing PheWAS and discover gene-phenotype associations | DRAGEN WGS/WES datasets; 687 binary and 64 quantitative phenotypes; 5 ancestry groups | Fisher exact test; linear regression; CMH meta-analysis; fixed-effect IVW meta-analysis | 10 nonsynonymous collapsing models plus synonymous negative control; dominant and recessive models; age, sex, 4 PCs, sequencing batch/site; gene caution list P <=1e-7 removed; significance P <=1e-8 | 95 significant gene-phenotype associations with at least 15 qualifying variants; WGS/WES comparison | Uses broad PheWAS and multiple collapsing models; not BOLT-LMM dummy genotype burden test |

## Paper Records

### Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health

- Citation key: zhao-2025-wgs-metabolic-health
- Evidence location: Results, Fig. 1 legend; Methods, "Genome-wide gene-burden testing in the UKBB"; Reporting Summary.
- Analysis purpose: discover genes where rare protein-coding variants collectively associate with BMI or T2D.
- Upstream step: WGS variant processing and annotation.
- Input: UKBB WGS variants; dummy genotype files representing each gene-mask combination; BMI and T2D phenotypes; covariates.
- Software: BOLT-LMM v2.4.1; PLINK2 for LD pruning; R v4.0.2 for GLM follow-up.
- Parameters: common MAF > 0.01 LD-pruned variants with r2 < 0.1 for null model; PLINK2 options `--maf 0.01 --thin-indiv-count 50,000 --indep-pairwise 1,000 kb 0.1`; masks: MAF < 0.1% high-confidence PTVs by LOFTEE, missense REVEL > 0.5, missense REVEL > 0.7; BOLT-LMM default parameters except `lmmInfOnly`; covariates age, age2, sex, age x sex, first 20 WGS PCs and WGS release batch; exome-wide significance P < 6.15e-7.
- Output: gene-mask association statistics for BMI and T2D; significant BMI/T2D genes and masks.
- Downstream use: AoU replication, leave-one-out, PheWAS, common-variant sensitivity analysis.
- Comparison to existing records: This is not standard single-variant GWAS/meta-analysis. It aggregates rare coding variants by gene and mask and uses WGS carrier status as the predictor.
- Confidence: high.

#### English Evidence

> Genome-wide multi-ancestry gene-burden test for T2D and BMI in UKBB. Manhattan plots showing gene-burden test results for T2D and BMI with unadjusted two-sided P values derived from gene-burden testing conducted in BOLT-LMM and plotted on a -log10 scale. Genes passing exome-wide significance (P < 6.15 x 10-7 (0.05/81,350)) are labeled. Points are annotated with variant mask information.

> BOLT-LMM v.2.4.1 was used as our primary analytical software to conduct gene-burden tests. To run BOLT-LMM, we first derived a set of genotypes consisting of common (MAF >0.01) linkage disequilibrium (LD)-pruned (LD r2 < 0.1) variants in people with WGS data to build the null model. Pruning was conducted using PLINK2 on a random subset of 50,000 individuals (options in effect: --maf 0.01 --thin-indiv-count 50,000 --indep-pairwise 1,000 kb 0.1).

> We generate the dummy genotype files in which each gene-mask combination was represented by a single variant, which were required as the genotype input for BOLT-LMM. We then coded people with a qualifying variant within a gene as heterozygous, regardless of the total number of variants they carried in that gene. We then created the dummy genotypes for the MAF <0.1% high-confidence PTVs as defined by LOFTEE, missense variants with REVEL >0.5 and missense variants with REVEL >0.7.

> BOLT-LMM was used to analyze BMI and T2D using default parameters except for the inclusion of the 'lmmInfOnly' flag. The covariates included in our analysis are age, age2, sex, age x sex, the first 20 principal components as calculated from all WGS samples and the WGS-released batch. Only people who withdrew consent or had missing phenotypes and covariates were excluded; filtering resulted in 481,137 and 489,941 samples remaining for BMI and T2D, respectively.

#### Chinese Interpretation

本文的主分析是 WGS rare coding variant 的 gene-based burden/collapsing test。作者先把每个 gene-mask combination 编码成一个 dummy genotype：只要个体在该 gene 内携带符合 mask 的 rare variant，就编码为 carrier，不按携带变异数量累加。mask 包括 LOFTEE high-confidence PTV、REVEL > 0.5 missense 和 REVEL > 0.7 missense。BOLT-LMM 用 common LD-pruned variants 建 null model，再对 BMI 和 T2D 做 gene-mask association。这个模块和普通 GWAS 的核心区别是：单位不是单个 SNP，而是 gene x functional mask。

#### Parameter Notes

- Reported: BOLT-LMM v2.4.1; PLINK2; MAF <0.1%; MAF >0.01 null-model variants; LD r2 <0.1; lmmInfOnly; age, age2, sex, age x sex, 20 PCs, WGS batch; exome-wide P <6.15e-7.
- Not reported: full BOLT-LMM command line.

### Whole-genome sequencing of 490,640 UK Biobank participants

- Citation key: ukbb-wgs-490640
- Evidence location: main PDF "Rare-coding-variant association studies with WES and WGS"; Supplementary Word Methods "Region-based PheWAS methods".
- Analysis purpose: compare WGS and WES rare protein-coding collapsing associations across many phenotypes and identify gene-phenotype signals.
- Upstream step: DRAGEN WGS/WES variant calling and pLoF/damaging variant annotation.
- Input: 460,552 samples after QC; 687 binary phenotypes and 64 quantitative phenotypes; DRAGEN datasets; qualifying variants grouped by gene and model.
- Software: Fisher exact test for binary traits; linear regression for quantitative traits; CMH test and fixed-effect IVW meta-analysis across ancestries.
- Parameters: 10 nonsynonymous collapsing models (9 dominant, 1 recessive) plus synonymous negative control; Ensembl CCDS release 22 genes; quantitative covariates age, sex, 4 genetic PCs and sequencing batch/site; ancestry-specific carrier/noncarrier comparisons; remove 61 gene caution list genes associated with sequencing batch/site at P <=1e-7; significance threshold P <=1e-8 in main results.
- Output: rare-variant collapsing PheWAS gene-phenotype associations and WGS-vs-WES comparison.
- Downstream use: identify WGS-unique/WES-unique associations, evaluate WGS gain over WES, support UTR collapsing extension.
- Comparison to existing records: This is a region/gene-level collapsing PheWAS framework. It differs from Zhao 2025, which encoded gene masks as dummy genotypes and tested BMI/T2D with BOLT-LMM.
- Confidence: high.

#### English Evidence

> Gene-level collapsing analysis, in which aggregation of rare variants is tested for association with disease, has emerged as a powerful method for identifying gene-phenotype associations with high causal confidence. To evaluate the potential power and discovery gain from WGS compared to WES, we analysed 687 binary and 64 quantitative phenotypes using both WES- and WGS-based protein-coding regions (Supplementary Methods). All results for rare-variant collapsing analyses use the single-sample DRAGEN variant calls.

> We performed our previously described gene-level collapsing analysis framework. Briefly, we define high quality qualifying variants (QVs) to create 10 nonsynonymous collapsing models, including 9 dominant models and 1 recessive model, plus an additional synonymous variant model as an empirical negative control (Table S13). We identified QV carriers within each of the 5 ancestry groups across each of the models and compared carriers to non-carriers using the DRAGEN datasets.

> For binary traits, we used Fisher's exact two-sided test to compare the difference in the proportion of cases and controls carrying QVs in each gene (Ensembl CCDS public release 22). For quantitative traits we tested the difference in the mean of the phenotype by fitting a linear regression model, correcting for age, sex, 4 genetic principal components and sequencing batch (WES) or sequencing site (WGS).

> We combined the ancestry specific PheWAS results from each of the 5 ancestries with at least 5 cases in a meta-analysis framework. For binary traits we used our previously described approach applying a Cochran-Mantel-Haenzel (CMH) test to generate combined 2 x 2 x N stratified p values. For quantitative traits, we implemented a fixed-effects inverse-variance weighted meta-analysis combining the linear regression results across the 5 ancestries.

#### Chinese Interpretation

这篇的 gene-based analysis 是 broad rare-variant collapsing PheWAS，而不是只针对 BMI/T2D 的 BOLT-LMM burden test。作者在 5 个 ancestry groups 内按 gene 和 collapsing model 定义 qualifying variant carriers，并将 carriers 与 noncarriers 比较。binary traits 用 Fisher exact test，quantitative traits 用 linear regression 并调整 age、sex、4 PCs 和 sequencing batch/site；随后对 ancestry-specific 结果做 meta-analysis，binary 用 CMH，quantitative 用 fixed-effect IVW。

#### Collapsing Model Notes From Table S13

| Model | gnomAD MAF | UKB MAF | UKB cohort no-call/QC fail | Variant type | REVEL/MTR/CADD cut-off |
|---|---|---|---|---|---|
| syn, synonymous negative control | <=0.005% | <=0.05% | <=0.005% | Synonymous | none |
| ptv, protein truncating | <=0.1% popmax | <=0.1% | <=0.01% | PTV | none |
| ptv5pct, protein truncating <=5% MAF | <=5% popmax | <=5% | <=0.5% | PTV | none |
| UR, ultra-rare damaging | 0% | <=0.005% | <=0.001% | Non-synonymous | REVEL >=0.25 |
| Urmtr, ultra-rare damaging MTR-informed | 0% | <=0.005% | <=0.001% | Non-synonymous | REVEL >=0.25 and MTR <=25th percentile or intragenic MTR <=50th percentile |
| raredmg, rare damaging | <=0.005% | <=0.025% | <=0.005% | Missense | REVEL >=0.25 |
| raredmgmtr, rare damaging MTR-informed | <=0.005% | <=0.025% | <=0.005% | Missense | REVEL >=0.25 and MTR <=25th percentile or intragenic MTR <=50th percentile |
| flexdmg, flexible MAF damaging non-synonymous | <=0.1% popmax | <=0.1% | <=0.01% | Non-synonymous | REVEL >=0.25 |
| flexnonsynmtr, flexible MAF non-synonymous MTR-informed | <=0.1% popmax | <=0.1% | <=0.01% | Non-synonymous | MTR <=25th percentile or intragenic MTR <=50th percentile |
| ptvraredmg, PTV or rare damaging combined | PTV <=0.1% popmax; missense <=0.005% and <=0.05% popmax | PTV <=0.1%; missense <=0.025% | <=0.01% | Non-synonymous | REVEL >=0.25 |
| rec, non-synonymous recessive | <=1% popmax and <=10 homozygous calls | <=1% | <=0.1% | Non-synonymous | none |

#### Parameter Notes

- Reported: 10 nonsynonymous models; 9 dominant, 1 recessive; synonymous negative control; 687 binary traits; 64 quantitative traits; 460,552 samples; age/sex/4 PCs/batch or site; CMH and IVW meta-analysis; P <=1e-8.
- Reported in Table S13: model-specific gnomAD/UKB/no-call thresholds and REVEL/MTR filters listed above.
