# Genotype Concordance QC

## Module Summary

- Purpose: verify sample identity and cross-platform genotype consistency between WGS, WES and array data.
- Typical upstream step: WGS/WES processing and array genotype preparation.
- Typical input: WGS/WES variant calls, UKB SNP array genotypes and shared SNP/indel sites.
- Typical software: bcftools stats, PLINK 1.9, CrossMap, vcftools, bgzip, tabix, Picard GenotypeConcordance.
- Typical output: non-reference discordance metrics, lifted-over array VCFs and pass/fail identity checks.
- Typical downstream use: sample QC, genotype concordance reporting and WGS/WES/array comparison.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Whole-genome sequencing of 490,640 UK Biobank participants | Evaluate WGS/WES/array concordance and sample identity | UKB array data, WGS and WES variants at shared SNP/indel sites | bcftools stats v1.9; PLINK 1.9; CrossMap 0.2.7; vcftools sort; bgzip/tabix; Picard GenotypeConcordance | NRD <2%; array liftover to GRCh38; chromosome 23/24/26 renamed X/Y/MT; chrXY omitted | Concordance QC metrics and GRCh38 array VCFs for concordance checks | First record |

## Paper Records

### Whole-genome sequencing of 490,640 UK Biobank participants

- Citation key: ukbb-wgs-490640
- Evidence location: Supplementary Methods, "Genotype Concordance Workflow" and "UK Biobank Array Data Preparation".
- Analysis purpose: confirm sample identity and quantify genotype consistency across sequencing and array platforms.
- Upstream step: WGS/WES variant calling and UKB SNP array QC file preparation.
- Input: WGS, WES and array genotypes at shared SNP/indel sites.
- Software: bcftools stats v1.9; PLINK 1.9; CrossMap 0.2.7; vcftools sort; bgzip; tabix; Picard GenotypeConcordance.
- Parameters: non-reference discordance (NRD) <2%; array marker QC file `ukb_snp_qc.txt`; `--keep-allele-order`; lift over to GRCh38; omit chrXY; unmapped variants omitted.
- Output: NRD/concordance metrics and array-derived GRCh38 VCFs.
- Downstream use: sample QC pass/fail, WGS/WES comparison and sequencing data validation.
- Comparison to existing records: This is not association testing; it is sample/platform QC and should be separately discoverable.
- Confidence: high.

#### English Evidence

> Genotype Concordance Workflow was used to evaluate concordance between WGS, WES and variants identified using array genotyping by determining NRD (non-reference discordance <2%) values using bcftools stats (v1.9) over all SNP and indel sites shared with the array data (or exome data in genome-exome comparisons).

> For genotype concordance comparisons, UK Biobank array data was lifted over to GRCh38 coordinates. Marker QC file (ukb_snp_qc.txt) was downloaded from the UK Biobank data showcase and used to extract A1 and A2 alleles.

> PLINK 1.9 recode command was used to convert the file sets for individual chromosomes... Plink-converted VCFs were lifted over to GRCh38 coordinates using CrossMap 0.2.7.

#### Chinese Interpretation

该模块用于确认样本身份和跨平台一致性。作者把 UKB array data 转换并 lift over 到 GRCh38，然后在 WGS、WES 与 array 共享的 SNP/indel sites 上用 bcftools stats 计算 NRD。NRD <2% 是关键阈值。这个步骤既服务于 sequencing QC，也支撑后续 WGS-vs-WES、WGS-vs-array 对比，应该从 variant annotation 中独立出来。

#### Parameter Notes

- NRD threshold: <2%.
- Array preparation: use `ukb_snp_qc.txt`; recode per chromosome with PLINK 1.9; preserve allele order.
- Coordinate conversion: CrossMap 0.2.7 to GRCh38; coordinate sort, bgzip and tabix.
- Exclusions: chrXY omitted; 1,896 unmapped variants omitted from further analysis.
