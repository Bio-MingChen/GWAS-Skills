# Rare Variant Sensitivity Analysis

## Module Summary

- Purpose: test whether rare variant gene-burden signals are robust to single-variant drivers or common-variant confounding.
- Typical upstream step: rare variant gene-based burden discovery.
- Typical input: significant gene-mask associations, single-variant GWAS results, PRS covariates, regional common variants and carrier genotypes.
- Typical software: GCTA-COJO, BOLT-LMM, PLINK/clumping, R GLM.
- Typical output: adjusted burden association statistics and leave-one-out robustness evidence.
- Typical downstream use: distinguish rare coding variant effects from tagged common variant effects and prioritize robust gene discoveries.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health | Check UKBB gene-burden discoveries are not driven by one rare variant or common variant signals | Significant gene masks, existing GWAS variants, regional WGS common variants, PRS covariates | GCTA-COJO, BOLT-LMM, R v4.0.2 GLM, clumping | PRS from independent P <5e-8 GWAS variants; regional variants MAF >0.001, P <6.15e-7, +/-500 kb, clumped r2 <0.001; leave-one-out drops variants one at a time | Rare variant effects mostly independent of common variants; no association driven by a single rare variant | First record |

## Paper Records

### Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health

- Citation key: zhao-2025-wgs-metabolic-health
- Evidence location: Results, "Sensitivity analyses"; Methods after "Genome-wide gene-burden testing in the UKBB".
- Analysis purpose: verify rare variant burden associations are not explained by common variant GWAS effects or by a single rare variant in the burden mask.
- Upstream step: UKBB gene-based burden discovery.
- Input: significant gene masks; independent genome-wide significant single-variant GWAS hits; regional common WGS variants; gene-mask carrier genotypes.
- Software: GCTA-COJO, BOLT-LMM, R v4.0.2 GLM, clumping.
- Parameters: PRS covariate built from independent P <5e-8 variants selected by GCTA-COJO; regional common variants MAF >0.001, P <6.15e-7, +/-500 kb from index gene; regional variants clumped r2 <0.001; leave-one-out drops variants in gene-mask combination one at a time.
- Output: burden test results adjusted for PRS/common variants and leave-one-out evidence.
- Downstream use: support independence of rare coding variant effects and allelic series interpretation.
- Comparison to existing records: First rare variant sensitivity module. COJO and LD clumping are auxiliary substeps here, not the main discovery analysis.
- Confidence: high.

#### English Evidence

> We also tested whether any of our rare variant discoveries were 'tagged' by common-variant associations. We generated polygenic risk scores for each trait and included these as covariates. Of our five confirmed new gene-disease associations, four were modestly attenuated (but retained exome-wide significance) and one was modestly strengthened (HNF4A T2D). We performed additional analyses adjusting for regional, common single-variant associations identified directly in UKBB WGS data (MAF >0.001, P <6.15 x 10-7) and did not observe any meaningful attenuation in test statistics.

> As a further sensitivity analysis, we performed 'leave-one-out analyses,' which confirmed that none of the above gene-level associations were driven by a single rare variant.

> To test whether our significant burden test results are independent of common-variant GWAS associations, we generated polygenic risk scores for each trait and included these as covariates in our linear mixed model. Independent genome-wide significant (P < 5 x 10-8) variants from existing single-variant GWAS summary statistics for each trait were first identified using GCTA-COJO.

> Regional common variants that could conceivably be driving the rare variant associations (MAF >0.001, P < 6.15 x 10-7, +/-500 kb from index gene) were extracted and clumped (r2 < 0.001) to identify approximately independent variants, which were then included as covariates in a generalized linear model with the cognate gene-burden mask as the predictor variable of interest.

#### Chinese Interpretation

该模块记录 rare variant burden signal 的稳健性检查。作者做了三类 sensitivity analyses：第一，用 GCTA-COJO 从 existing single-variant GWAS 中选 independent genome-wide significant variants，构建 PRS 并作为 BOLT-LMM burden model 的额外 covariate；第二，在每个 index gene 周围 +/-500 kb 内提取可能解释 rare variant signal 的 regional common variants，按 r2 <0.001 clump 后加入 GLM；第三，对 gene-mask 内 variants 做 leave-one-out，逐个移除变异检查是否单个 rare variant 驱动 gene-level association。

#### Parameter Notes

- Reported: GCTA-COJO; P <5e-8 PRS variants; MAF >0.001; P <6.15e-7; +/-500 kb; clump r2 <0.001; R v4.0.2 GLM; leave-one-out.
- Not reported: exact PRS scoring command.
