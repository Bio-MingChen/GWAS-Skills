# PRS PheWAS

## Module Summary

- Purpose: evaluate genetic risk score association with target disease status and pleiotropic clinical phenotypes.
- Typical upstream step: GWAS summary statistics and PRS effect estimation.
- Typical input: training GWAS summary statistics, target individual genotypes, phecodes/lab measurements, covariates.
- Typical software: PRS-CSx for multi-ancestry posterior SNP effects; regression tools for PheWAS/LabWAS.
- Typical output: PRSs, case-control association results, PheWAS/LabWAS associations.
- Typical downstream use: penetrance/pleiotropy interpretation and ancestry portability comparison.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Biological insights into schizophrenia from ancestrally diverse populations | Test schizophrenia PRS penetrance and pleiotropy across EHR phenotypes | Published/current GWAS training data; MVP/replication target data; phecodes and labs | PRS-CSx; logistic/linear regression | HapMap3 SNPs; 1000 Genomes AFR/EAS/EUR LD reference; covariates age, sex, six ancestry PCs; phecode cases >=2 codes and controls 0 codes; scaled PRS mean 0 s.d. 1 | PRS associations with schizophrenia and PheWAS/LabWAS phenotypes | First record |

## Paper Records

### Biological insights into schizophrenia from ancestrally diverse populations

- Citation key: biological-insights-schizophrenia-diverse-populations
- Evidence location: Methods, "PRS profiling" and "PheWASs and LabWASs"; reporting summary.
- Analysis purpose: assess schizophrenia PRS case-control prediction and pleiotropic EHR phenotype associations.
- Upstream step: GWAS summary statistics and PRS-CSx posterior effect estimation.
- Input: training GWAS summary statistics; target individual-level MVP/replication cohorts; phecodes from ICD-9/ICD-10; lab measurements.
- Software: PRS-CSx; logistic regression; linear regression for LabWAS.
- Parameters: HapMap3 SNPs; 1000 Genomes AFR/EAS/EUR LD reference; logistic regression controlling age, sex and six ancestry PCs for case-control PRS; PheWAS logistic regression covariates age, age squared, gender and six ancestry PCs; case/control phecode definitions >=2 and 0 codes.
- Output: PRSs and association statistics for schizophrenia, phecodes and lab traits.
- Confidence: high.

#### English Evidence

> We constructed PRSs from published and current GWAS results (the 'training' datasets), testing individual-level scores for association with case-control status in MVP or replication cohorts (the 'target' dataset). We used a Bayesian framework that applies continuous shrinkage to test statistics, PRS-CSx, using HapMap3 SNPs and a 1000 Genomes Project LD reference panel (AFR, EAS and EUR). Scores were constructed by summing the number of tested alleles weighted by their effect estimates (for example, the log of the allelic odds ratio). We tested for case-control differences using logistic regression, controlling for age, sex and the first six ancestry PCs.

> We conducted PheWASs to investigate the relationships between neuropsychiatric PRSs and 'phecodes' representing groupings of related ICD-9 and ICD-10 codes. When testing individual phecodes, we required cases and control individuals to have two or more and zero codes, respectively. We applied logistic regression to test scaled PRSs (mean = 0; s.d. = 1) for association with phecodes within ancestry groups, covarying for age, age2, gender and six ancestry PCs. We performed laboratory-wide association scans (LabWASs) across mean, median, maximum and minimum normalized values in individuals with at least two observed measurements using linear regression and the same covariates as were used in the PheWAS analyses.

#### Chinese Interpretation

PRS 部分使用 PRS-CSx 从 published/current GWAS summary statistics 估计多 ancestry posterior SNP effects，并使用 HapMap3 SNPs 与 1000 Genomes AFR/EAS/EUR LD reference。个体 PRS 在 target cohorts 中测试 schizophrenia case-control association，并进一步用 EHR phecodes 做 PheWAS、用 lab measurements 做 LabWAS。PheWAS 中 phecode case 需要至少两次编码，control 为零次编码，PRS 标准化后进入 ancestry 内 logistic regression，并调整年龄、年龄平方、性别和 6 个 ancestry PCs。

#### Parameter Notes

- Reported: PRS-CSx; HapMap3 SNPs; 1000 Genomes AFR/EAS/EUR LD; age/sex/six PCs; phecode case >=2 codes, control 0; scaled PRS.
- Not reported: exact PRS-CSx command and shrinkage hyperparameters in extracted text.
