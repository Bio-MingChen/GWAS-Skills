# Lead Variant and Locus Definition

## Module Summary

- Purpose: convert significant variant-trait associations into lead variants, loci and cross-trait LD clusters.
- Typical upstream step: GWAS/meta-analysis association testing.
- Typical input: variant-level association statistics, MAF classes and LD estimates.
- Typical software: PLINK for pairwise LD when reported.
- Typical output: lead variants, loci, independent lead variant clusters and locus-trait pairs.
- Typical downstream use: fine-mapping, colocalization, MR instrument selection and locus catalog reporting.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Genetic analysis of circulating metabolic traits in 619,372 individuals | Define significant locus-trait pairs and independent lead variant clusters across metabolic traits | GWAS/meta-analysis variant statistics and LD | PLINK v1.90b6.26 for pairwise LD | Common/low-frequency standard P threshold; rare variant Bonferroni P = 0.05/80,000,000; 2 Mb lead-variant locus; merge neighbouring loci if lead variants r2 >= 0.05; cross-trait clusters if r2 >= 0.8 | Lead variants, merged loci and shared cross-metabolic trait clusters | First record |

## Paper Records

### Genetic analysis of circulating metabolic traits in 619,372 individuals

- Citation key: tambets-2026-metabolic-traits
- Evidence location: Methods, "Lead variant and locus definition".
- Analysis purpose: define significant loci and independent lead variants across many correlated metabolic traits while limiting locus bleeding from very strong signals.
- Upstream step: GWAS/meta-analysis association testing.
- Input: dataset-metabolic trait-variant triplets passing significance thresholds; LD among lead variants.
- Software: PLINK v1.90b6.26 for pairwise LD among lead variants.
- Parameters: common/low-frequency variants MAF > 0.1% use standard genome-wide significance; rare variants MAF < 0.1% use Bonferroni P = 6.25e-10; lowest P variant designated lead within 2 Mb locus; neighbouring loci merged if lead variants r2 >= 0.05; cross-metabolic trait clusters assigned if r2 >= 0.8.
- Output: independent lead variants, loci and cross-metabolic trait LD clusters.
- Downstream use: fine-mapping locus selection, MR instruments, colocalization signal definition and novelty counts.
- Comparison to existing records: First record.
- Confidence: high.

#### English Evidence

> For the common and low-frequency variants (MAF > 0.1%, ~15 million variants), we used the standard genome-wide significance threshold of P < 5e-8. However, our analysis also included up to 80 million rare variants (MAF < 0.1%) for which the standard P value threshold was too lenient. To be conservative, we treated all rare variant tests as independent and used the Bonferroni correction to establish a more stringent significance threshold of P < 0.05/80,000,000 (6.25e-10). We obtained the set of dataset-metabolic trait-variant triplets by iterating over variants that met these thresholds. The variant with the lowest P value was designated as the lead variant within a 2 Mb locus.

> In each dataset, neighbouring loci were merged into one if their lead variants were in LD with an r2 of at least 0.05. This was done to prevent very strong association signals (for example, -log10P > 300) from 'bleeding' outside the 2 Mb window. To better evaluate the independence of lead variants, we utilized PLINK v1.90b6.26 to calculate pairwise LD between all lead variants in a single genetic ancestry group, assigning them into shared cross-metabolic trait clusters if r2 was at least 0.8. The variant with the smallest P value was assigned as the lead variant for each cluster.

#### Chinese Interpretation

这是本文将海量 variant-trait associations 转换为可比较 loci 的关键步骤。对于 common 和 low-frequency variants 使用标准 genome-wide significance；对于 rare variants 因测试数量巨大，使用更严格的 Bonferroni 阈值。每个 2 Mb locus 中 P 值最低的变异作为 lead variant；如果相邻 loci 的 lead variants 仍有 LD，则按 r2 >= 0.05 合并，避免强信号跨窗口造成重复。跨 metabolic traits 的 lead variants 再用 PLINK 计算 pairwise LD，r2 >= 0.8 的归为 shared cluster。

#### Parameter Notes

- Reported: MAF > 0.1%; MAF < 0.1%; P < 5e-8; P < 6.25e-10; 2 Mb locus; merge r2 >= 0.05; cluster r2 >= 0.8; PLINK v1.90b6.26.
- Not reported: exact PLINK command line.
