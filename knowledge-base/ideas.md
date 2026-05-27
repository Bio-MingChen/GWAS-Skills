# Paper Ideas

Use this file for cross-paper comparison of research ideas, motivations, and main contributions.

## Records

### Biological insights into schizophrenia from ancestrally diverse populations

- Citation key: biological-insights-schizophrenia-diverse-populations
- Evidence location: main text, abstract and introduction, pages 1-2 in extracted PDF text.

#### English Evidence

> Schizophrenia and related psychoses occur in all human populations, with the highest rates of diagnosis among Black individuals and those of mainly African ancestry. Decades of research have established a highly heritable and polygenic basis for schizophrenia, which is mostly shared across populations. However, a recruitment bias towards European cohorts has led to discoveries that are poorly generalizable to African populations. This exclusion of the world's most genetically diverse populations narrows our understanding of disease biology and risks exacerbating health disparities.

> Building on our previous work characterizing and validating psychiatric diagnoses from electronic health records (EHRs), here we integrate genome-wide single-nucleotide polymorphism (SNP) genotyping data for more than 100,000 individuals of African ancestry (AFR) from the Million Veteran Program (MVP) and Cooperative Studies Program (CSP) #572.

#### Chinese Interpretation

本文将研究问题定位在欧洲 ancestry GWAS 偏倚造成的 AFR 泛化不足和疾病生物学理解不足。主要贡献是建立大规模 AFR schizophrenia GWAS，并与 EUR/EAS 数据整合，随后用 fine-mapping 和 transcriptomic/functional genomics 分析把关联信号推进到候选基因和神经生物学解释。

#### Main Contribution

- 扩展 AFR schizophrenia genetics 研究。
- 通过跨 ancestry GWAS/meta-analysis 改进 loci 发现。
- 通过 fine-mapping 和功能组学整合解释 causal genes。

### Genetic analysis of circulating metabolic traits in 619,372 individuals

- Citation key: tambets-2026-metabolic-traits
- Evidence location: main text, abstract and introduction, page 1 in extracted PDF text.

#### English Evidence

> Although genome-wide association studies (GWAS) for complex diseases routinely profile over one million individuals, studies of molecular traits have lagged behind. Here we performed a GWAS meta-analysis for 249 circulating metabolic traits in the Estonian Biobank and the UK Biobank in up to 619,372 individuals. We identified 88,127 common and low-frequency locus-trait associations from 8,398 loci that converged on shared genes and pathways.

> Recent large-scale GWAS of metabolic traits have continued to uncover novel associations and biological insights. However, for more than half of the metabolic traits that are captured by nuclear magnetic resonance (NMR) spectroscopy, the proportion of heritability explained by genome-wide significant variants remains below 50%, indicating that much larger sample sizes are needed to identify the remaining genetic effects.

#### Chinese Interpretation

本文将研究问题定位在分子性状 GWAS 样本量不足和 low-frequency variants 覆盖不足。作者用 EstBB 与 UKBB 的 NMR 代谢组数据做 249 个 metabolic traits 的大规模 GWAS/meta-analysis，并通过 fine-mapping、phenome-wide colocalization 和 cis-MR 解释代谢性状与疾病结局之间的潜在因果联系。

#### Main Contribution

- 扩大 NMR metabolic trait GWAS 样本量和 low-frequency variant 覆盖。
- 通过 SuSiE fine-mapping 优先解释可信 causal variants。
- 通过 gpu-coloc 和 MR 将 metabolic traits 与 disease GWAS、QTL 和药物靶点解释连接。

### Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health

- Citation key: zhao-2025-wgs-metabolic-health
- Evidence location: main text, abstract and introduction, page 1 in extracted PDF text.

#### English Evidence

> In addition to its coverage of the noncoding genome, whole-genome sequencing (WGS) may better capture the coding genome than exome sequencing. Here we sought to exploit this and identify new rare, protein-coding variants associated with metabolic health in WGS data (n = 708,956) from the UK Biobank and All of Us studies.

> In contrast to earlier common-variant genome-wide association studies (GWAS), where most associated variants are noncoding and the causal gene is often unclear, studies leveraging rare protein-coding variation in gene-based collapsing tests more confidently identify causal genes and directions of effect relative to gene function.

#### Chinese Interpretation

本文将研究问题定位在 WGS 对 coding variation 的捕获优势，以及 rare protein-coding variant gene-based collapsing tests 对 causal gene 解释的优势。作者用 UKBB 和 AoU 的 population-scale WGS 数据研究 BMI 和 T2D，重点不是常规单 SNP GWAS，而是通过 gene-mask burden test 发现 metabolic health 相关基因，并用复制、PheWAS 和 sensitivity analyses 评估信号可靠性。

#### Main Contribution

- 使用 WGS rare coding variant burden test 发现 BMI/T2D 相关 genes。
- 证明 WGS 相比 WES 增加 carrier discovery 和 gene-mask association power。
- 发现 RIF1、UBR3、IRS2 等 metabolic health genes，并将 IRS2 PTVs 连接到 CKD/renal health。

### Whole-genome sequencing of 490,640 UK Biobank participants

- Citation key: ukbb-wgs-490640
- Evidence location: main PDF, abstract/introduction, page 1.

#### English Evidence

> Whole-genome sequencing provides an unbiased and complete view of the human genome and enables the discovery of genetic variation without the technical limitations of other genotyping technologies. Here we report on whole-genome sequencing of 490,640 UK Biobank participants, building on previous genotyping effort.

> Coupling this dataset with rich phenotypic data, we surveyed within- and cross-ancestry genomic associations and identified novel genetic and clinical insights. Although most associations with disease traits were primarily observed in individuals of European ancestries, strong or novel signals were also identified in individuals of African and Asian ancestries.

#### Chinese Interpretation

本文主要贡献是发布和表征 UK Biobank 490,640 人 WGS 资源，并展示 WGS 相对 array imputation 与 WES 在 rare variants、structural variants、UTR/non-coding variants 和 coding variants 捕获方面的优势。文章的方法重点包括单变异关联、多 ancestry meta-analysis、rare variant collapsing/gene-based analysis、UTR collapsing 和 SV association。

#### Main Contribution

- 构建大规模 UKB WGS 资源并系统评估 variant call sets。
- 在多个 ancestry cohorts 中进行 single-variant association 和 cross-ancestry meta-analysis。
- 展示 WGS 在 rare coding/UTR/SV association discovery 中相对 WES 和 imputed array 的增益。
