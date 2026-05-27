# LD Clumping

## Module Summary

- Purpose: group, prune, or compare associated variants/loci using LD-informed or genomic-distance-based rules.
- Typical upstream step: GWAS locus discovery, REGENIE Step 1 predictor construction, or sensitivity analysis for independent covariate selection.
- Typical input: associated SNPs/loci, genome-wide significant variants, or common variants used for model fitting.
- Typical software: PLINK when LD pruning/clumping is explicitly reported; some papers use distance-based locus merging without naming software.
- Typical output: LD-pruned common variants, approximately independent common variants, top hits, sentinel variants, or overlapping/non-overlapping locus sets.
- Typical downstream use: association model fitting, novelty assessment, locus comparison, or adjustment for nearby common-variant signals.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Biological insights into schizophrenia from ancestrally diverse populations | Compare current findings with 286 loci from the latest PGC study | Current findings and PGC loci | Not reported in extracted text for this specific comparison | LD-clumped intervals; ligating regions within 250 kb | 142 non-overlapping autosomal loci; 76 unique to multi-ancestry analyses | Locus overlap/novelty comparison against prior schizophrenia GWAS |
| Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health | Identify approximately independent regional common variants for rare variant sensitivity adjustment | Regional common WGS marker-level results near index genes | Not named for this clumping substep | MAF >0.001; P <6.15e-7; +/-500 kb from index gene; clumping r2 <0.001 | Common variant covariates for GLM adjustment | Auxiliary sensitivity step, not locus discovery |
| Whole-genome sequencing of 490,640 UK Biobank participants | Select LD-pruned common variants for REGENIE Step 1 and define top hits/loci for WGS association results | WGS SNP/small indel association results and common variants by ancestry cohort | PLINK for LD pruning; distance-based top-hit/locus merging software not named | PLINK `--maf 0.01 --indep-pairwise 1000kb 0.1`; top hits P <5e-8 within +/-500 kb; merge selected variants within 1 Mb; meta-analysis loci use P <=5e-8 plus +/-500 kb merged regions | REGENIE Step 1 predictors; WGS top hits; sentinel variants and genome-wide significant loci | Combines true LD pruning for model fitting with distance-based top-hit/locus definition; not classical final-locus LD clumping |

## Paper Records

### Biological insights into schizophrenia from ancestrally diverse populations

- Citation key: biological-insights-schizophrenia-diverse-populations
- Evidence location: Results, "Cross-ancestry GWAS of schizophrenia".
- Analysis purpose: evaluate overlap and novelty relative to prior PGC schizophrenia loci.
- Upstream step: cross-ancestry GWAS and COJO/locus discovery.
- Input: findings from this study and 286 loci in the most recent PGC study.
- Software: Not reported in extracted text for this specific comparison. Figure overview mentions "LD clumping (PLINK)", but the methods paragraph for this comparison does not give a command.
- Parameters: LD-clumped intervals; regions within 250 kb were ligated.
- Output: 142 non-overlapping autosomal loci; 76 uniquely detected in multi-ancestry analyses.
- Confidence: medium.

#### English Evidence

> We intersected our findings with 286 loci in the most recent PGC study using LD-'clumped' intervals, ligating regions within 250 kb; this highlighted 142 non-overlapping autosomal loci, 76 being uniquely detected in multi-ancestry analyses (Fig. 2a and Supplementary Table 8). Multi-ancestry GWAS findings revealed additional loci implicating genes such as CACNA1B and NRXN1, which have key functions in neuronal signalling.

#### Chinese Interpretation

作者用 LD-clumped intervals 将本研究发现与最新 PGC schizophrenia 研究中的 286 个 loci 做交集比较，并把 250 kb 内的区域连接为同一区间。该步骤用于判断当前研究相对既有 PGC catalog 的重叠与新增 loci。抽取文本中没有给出具体 PLINK clumping 参数，因此只记录 250 kb ligation 这一明确参数。

#### Parameter Notes

- Reported: LD-clumped intervals; ligating regions within 250 kb.
- Not reported: r2 threshold, p-value threshold, exact software command for this comparison.

### Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health

- Citation key: zhao-2025-wgs-metabolic-health
- Evidence location: Methods, sensitivity analysis after "Genome-wide gene-burden testing in the UKBB".
- Analysis purpose: remove potential confounding of rare variant gene-mask associations by regional common variants.
- Upstream step: marker-level WGS analyses of BMI and T2D.
- Input: regional common variants near index genes.
- Software: Not named in extracted text for this clumping substep.
- Parameters: MAF >0.001; P <6.15e-7; +/-500 kb from index gene; clumping r2 <0.001.
- Output: approximately independent regional common variants used as GLM covariates.
- Downstream use: common-variant-adjusted rare variant burden sensitivity analysis.
- Comparison to existing records: Unlike the schizophrenia paper's LD-clumped locus comparison, this clumping step is only for sensitivity covariate selection.
- Confidence: high.

#### English Evidence

> Regional common variants that could conceivably be driving the rare variant associations (MAF >0.001, P < 6.15 x 10-7, +/-500 kb from index gene) were extracted and clumped (r2 < 0.001) to identify approximately independent variants, which were then included as covariates in a generalized linear model with the cognate gene-burden mask as the predictor variable of interest.

#### Chinese Interpretation

本文中的 LD clumping 是 regional common variant adjustment 的辅助步骤。作者在每个 index gene 周围 +/-500 kb 提取可能解释 rare variant burden signal 的 common variants，并用 r2 <0.001 clumping 得到近似独立的 common variant covariates，再放入 GLM 检查 rare variant gene-mask effect 是否被 common variants 驱动。

#### Parameter Notes

- Reported: MAF >0.001; P <6.15e-7; +/-500 kb; r2 <0.001.
- Not reported: clumping software name in extracted text.

### Whole-genome sequencing of 490,640 UK Biobank participants

- Citation key: ukbb-wgs-490640
- Evidence location: Supplementary Methods, "Single variant association analysis" and "Multi-ancestry meta-analysis of variant-level PheWAS".
- Analysis purpose: construct common-variant predictors for REGENIE Step 1 and define top hits/loci from WGS association and meta-analysis results.
- Upstream step: SNP/small indel variant calling, ancestry assignment, and variant-level GWAS/PheWAS.
- Input: common variants by ancestry cohort for REGENIE Step 1; genome-wide significant WGS/meta-analysis variants for locus definition.
- Software: PLINK for LD pruning; REGENIE for downstream association; distance-based top-hit/locus merging software not named.
- Parameters: PLINK `--maf 0.01 --indep-pairwise 1000kb 0.1`; P <5e-8 or P <=5e-8; +/-500 kb windows; selected top hits within 1 Mb merged into loci; MHC chr6:25.5-34.0 Mb treated as one region.
- Output: LD-pruned common variants for REGENIE Step 1; WGS top hits; merged genome-wide significant loci and sentinel variants.
- Downstream use: REGENIE Step 2 association testing, WGS versus imputed-array top-hit comparison, and multi-ancestry meta-analysis locus reporting.
- Comparison to existing records: This is broader than classical LD clumping. It includes true PLINK LD pruning for model fitting and distance-based top-hit/locus merging for reporting independent association regions.
- Confidence: high.

#### English Evidence

> Association analysis for SNPs and small indels in all autosomal and chromosome X were performed using REGENIE. For Step 1 of REGENIE, we selected a set of common LD-pruned variants for each population cohort using PLINK (options: --maf 0.01 --indep-pairwise 1000kb 0.1). The total number of variants for Step 1 ranged from 266,859 for the ASJ cohort to 709,479 for the AFR (African) cohort.

> We applied a distance-based approach to define a list of associated loci ("top hits") for each phenotype: For each chromosome, if there are variants with P < 5x10-8, we recursively select the variant with the smallest P-value within a +/-500KB window until there are no remaining variants with P < 5 x 10-8. From this list of selected variants, we merge those that are within 1MB of each other into a single locus and select the variant with the smallest P-value as the top hit for that locus.

> To define genome-wide significant loci for each trait, we first extracted all genome-wide significant variants (P <= 5 x 10-8) and the flanking region (+/-500 Kb) around each variant, we then iteratively merged all regions until no overlapping regions remained. The most significant variant in each merged region was defined as the sentinel variant. The whole MHC region (chr6:25.5-34.0Mb) was treated as a single genomic region.

#### Chinese Interpretation

这篇文献中有两个与 LD clumping/variant grouping 相关但用途不同的步骤。第一，REGENIE Step 1 用 PLINK 从每个 ancestry cohort 选择 common LD-pruned variants，作为 polygenic predictor/null model 相关输入；这是明确的软件和参数记录。第二，作者对 WGS GWAS 和 multi-ancestry meta-analysis 的显著结果使用距离窗口定义 top hits/loci：在每条染色体中围绕最小 P 值变异的 +/-500 kb 窗口递归选择 top hits，再把 1 Mb 内的 selected variants 合并为同一 locus；meta-analysis 里则对所有 P <=5e-8 变异扩展 +/-500 kb 后迭代合并区域，并取最显著变异为 sentinel variant。这一部分不是按 LD r2 阈值做的 clumping，但在知识库中应与 LD clumping 一起检索，因为它承担了“把多个显著变异归并为代表性 locus/top hit”的功能。

#### Parameter Notes

- REGENIE Step 1 LD pruning: PLINK `--maf 0.01 --indep-pairwise 1000kb 0.1`.
- Top-hit definition: P <5e-8; recursively select the smallest P-value variant within +/-500 kb by chromosome.
- Top-hit locus merging: selected variants within 1 Mb are merged into one locus; smallest P-value variant becomes the top hit.
- WGS versus imputed-array novelty comparison: WGS top hit considered novel if it does not overlap an imputed-array top hit within at least +/-500 kb, or wider if multiple significant variants were merged during the distance-based procedure.
- Meta-analysis locus definition: extract P <=5e-8 variants plus +/-500 kb flanking regions; iteratively merge overlapping regions; most significant variant is the sentinel variant.
- MHC handling: chr6:25.5-34.0 Mb treated as a single genomic region.
- Not reported: an LD r2 threshold for the distance-based top-hit/locus merging step.
