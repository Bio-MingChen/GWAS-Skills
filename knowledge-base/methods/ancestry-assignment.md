# Ancestry Assignment

## Module Summary

- Purpose: assign individuals to genetic ancestry groups for stratified association analysis.
- Typical upstream step: genotype/WGS variant processing and PCA projection.
- Typical input: ancestry-informative variants, reference ancestry labels and sample genotypes.
- Typical software: random forest classifier; PCA/projection workflows.
- Typical output: ancestry labels and cohort membership for downstream association tests.
- Typical downstream use: ancestry-specific GWAS/PheWAS, meta-analysis, variant frequency summaries and population-specific interpretation.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Whole-genome sequencing of 490,640 UK Biobank participants | Assign UKB WGS participants to ancestry cohorts for association analysis | 76,399 ancestry-informative gnomAD variants and UKB WGS samples | Random forest classifier trained on gnomAD v3.1 labels | First 16 PCs projected onto UKB WGS; minimum ancestry probability 0.9; other if not confidently assigned; cohorts >1,000 used for GWAS | AFR, ASJ, EAS, NFE, SAS and other/non-confident groups | First record |

## Paper Records

### Whole-genome sequencing of 490,640 UK Biobank participants

- Citation key: ukbb-wgs-490640
- Evidence location: main PDF "Cohorts"; Supplementary Word Methods "Ancestry assignment".
- Analysis purpose: define ancestry cohorts for association analysis and WGS resource characterization.
- Upstream step: WGS genotype processing.
- Input: UKB WGS samples and variant loadings for 76,399 ancestry-informative variants from gnomAD v3.1.
- Software: random forest classifier trained on gnomAD ancestry labels.
- Parameters: first 16 principal components projected onto UKB WGS samples; ancestry labels assigned using minimum probability 0.9; remaining individuals assigned as other; population cohorts with over 1,000 individuals used for genome-wide association analysis.
- Output: five main ancestry cohorts: AFR, ASJ, EAS, NFE, SAS, plus other/non-confidently assigned individuals.
- Downstream use: single-variant association, meta-analysis, rare-variant collapsing and WGS variant count summaries.
- Comparison to existing records: First ancestry assignment module.
- Confidence: high.

#### English Evidence

> We defined five cohorts with distinct ancestry in the UKB WGS dataset using a classifier trained with data from the Genome Aggregation Database (gnomAD; Supplementary Methods), which identified 9,229 participants being of African ancestry (AFR), 2,869 of Ashkenazi Jewish ancestry (ASJ), 2,245 of East Asian ancestry (EAS), 458,855 of non-Finnish European ancestry (NFE) and 9,674 of South Asian ancestry (SAS), and the remaining 7,768 individuals of other ancestries or non-confidently assigned to one group.

> Individuals were assigned to one of 9 ancestry groups using a random forest classifier trained in the gnomAD v3.1 dataset. Variant loadings for 76,399 ancestry-informative variants from gnomAD were used to project the first 16 principal components onto all UKB WGS samples. A random forest classifier trained on nine known ancestry groups within gnomAD (based on HGDP and 1000 Genomes samples) was then used to calculate ancestry probabilities in the UKB WGS samples. We assigned ancestry labels based on a minimum probability of 0.9, and remaining individuals were assigned as "other". Population cohorts with over 1,000 individuals were used for genome-wide association analysis.

#### Chinese Interpretation

作者使用 gnomAD v3.1 的 ancestry labels 训练 random forest classifier，并用 76,399 个 ancestry-informative variants 将前 16 个 PCs 投影到 UKB WGS samples。样本只有在 ancestry probability >=0.9 时才分配到具体 ancestry group，否则归为 other。下游 association analysis 使用样本量超过 1,000 的 ancestry cohorts。

#### Parameter Notes

- Reported: gnomAD v3.1; random forest; 76,399 variants; first 16 PCs; probability 0.9; cohort size >1,000 for GWAS.
- Not reported: random forest hyperparameters.
