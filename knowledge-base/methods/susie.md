# SuSiE Fine-Mapping

## Module Summary

- Purpose: estimate credible SNP sets and posterior inclusion probabilities for putatively causal variants at GWAS loci.
- Typical upstream step: COJO/conditionally independent SNP definition and associated interval construction.
- Typical input: GWAS meta-analysis summary statistics, associated intervals, LD reference matrices.
- Typical software: SuSiE-R, MESuSiE, SuSiEx.
- Typical output: 95% credible sets, posterior inclusion probabilities, putatively causal SNPs.
- Typical downstream use: compare fine-mapping resolution across ancestries, prioritize variants for functional integration and enhancer-gene links.
- Notes on overlap with other modules: This file covers named SuSiE-family implementations. A broader `fine-mapping.md` should only be used when papers discuss fine-mapping without a specific tool.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Biological insights into schizophrenia from ancestrally diverse populations | Compare fine-mapping resolution across single- and multi-ancestry schizophrenia GWASs | GWAS meta-analysis results, COJO-based intervals, 1000 Genomes Phase 3 EUR/AFR/EAS LD references | SuSiE-R v0.12.35, SuSiE-X v1.1.2, MESuSiE v1.0 | Collapse COJO variants within 250 kb windows; 95% credible sets; cumulative PIP >= 0.95; tentative causal SNP if PIP > 0.5; remove strand-ambiguous, multi-allelic, MAF < 0.1% SNPs | Credible sets and PIP counts across EUR, AFR+EUR, EUR+EAS, AFR+EAS, AFR+EUR+EAS | First record |
| Genetic analysis of circulating metabolic traits in 619,372 individuals | Fine-map conditionally distinct signals around meta_EUR lead variants | meta_EUR lead variants with MAF > 0.1% in UKBB_EUR; UKBB_EUR in-sample LD | SuSiE v0.14.2, susie_rss, LDstore, rbcor | Exclude MHC; prior weights null; scaled prior variance 0.1; 3 Mb LD windows with 1 Mb overlap; lead variant +/-500 kb in LD matrix; PIP > 0.8 for confident fine-mapped variants | 116,467 independent credible sets; 31,392 fine-mapped to 3,000 putative causal variants | Uses in-sample UKBB_EUR LD and PIP > 0.8 prioritization; not a cross-ancestry SuSiE/MESuSiE/SuSiEx comparison |

## Paper Records

### Biological insights into schizophrenia from ancestrally diverse populations

- Citation key: biological-insights-schizophrenia-diverse-populations
- Evidence location: Results, "Fine-mapping of schizophrenia loci"; Methods, "Fine-mapping and credible sets"; Code availability/reporting summary.
- Analysis purpose: quantify whether cross-ancestry GWAS improves fine-mapping resolution and identify credible causal SNP sets.
- Upstream step: COJO-derived conditionally independent SNPs and GWAS meta-analysis.
- Input: GWAS meta-analysis summary statistics; associated intervals around COJO SNPs; 1000 Genomes Phase 3 LD information for EUR, AFR, EAS.
- Software: SuSiE-R, MESuSiE, SuSiEx; reporting summary gives SuSiE-R v0.12.35, SuSiE-X v1.1.2, MESuSiE v1.0.
- Parameters: 250 kb interval collapsing around COJO variants; QC removed strand-ambiguous SNPs, multi-allelic SNPs and MAF < 0.1% SNPs; credible sets defined by cumulative PIP >= 0.95; tentative causal SNPs PIP > 0.5.
- Output: 95% credible sets, credible interval size/length, PIP > 0.5 SNP counts, genome-wide significant subset counts.
- Confidence: high.

#### English Evidence

> From the COJO SNPs in each meta-analysis, we defined 1,041 unique intervals separated by at least 250 kb, represented by the most significant index SNP in a given window. For each window, we estimated a 95% credible set of SNPs, corresponding to a genomic interval containing one or more putatively causal variants driving a given association signal. For the EUR-only and the meta-analysed GWASs, we used SuSiE-R with a 'blended' LD matrix to quantify fine-mapping resolution by reporting the number of intervals with at least one credible set; the total number of SNPs with a posterior inclusion probability (PIP) greater than 0.5; and how many of those also reached genome-wide significance.

> We used the sum of single effects model (SuSiE) as implemented in the SuSiE-R package, to estimate causal credible SNP sets from GWAS meta-analysis results. First, we defined associated intervals around conditionally independent SNPs, collapsing all COJO variants within 250-kb windows. We calculated reference LD information for 'super populations' in the 1000 Genomes Project Phase 3 data (EUR, AFR and EAS). In brief, for each ancestral population represented in a given GWAS meta-analysis, we applied the following quality-control steps: (1) we removed strand-ambiguous SNPs, multi-allelic SNPs and SNPs with MAF < 0.1%; and (2) we retained common SNPs across these ancestries and present the corresponding LD reference data. Next, we estimated credible sets at each associated interval, defined as the minimum number of ranked variants with a cumulative PIP greater than or equal to 0.95. We used a probability threshold of 0.95 to define credible sets and tentatively classified as causal any SNP with PIP > 0.5.

> We extended these analyses to the direct comparisons of ancestry-specific GWAS results using a recent extension of SuSiE, multi-ancestry sum of the single effects model (MESuSiE). In brief, MESuSiE models ancestry-specific information for two populations (for example, EUR-AFR, EUR-EAS or AFR-EAS) to enhance the precision and resolution of statistical fine-mapping.

> We also considered SuSiEx, another extension of the SuSiE framework, which has been shown to enhance the precision of cross-population fine-mapping while maintaining well-calibrated false positive rates and retaining the capability to identify population-specific causal variants.

#### Chinese Interpretation

本文的 SuSiE-family fine-mapping 从 COJO 独立信号出发，先把 250 kb window 内的 COJO variants 合并成 associated intervals，再结合 GWAS summary statistics 和 1000 Genomes Phase 3 的 EUR/AFR/EAS LD reference 估计 credible sets。SuSiE-R 用于 EUR-only 和 meta-analyzed GWAS，并使用 blended LD matrix；MESuSiE 用于两两 ancestry 比较，显式建模 shared 和 ancestry-specific effects；SuSiEx 用于三 ancestry 比较。可信集以 cumulative PIP >= 0.95 定义，PIP > 0.5 的 SNP 被暂定为 causal。

#### Parameter Notes

- Reported: 250 kb windows; 1000 Genomes Phase 3 EUR/AFR/EAS LD; remove strand-ambiguous, multi-allelic, MAF < 0.1% SNPs; cumulative PIP >= 0.95 credible set; PIP > 0.5 tentative causal SNP.
- Software versions: SuSiE-R v0.12.35; SuSiE-X v1.1.2; MESuSiE v1.0.
- Not reported: exact command line or full prior/model parameters for SuSiE-R/MESuSiE/SuSiEx.

### Genetic analysis of circulating metabolic traits in 619,372 individuals

- Citation key: tambets-2026-metabolic-traits
- Evidence location: Results, association testing and meta-analysis; Methods, "Statistical fine mapping".
- Analysis purpose: identify conditionally distinct association signals and confident putative causal variants for metabolic trait loci.
- Upstream step: meta_EUR GWAS and lead variant definition.
- Input: meta_EUR lead variants with MAF > 0.1% in UKBB_EUR; summary statistics; UKBB_EUR in-sample LD matrices.
- Software: SuSiE v0.14.2; susie_rss from susieR; LDstore; rbcor.
- Parameters: exclude MHC region; prior weights set to null; scaled prior variance 0.1; 3 Mb windows with 1 Mb overlap; lead variant and +/-500 kb variants contained in at least one LD matrix; PIP > 0.8 used for confidently fine-mapped variants in results.
- Output: independent credible sets, PIP values, putative causal variants, predicted missense/splice-altering low-frequency variants.
- Downstream use: low-frequency variant prioritization, Open Targets credible-set colocalization, functional variant interpretation.
- Comparison to existing records: Same broad SuSiE family as the schizophrenia paper, but the workflow is single meta_EUR fine-mapping with in-sample UKBB_EUR LD. It does not use MESuSiE/SuSiEx for cross-ancestry fine-mapping.
- Confidence: high.

#### English Evidence

> We restricted the fine-mapping analysis to the summary statistics from the UKBB_EUR subset, as this allowed us to use in-sample linkage disequilibrium (LD) calculated from the overlapping set of 413,897 individuals and thus avoid a major potential source of false positives. We identified 116,467 independent credible sets, 31,392 (27%) of which were fine-mapped to 3,000 distinct putative causal variants (posterior inclusion probability (PIP) > 0.8).

> We used SuSiE v0.14.2 to identify conditionally distinct association signals around each meta_EUR lead variant that had MAF > 0.1% in the UKBB_EUR subset and excluded variants in the MHC region. We utilized the susie_rss method from the susieR R package with prior weights set to null and scaled prior variance set to 0.1. We use LDstore to calculate in-sample LD matrices for the UKBB_EUR subset of samples on the UKBB's dnanexus platform. To reduce computational complexity, we divided the genomic regions containing variants of interest into 3 Mb wide windows with a 1 Mb overlap and calculated LD for each.

#### Chinese Interpretation

本篇 fine-mapping 使用 SuSiE/susie_rss，对 meta_EUR lead variants 周围的条件独立信号进行解析。为了降低 LD mismatch 带来的 false positives，作者不用外部 reference panel，而是使用 UKBB_EUR overlapping samples 的 in-sample LD。参数上明确设置 prior weights 为 null、scaled prior variance 为 0.1，并用 3 Mb window、1 Mb overlap 计算 LD，保证 lead variant 及其 500 kb 内变异尽量包含在 LD matrix 中。结果层面把 PIP > 0.8 的变异作为 confidently fine-mapped putative causal variants。

#### Parameter Notes

- Reported: SuSiE v0.14.2; susie_rss; LDstore; rbcor; MAF > 0.1%; MHC exclusion; prior weights null; scaled prior variance 0.1; 3 Mb windows; 1 Mb overlap; PIP > 0.8.
- Not reported: exact number of SuSiE effects/L parameter in extracted text.
