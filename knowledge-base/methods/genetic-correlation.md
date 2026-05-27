# Genetic Correlation

## Module Summary

- Purpose: quantify shared genetic effects between traits, datasets or measurement platforms.
- Typical upstream step: GWAS summary statistic generation and harmonization.
- Typical input: GWAS summary statistics and LD score reference panels.
- Typical software: LDSC.
- Typical output: pairwise genetic correlations and matrices for trait comparison.
- Typical downstream use: interpret shared genetic architecture, prioritize correlated phenotypes and assess cross-biobank consistency.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Genetic analysis of circulating metabolic traits in 619,372 individuals | Estimate pairwise genetic correlations among 249 NMR metabolic traits and between biobanks/platforms | EstBB, UKBB_EUR and meta_EUR summary statistics; Pan-UKBB lab/NMR traits; CRP and GlycA | LDSC | 1000 Genomes European LD score reference; Pan-UKBB lifted to GRCh38 | Pairwise genetic correlations; median rg and heatmap summaries | First record |

## Paper Records

### Genetic analysis of circulating metabolic traits in 619,372 individuals

- Citation key: tambets-2026-metabolic-traits
- Evidence location: Results, association testing and genetic correlation paragraphs; Methods, "Genetic correlations".
- Analysis purpose: quantify whether matched metabolic traits share genetic effects across EstBB and UKBB_EUR and characterize genetic correlation structure among 249 metabolic traits.
- Upstream step: ancestry-specific and meta_EUR GWAS summary statistics.
- Input: GWAS summary statistics for 249 NMR metabolic traits in EstBB, UKBB_EUR and meta_EUR; Pan-UKBB lab/NMR summary statistics; CRP and GlycA.
- Software: LDSC.
- Parameters: European reference panel LD scores from 1000 Genomes; Pan-UKBB summary statistics lifted to GRCh38.
- Output: biobank-matched trait genetic correlations and all-pair metabolic trait genetic correlation matrices.
- Downstream use: interpret shared metabolic trait genetic architecture and pleiotropy relevant to MR.
- Comparison to existing records: First record.
- Confidence: high.

#### English Evidence

> We observed high genetic correlation for matched metabolic traits between the EstBB (n = 85,352) and UKBB_EUR (n = 413,897) subsets (median genetic correlation (rg) = 0.91, mean rg = 0.89), indicating that genetic effects are largely shared between the two biobanks.

> We utilized LD score regression (LDSC) to obtain pairwise genetic correlations for all 249 NMR metabolic traits. Correlations were calculated between biobanks for each metabolic trait and between all metabolic traits in three of the largest datasets (EstBB, UKBB_EUR and meta_EUR) using the European reference panel LD scores from 1000 Genomes, as provided by the authors of LDSC. Genetic correlations were also calculated between traits that were present in both Pan-UKBB lab measurements and NMR measurements in the UKBB_EUR cohort, as well as between two inflammation markers, CRP and GlycA. All Pan-UKBB summary statistics were lifted over to the GRCh38 genome version prior to analysis.

#### Chinese Interpretation

作者用 LDSC 估计 NMR metabolic traits 的 pairwise genetic correlation。第一层是检查 EstBB 与 UKBB_EUR 中匹配代谢性状的遗传效应是否一致；第二层是在 EstBB、UKBB_EUR 和 meta_EUR 中计算 249 个 metabolic traits 之间的相关矩阵；另外还比较 Pan-UKBB lab measurements 与 NMR measurements 中共同性状，以及 CRP 与 GlycA。使用的是 1000 Genomes European LD score reference，Pan-UKBB summary statistics 先 liftOver 到 GRCh38。

#### Parameter Notes

- Reported: LDSC; 1000 Genomes EUR LD scores; GRCh38 liftOver for Pan-UKBB.
- Not reported: LDSC command-line flags in extracted text.
