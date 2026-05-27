# Colocalization

## Module Summary

- Purpose: test whether association signals for different traits or molecular layers are consistent with a shared causal variant.
- Typical upstream step: GWAS/meta-analysis, fine-mapping or locus definition.
- Typical input: GWAS summary statistics, fine-mapped Bayes factors or credible sets, molecular QTL results, disease GWAS resources.
- Typical software: gpu-coloc, coloc-style approximate Bayes factors, CLPP.
- Typical output: colocalization events, posterior probabilities, colocalization clusters, shared-signal candidate mechanisms.
- Typical downstream use: prioritize disease-relevant metabolic traits, molecular mechanisms, causal genes and follow-up loci.
- Notes on overlap with other modules: eQTL/sQTL/pQTL resources can be inputs to colocalization without implying that the paper performed new QTL mapping.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Genetic analysis of circulating metabolic traits in 619,372 individuals | Large-scale phenome-wide colocalization between metabolic trait signals, disease GWAS and molecular QTLs | 86,886 meta_EUR metabolic signals; FinnGen, Pan-UKBB, MVP, FinnGen+MVP+UKBB, CAD/T2D GWAS, eQTL Catalogue, INTERVAL eQTL, UKB-PPP pQTL | gpu-coloc; coloc approximate Bayes factors; CLPP | gpu-coloc priors from manuscript; PP.H4 > 0.9 broad threshold; +/-1 Mb GWAS loci for marginal summary stats; UKB-PPP cis +/-1 Mb; Open Targets CLPP threshold 0.04 | 932,864 colocalization events; 2,946 colocalization clusters; Open Targets credible-set colocalizations | First record |

## Paper Records

### Genetic analysis of circulating metabolic traits in 619,372 individuals

- Citation key: tambets-2026-metabolic-traits
- Evidence location: Results, "Colocalization across molecular layers"; Methods, "Colocalization"; Methods, "Statistical fine mapping".
- Analysis purpose: connect metabolic trait loci to diseases and molecular QTLs, and identify shared-signal clusters that help interpret metabolic trait-disease mechanisms.
- Upstream step: meta_EUR GWAS signal discovery and fine-mapping.
- Input: meta_EUR metabolic trait signals; disease GWAS summary statistics; eQTL/sQTL/pQTL resources; fine-mapped SuSiE LBFs for some datasets; Open Targets credible sets for follow-up.
- Software: gpu-coloc; coloc approximate Bayes factors; CLPP.
- Parameters: PP.H4 > 0.9 for broad colocalization event detection; graph edges defined by PP.H4 > 0.9; CLPP threshold 0.04 for credible set colocalization; GWAS loci defined recursively from smallest P value in +/-1 Mb windows for marginal summary statistic resources.
- Output: colocalization events, connected components/colocalization clusters, prioritized disease colocalizations and low-frequency colocalizations.
- Downstream use: disease interpretation, pulmonary embolism/lactate follow-up, drug target evaluation, online colocalization browser.
- Comparison to existing records: First colocalization module. The previous schizophrenia paper mentioned eQTL colocalization only as background and was not entered here.
- Confidence: high.

#### English Evidence

> To demonstrate how genetic associations with metabolic traits can help to interpret disease associations, we used gpu-coloc to colocalize all 86,886 signals from our meta_EUR analysis with GWAS summary statistics for up to 7,228 traits across three biobanks (FinnGen r12, Pan-UKBB, Million Veterans Program (MVP) and FinnGen+MVP+UKBB meta-analysis) as well as gene expression, splicing and protein QTLs from the expression quantitative trait loci (eQTL) Catalogue, the INTERVAL eQTL study and the UKBB Pharma Proteomics Project (UKB-PPP). Using a stringent colocalization posterior probability (CLPP) threshold ((PP.H4) > 0.9), we detected a total of 932,864 colocalization events which involved all 249 studied metabolic traits at least once.

> We used gpu-coloc to perform large-scale genetic colocalization between metabolic traits and multiple large and publicly accessible repositories and biobanks. The prior probabilities for coloc were set to p1 = p2 = 1e-4, p12 = 1e-5 as recommended in the gpu-coloc manuscript. For the eQTL Catalogue r7, FinnGen r12 and INTERVAL eQTL datasets, we used fine-mapped SuSiE logarithms of Bayes factors (LBFs) available from these resources directly as input to gpu-coloc.

> To define loci for colocalization from each GWAS, we started with the variant with the smallest P value and defined the region in a +/-1 Mb window around that variant as the first locus. We then excluded all variants from the first locus from consideration and proceeded recursively to define additional loci until there were no additional variants with P < 5e-8 remaining.

> We used the CLPP method to test if the association signals represented by two credible sets colocalize. We set the colocalization threshold to CLPP > 0.04 as recommended previously.

#### Chinese Interpretation

本文的 colocalization 是核心分析模块之一。作者先用 gpu-coloc 将 meta_EUR 的 86,886 个 metabolic trait signals 与多个疾病 GWAS、生物样本库 GWAS、eQTL/sQTL 和 pQTL 资源做大规模共定位，主要阈值为 PP.H4 > 0.9。对于已有 SuSiE fine-mapped LBF 的资源，直接用 LBF 输入 gpu-coloc；对于 marginal summary statistics，则先转成 approximate Bayes factors。随后作者把 colocalization events 转成 graph，节点为独立 association signals，边为 PP.H4 > 0.9 的共定位事件，再定义 connected components 为 colocalization clusters。另一个 follow-up 是将本研究 meta_EUR fine-mapped credible sets 与 Open Targets credible sets 用 CLPP 做共定位，阈值为 CLPP > 0.04。

#### Parameter Notes

- Reported: gpu-coloc; p1 = p2 = 1e-4; p12 = 1e-5; PP.H4 > 0.9; CLPP > 0.04; +/-1 Mb GWAS loci; UKB-PPP cis +/-1 Mb.
- Not reported: full gpu-coloc command line in extracted text.
