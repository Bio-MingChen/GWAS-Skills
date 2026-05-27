# Clinical Variant Carrier Analysis

## Module Summary

- Purpose: identify carriers of clinically relevant pLoF/P/LP variants and summarize heterozygous or homozygous carrier burden by gene.
- Typical upstream step: WGS/WES variant calling, QC and functional/clinical annotation.
- Typical input: high-quality WGS/WES variants, VEP/LOFTEE annotations, ClinVar classifications and ACMG gene lists.
- Typical software: VEP, LOFTEE, ClinVar; carrier summarization software not named in this paper.
- Typical output: pLoF/P/LP variant sets, carrier counts, ACMG gene carrier summaries and WGS-vs-WES carrier differences.
- Typical downstream use: human knockout interpretation, clinical actionability assessment and WGS resource characterization.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Whole-genome sequencing of 490,640 UK Biobank participants | Summarize pLoF and ClinVar P/LP carriers in UKB WGS and compare with WES | WGS/WES high-quality variants, WES target regions, ClinVar and ACMG genes | VEP release 101; LOFTEE; ClinVar 20231007 | WES DP >=15/GQ >=30 autosomes; WES DP >=10/GQ >=20 allosomes; WGS AAscore >=0.5, DP >=7 SNVs, DP >=10 indels; missing rate <=10%; gnomAD AF <1%; LOFTEE HC canonical pLoF | pLoF/P/LP carrier counts, homozygous carrier summaries, ACMG gene summaries | First record; clinical carrier/resource characterization rather than association testing |

## Paper Records

### Whole-genome sequencing of 490,640 UK Biobank participants

- Citation key: ukbb-wgs-490640
- Evidence location: main PDF "Loss-of-function variants in WGS"; Supplementary Methods "Putative LoF, Pathogenic/Likely pathogenic variant annotation".
- Analysis purpose: characterize clinically relevant LoF/pathogenic variation and WGS carrier gain relative to WES.
- Upstream step: WGS/WES variant QC and variant annotation.
- Input: WGS GraphTyper dataset; WES comparison data; ClinVar P/LP annotations; ACMG 81 gene list.
- Software: VEP release 101; LOFTEE; ClinVar; carrier counting implementation not named.
- Parameters: WES retained DP >=15 and GQ >=30 for autosomes, DP >=10 and GQ >=20 for allosomes; WGS retained AAscore >=0.5, DP >=7 for SNVs and DP >=10 for indels; samples/sites missing rate <=10%; pLoF high-impact variants in WES target region with gnomAD AF <1%; only LOFTEE HC pLoF in canonical transcript; P/LP ClinVar without conflicting classification.
- Output: pLoF/P/LP variants and carrier counts in WGS; ACMG carrier summaries; WGS-vs-WES carrier comparison.
- Downstream use: human knockout interpretation, clinical diagnostic actionability discussion and WGS resource evaluation.
- Comparison to existing records: This uses annotation, but the carrier-count/clinical-gene summarization is a distinct analysis task.
- Confidence: high.

#### English Evidence

> We identified putative LoF (pLoF) and pathogenic variants in the UKB WGS data and compared with the pLoF/P/LP variants detected in WES.

> From WES, we retained high-quality variants with DP >=15, GQ >=30 for autosomes and DP >=10, GQ >=20 for allosomes. From WGS, we retained high-quality variants with AAscore >=0.5, DP >=7 for SNVs and DP >=10 for Indels. In both datasets, samples and sites with missing rate>10% were filtered out.

> The pLoF variants were defined as alterations with high function impact (stop lost/gained, start lost, frameshift, splice donor/acceptor) in WES target region using VEP (release 101, hg38), with gnomAD allele frequency <1%. LOFTEE was used to distinguish high-confidence (HC) pLoF variants from potential annotation artifacts.

> Among the 81 genes recommended by the American College of Medical Genetics and Genomics (ACMG) for clinical diagnostic reporting, we found 7,313 pLoF, P or LP variants carried by 51,107 individuals.

#### Chinese Interpretation

该模块不是传统 association analysis，而是 WGS resource 的临床变异 carrier 统计。作者先用 VEP/LOFTEE/ClinVar 定义 pLoF/P/LP variants，再统计 heterozygous/homozygous carriers，尤其关注 ACMG recommended genes。该分析还比较 WGS 与 WES 在同一批参与者中发现 high-impact variant carriers 的能力，说明 WGS 因覆盖更均匀/更深而能发现更多 carrier。

#### Parameter Notes

- WES QC: DP >=15 and GQ >=30 for autosomes; DP >=10 and GQ >=20 for allosomes.
- WGS QC: AAscore >=0.5; DP >=7 for SNVs; DP >=10 for indels.
- Missingness: samples and sites with missing rate >10% filtered out.
- pLoF definition: stop lost/gained, start lost, frameshift, splice donor/acceptor; gnomAD AF <1%; LOFTEE high-confidence pLoF in canonical transcript.
- Clinical annotation: ClinVar pathogenic/likely pathogenic with assertion criteria and without conflicting classification.
- Reported ACMG output: 7,313 pLoF/P/LP variants carried by 51,107 individuals across 81 ACMG genes.
