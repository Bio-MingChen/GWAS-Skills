# WGS Processing and Sample QC

## Module Summary

- Purpose: convert raw sequencing outputs into analysis-ready CRAM/gVCF products while enforcing sample integrity and sequencing quality.
- Typical upstream step: DNA sample selection, library preparation and sequencing.
- Typical input: run folders, FASTQ/CRAM files, sample manifests, array genotype references and QC metrics.
- Typical software: bcl2fastq, BWA-MEM, GATK, Picard, samtools, VerifyBamID, read_haps, FastQC, BamQC, biobambam2, sambamba.
- Typical output: aligned CRAM files, gVCF files, BQSR tables, sample QC pass/fail labels and sequencing data products.
- Typical downstream use: GraphTyper/DRAGEN variant calling, genotype concordance checks, WGS association analyses and rare-variant collapsing.

## Cross-Paper Comparison

| Paper | Purpose | Input | Software | Key parameters | Output | Main difference |
|---|---|---|---|---|---|---|
| Whole-genome sequencing of 490,640 UK Biobank participants | Process UKB WGS data across deCODE, Sanger Vanguard and Sanger Main pipelines under functional equivalence | Sequencer run folders, FASTQ/CRAM files, UKB samples and array genotype data | bcl2fastq, BWA-MEM, GATK, Picard, samtools, VerifyBamID, read_haps, FastQC, BamQC, biobambam2, sambamba | GRCh38 with alt/decoy/HLA; mean coverage target at least 26X; FREEMIX <1% or read_haps rescue for 1-5%; >=95% autosomes covered >=15X; proper pairs >95%; sample identity NRD <2% | Analysis-ready CRAM/gVCF/BQSR data and QC-filtered sequencing samples | First record; resource-level sequencing production method rather than association method |

## Paper Records

### Whole-genome sequencing of 490,640 UK Biobank participants

- Citation key: ukbb-wgs-490640
- Evidence location: Supplementary Methods, "Sequence data processing", Supplementary Notes 1-3, "Sanger Main Pipeline", "WGS Phase 2 workflow", "WGS Phase 3 workflow".
- Analysis purpose: standardize WGS processing across sequencing centers and ensure only high-quality samples proceed to variant calling.
- Upstream step: sample selection, sequencing library preparation and NovaSeq sequencing.
- Input: UKB WGS run data from deCODE and Sanger; CRAM/FASTQ files; UKB array genotype data for identity checks.
- Software: bcl2fastq; BWA-MEM v0.7.17; GATK v4.0.12; Picard MarkDuplicates/CollectWgsMetrics; samtools v1.9; VerifyBamID v1.1.3; read_haps; FastQC; BamQC; biobambam2; sambamba.
- Parameters: GRCh38 reference with alt contigs, decoy contigs and HLA genes; coverage/yield calculations exclude duplicate reads, adapters, overlapping bases and soft-clipped bases; FREEMIX <1% pass or 1-5% reviewed with read_haps; >=95% autosomes covered at >=15X; mapped proper pairs >95%; minimum read length >100 bp; sample identity NRD <2%.
- Output: aligned CRAM, CRAI index, GATK gVCF and BQSR table; QC pass/fail status.
- Downstream use: GraphTyper joint calling, DRAGEN single-sample/aggregated calling, SV calling and association analyses.
- Comparison to existing records: This module captures production/QC workflow that should not be hidden inside variant annotation.
- Confidence: high.

#### English Evidence

> Three commensurate bioinformatics pipelines were developed (Supplementary Note 3: Sequence processing pipeline). All pipelines were designed to comply with the principles of functional equivalence and the Broad Institute Best Practices workflows, which were used on different sets of samples.

> The key components of the per sample data product provided by these pipelines were a bwa mem, GRCh38 (with alt contigs plus additional decoy contigs and HLA genes) reference, aligned cram file, a crai index file, a GATK gVCF file and GATK BQSR quality recalibration table.

> Data processing was split into three phases so that only samples successfully passing analysis quality control criteria for a phase would advance to the next stage of processing.

> To reach the third phase, which included BQSR and small variant calling, a sample had to fulfill the following criteria: FREEMIX < 1% or (1% <= FREEMIX < 5% and read_haps-double_error_fraction < 0.2%), at least 95% of the autosomes covered to >= 15X, proportion of mapped read-pairs with appropriate orientation and separation > 95% and minimum read length > 100 bp.

#### Chinese Interpretation

本文的 WGS processing/QC 是后续所有遗传分析的基础方法。作者不是使用单一 pipeline，而是在 deCODE、Sanger Vanguard 和 Sanger Main 三套流程中遵循 functional equivalence 与 Broad Best Practices。核心输出是 aligned CRAM、CRAI、GATK gVCF 和 BQSR table。样本必须通过 contamination、coverage、proper-pair、read length 和 sample identity 等 QC 才进入后续处理；覆盖度和 yield 的计算明确排除 duplicate reads、adapters、overlapping bases 和 soft-clipped bases。

#### Parameter Notes

- Sequencing/sample scale: 492,729 samples from 491,554 individuals sequenced; 490,640 successfully sequenced individuals.
- Reference: GRCh38 with alt contigs, decoy contigs and HLA genes.
- Contamination: FREEMIX <1% pass; 1-5% can be retained if read_haps double error fraction <0.2%; FREEMIX >=5% fail.
- Coverage: >=95% autosomes covered at >=15X; batch mean coverage expected around 30X with minimum coverage 26X.
- Proper pairs: >95%.
- Identity: non-reference discordance NRD <2% against UKB array genotype data.
- Main outputs: CRAM, CRAI, GATK gVCF and BQSR table.
