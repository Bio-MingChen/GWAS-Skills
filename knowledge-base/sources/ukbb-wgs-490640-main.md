# Extracted Text: Whole-genome sequencing of 490,640 UK Biobank participants

Source file: `C:\Users\86460\Desktop\Phewas\Whole-genome sequencing of 490,640 UK Biobank participants\Whole-genome sequencing of 490,640 UK Biobank participants.pdf`

## Page 1

692 | Nature | Vol 645 | 18 September 2025
Article
Whole-genome sequencing of 490,640 UK 
Biobank participants
The UK Biobank Whole-Genome Sequencing Consortium*
Whole-genome sequencing provides an unbiased and complete view of the human 
genome and enables the discovery of genetic variation without the technical 
limitations of other genotyping technologies. Here we report on whole-genome 
sequencing of 490,640 UK Biobank participants, building on previous genotyping 
effort1. This advance deepens our understanding of how genetics associates with 
disease biology and further enhances the value of this open resource for the study of 
human biology and health. Coupling this dataset with rich phenotypic data, we 
surveyed within- and cross-ancestry genomic associations and identified novel 
genetic and clinical insights. Although most associations with disease traits were 
primarily observed in individuals of European ancestries, strong or novel signals 
were also identified in individuals of African and Asian ancestries. With the improved 
ability to accurately genotype structural variants and exonic variation in both  
coding and UTR sequences, we strengthened and revealed novel insights relative to 
whole-exome sequencing2,3 analyses. This dataset, representing a large collection  
of whole-genome sequencing data that is available to the UK Biobank research 
community, will enable advances of our understanding of the human genome, 
facilitate the discovery of diagnostics and therapeutics with higher efficacy and 
improved safety profile, and enable precision medicine strategies with the potential 
to improve global health.
The UK Biobank (UKB) is a population ‐based study that collected 
detailed information from 490,640 UK participants, including bio -
logical samples and comprehensive health‐related and demographic 
measures1. Numerous subsequent data collection and generation 
efforts, including multimodal brain imaging 4, proteomics5, metabo-
lomics6 and others, have markedly increased the depth of the dataset. 
Here we present a step change in the UKB resource, and for the life 
sciences, with the completion of whole-genome sequencing (WGS) in 
490,640 participants. In the original release, all samples were geno -
typed1 and imputed to about 96 million single nucleotide polymor -
phisms (SNPs). SNP genotyping and imputation allow the accurate 
characterization of relatively common variants, but these technolo -
gies are not suitable for rare genetic variation and complex regions of 
the genome. UKB samples also underwent whole-exome sequencing7 
(WES), which allows for characterization of the 2–3% of the genome 
that is exonic but omits nearly all non-coding variation and is limited 
in the detection of structural variants (SVs). Rare non-coding variation 
is known to contribute to human diseases and other complex traits, 
although this remains relatively understudied 8– 10. This large-scale, 
deeply phenotyped WGS dataset brings enormous potential to expand 
our understanding of the role of rare non-coding variation in health 
and disease.
We demonstrate the utility of WGS in the identification of about 
1.5 billion variants (comprising SNPs, insertion–deletion (indel) vari-
ants and SVs) in the UKB participants. We observed an 18.8-fold and 
greater than 40-fold increase in observed human variation compared 
to imputed array and WES, respectively. These variants were associated 
with many disease features and traits, enabling improved characteriza-
tion of disease mechanisms, such as variants influencing disease risk 
through non-coding mechanisms. These data can be used to address 
multiple drug discovery and development questions, including target 
selection, validation, assessment of safety concerns, identification of 
patient populations with specific underlying genetic drivers of disease, 
and repositioning opportunities11,12. A valuable unique benefit is that 
these data will facilitate an improved understanding of the selective 
constraints acting on disruption outside the coding genome, which 
will improve the ability to prioritize rare non-coding variants with a 
large effect on disease risk13.
This resource will enable exploration of human genetic variation and 
its effect on disease pathogenesis. The aims of the current study are 
twofold: to describe and characterize the UKB 490,640 WGS resource; 
and to highlight some initial examples of unique insights and future 
avenues for exploration (summarized in Extended Data Fig. 1).
Data processing
Sequencing
The whole genomes of 490,640 UKB participants were sequenced to 
an average coverage of 32.5× (with at least 23.5× per individual; Supple-
mentary Fig. 1) using Illumina NovaSeq 6000 sequencing machines; in 
addition, 1,175 samples were sequenced in duplicate for quality control 
purposes (Supplementary Methods).
https://doi.org/10.1038/s41586-025-09272-9
Received: 6 February 2024
Accepted: 11 June 2025
Published online: 6 August 2025
Open access
 Check for updates
*A list of authors and their affiliations appears at the end of the paper. A full list of members and their affiliations appears in the Supplementary Information.

## Page 2

Nature | Vol 645 | 18 September 2025 | 693
Cohorts
We defined five cohorts with distinct ancestry in the UKB WGS data-
set using a classifier trained with data from the Genome Aggregation 
Database14 (gnomAD; Supplementary Methods), which identified 
9,229 participants being of African ancestry (AFR), 2,869 of Ashkenazi 
Jewish ancestry (ASJ), 2,245 of East Asian ancestry (EAS), 458,855 of 
non-Finnish European ancestry (NFE) and 9,674 of South Asian ances-
try (SAS), and the remaining 7,768 individuals of other ancestries or 
non-confidently assigned to one group. Most individuals (93.5%) were 
of non-Finnish European ancestry, with the remaining 31,785 individuals 
representing other continental populations. Although this resource is 
largely European, this effort also marks an extensive WGS effort so far 
in non-European individuals (Supplementary Fig. 2). The increase is 
notable in the SAS group, where the UKB WGS SAS cohort is two times 
larger than any other WGS cohort of this ancestry available in gno -
mAD v315,16 (2,419 SAS individuals), the 1000 Genomes Project17 (601), 
Trans-Omics for Precision Medicine18 (4,599)18 or the Human Genome 
Diversity Project19 (181).
SNPs and indels
This study reports findings from three different SNP and indel datasets: 
joint calling across all individuals using GraphTyper; single-sample 
calling with DRAGEN 3.7.8; and multi-sample aggregated DRAGEN 
3.7.8 dataset release 2 (Supplementary Methods). This diversity of 
approaches reflects developments of these methods throughout 
the course of this project and gives the opportunity to explore the 
various workflows used by consortium members and other users of  
the UKB.
We called 1,037,556,156 SNPs and 101,188,713 indels using GraphTyper 
(Fig. 1a). Most variants, 1,025,188,151 (98.80%) SNPs and 97,190,353 
(96.05%) indels, were reliable (AAscore >0.5 and <5 duplicate incon-
sistencies; Supplementary Methods). All GraphTyper analyses are 
restricted to this set unless otherwise noted. The number of variants 
identified in at least 1 individual using GraphTyper was 42 times larger 
than the number of variants identified through WES7 (Table 1 and Sup-
plementary Methods). Notably, in the WES dataset, variants in exons 
that are transcribed but not translated were missed; 69.2% and 89.9% 
of the 5′ and 3′ untranslated region (UTR) variants are missing from 
the WES dataset, respectively. We estimate that, even inside coding 
exons curated by ENCODE20 at present, 13.7% of variants are missed in 
the WES dataset (Table 1 and Supplementary Tables 1 and 2). A subset 
of the missed variants is explained by the 25,853 fewer samples that are 
available in the WES dataset release. Manual inspection of a subset of 
the missing variants in the WES dataset, in which both whole-exome 
and whole-genome calls were available, suggests that these are absent 
owing to both missing coverage in some regions and genotyping fil-
ters. Almost all variants identified in the WES dataset are found in 
the WGS dataset (Table 1).
We compared the DRAGEN single-sample WGS dataset to the pre-
viously published DRAGEN WES dataset21 to explore the number of 
variants identified across coding, splice and 5′ and 3′ UTR annotation 
categories. As previously described22, a greater number of variants 
were captured in the WGS data across all annotation categories, with 
most (98.26%–99.67%) variants identified in the WES dataset being 
captured in the WGS data (Table 2). WES did not capture many of the 
UTR variants, particularly 3′ UTR variants, for which only 24.78% of 
variants present across both datasets were found in the WES data, 
compared to 99.67% in the WGS data (Table 2). Notably, the pattern 
of variant numbers was generally similar between GraphTyper and 
DRAGEN single-sample datasets.
Using the DRAGEN aggregated dataset release 2, we called 
1,081,661,407 PASS SNPs and 129,273,976 PASS indels on autosomes, 
sex chromosomes, mitochondria and alternative contigs of the whole 
cohort (Supplementary Table 3).
Quality assessment is based on Genome in a Bottle samples extracted 
from the joint call set after cohort-level filtering (genotype inconsist-
ency among 1,043 trios and between 177 monozygotic twins) and 
cohort-level genotype missingness. In high-confidence regions, for 
Genome in a Bottle samples, the sensitivity and precision of PASS 
SNPs are 98.95% and 99.97%, respectively, and the sensitivity and 
precision of PASS indels are 97.43% and 99.85%, respectively (Supple-
mentary Table 4). In autosomes, for trios, genotype inconsistency of 
PASS variants is 0.029% in high-confidence regions, and 0.829% in 
low-confidence regions. For twins, genotype inconsistency of PASS vari-
ants is 0.036% in high-confidence regions, and 1.650% in low-confidence 
regions (Supplementary Table 5). Across the cohort, genotype missing-
ness of PASS variants is 0.005% in high-confidence regions, and 0.010% 
in low-confidence regions (Supplementary Table 6).
Using random downsampling of samples, we investigated the gain 
in number of variants in the UKB DRAGEN aggregated variant dataset 
as sample size increases from 1,000 to 490,541 (Extended Data Fig. 2). 
As expected, for common variants (for example, >1% frequency), we do 
not observe an increase in number of variants with increasing sample 
size, but for the rarest variants (for example, ≤0.001% frequency), we 
observe substantial increases in number of variants with sample size, 
even at the highest sample size, supporting the value of continuing 
very large-scale sequencing efforts to discover novel and high-impact 
rare variants (Extended Data Fig. 2).
SVs
We identified SVs in each individual using the DRAGEN SV caller and 
combined these with variants from a long-read study23 and the assem-
blies of seven individuals24. The resulting 2,739,152 SVs were genotyped 
with GraphTyper24, of which 70.3% (1,926,132; Fig. 1b) were considered 
reliable (Supplementary Methods); 262,720 duplications, 479,265 inser-
tions and 1,184,147 deletions. SVs were defined as variants being at least 
50 base pairs (bp) and the size distribution showed a well-documented 
skew towards short variants (Fig. 1d).
On average, we identified 13,102 reliably called SVs per individ -
ual; 7,340 deletions and 5,762 insertions or duplications (Fig.  1b). 
These numbers are greater than the 7,439 SVs per individual found 
by gnomAD-SV25, another short-read study, but considerably smaller 
than the 22,636 high-quality SVs found in a long-read sequencing 
study23, mostly owing to an under-representation of insertions and SVs 
in repetitive regions. Despite the number of SVs being much smaller 
than the number of SNPs and indels, the number of base pairs affected 
per haploid genome on average (3.6 Mb) is comparable to that of SNPs 
(2.9 Mb) and indels (1.5 Mb). Most of the SVs are very rare; 1,470,329 
(76.3%) are carried by fewer than 10 individuals (<0.001% frequency). 
We observed that rare variants are generally longer than common 
variants with a median length of 1,660 bp for deletions carried by 
fewer than 10 individuals and 169 bp for deletions with frequency 
above 1% (Fig. 1b).
Variant identification was performed analogously to that for the 
UKB 150,119 release 22 but replacing Manta 26 with the DRAGEN SV 
caller, which identifies a greater number of insertions. Owing to the 
improved discovery step and a modified variant filtering procedure, 
the number of reliably called SVs is approximately threefold larger in 
the current set compared to the previous release22. Out of the 637,321 
SVs reliably called in our previous call set, 590,037 (92.6%) are also 
reliably called in the current call set. An additional 11,958 (1.8%) were 
part of the genotyping set but no longer considered reliable when 
genotyped, and the remaining 35,327 (5.5%) were not part of the cur-
rent set of variants.
The number of variants called per individual varies by population, 
with the largest number of variants called in individuals in the AFR 
cohort, followed by the EAS, SAS, ASJ and finally the NFE cohort, for 
which individuals had the lowest number of called variants when com-
pared to the current reference genome (Fig. 1a).

## Page 3

694 | Nature | Vol 645 | 18 September 2025
Article
Phenotype associations
We integrated deep phenotyping data27 available for most UKB par-
ticipants and performed genetic association analysis across selected 
disease outcomes captured with electronic health records and 
molecular and physical measurement phenotypes, many of which are 
well-established disease biomarkers. Association testing was performed 
for all observed genetic variants and using several genetic models; 
we included single-variant tests, multi-ancestry meta-analysis, rare- 
variant collapsing analysis and SV analysis (Supplementary Methods).
Genome-wide association analysis
Genome-wide association analysis for individual SNPs and small indels 
was performed using the GraphTyper dataset in each ancestry cohort 
for 764 ICD-10 codes (n cases >200) and 71 selected quantitative phe-
notypes (n > 1,000; Supplementary Table 7). For the NFE cohort, we 
estimated the gain in discovery and improvement of fine mapping 
in association signals observed with the WGS call set versus variants 
observed in the imputed array genetic dataset1 using equivalent analysis 
results with the same cohort and phenotyping strategy. We observed 
OTH
SAS
NFE
EAS
ASJ
AFR
5.5 6.0
Count (×106)
Count (×103) Count (×103)
Count (×106) Count (×104)
6.5
SNP
1.3 1.4 1.5
Indel
0 1 2 3
Singleton
OTH
SAS
NFE
EAS
ASJ
AFR
5 6
SV insertion
7 8 9
SV deletion
n = 7,531
n = 5,332
n = 9,956
n = 34,562
n = 184,844
n = 941,922
0
5,000
10,000
>10%1−10%0.1−1%
0.01−0.1%0.001−0.01%
<0.001%
Frequency class
Deletion size (bp)
1,184,147479,265262,720
0 1,926,132Variants
0
5,000
15,000
10,000
10,00020,00030,00040,00050,00060,00070,00080,00090,000100,000
SV length (bin width = 1,000 bp)
0
5,000
10,000
15,000
1,0002,0003,0004,0005,0006,0007,0008,0009,00010,000
SV length (bin width = 100 bp)
0
30,000
60,000
90,000
120,000
50100200 300 400 500 600 700 800 9001,000
SV length (bin width = 10 bp)
Number of SVs
SV type
Deletion
Insertion
Duplication
c
d
a
b
Fig. 1 | Variant call sets. a, The density (counts) of the per-individual number  
of variants split up by the five populations considered in this study from the 
GraphTyper call sets. Panels show number of SNPs, indels, singleton SNPs and 
indels, combined number of SV insertions and duplications and SV deletions.  
b, The length of SV deletions discovered in this study, split by the frequency of 
the variant. Data are represented as box plots; the middle line represents the 
median, the lower and upper part of the red box plot correspond to the first  
and third quartiles, and the upper whisker extends from the 75th percentile to 
the 95th percentile. n indicates the number of SV deletions per frequency bin. 
c, The number of variants discovered split by variant class (duplication, insertion 
and deletion). d, The size of insertions and deletions discovered shown in range 
from 50 bp up to 1,000 bp, 10,000 bp and 100,000 bp.

## Page 4

Nature | Vol 645 | 18 September 2025 | 695
that whereas the increase in discovery was modest for common variant 
associations (Supplementary Fig. 3), the ability to fine map association 
signals was improved, and this was not due only to the loss of power 
in association tests attributable to imputation accuracy in the array 
dataset. We identified 33,123 associations (P value < 5 × 10−8 ) across 
763 binary and 71 quantitative genome-wide association study (GWAS) 
datasets (Supplementary Methods). Of these, 3,991 (12.05%) are new 
to the WGS data when compared to those identified using only array 
imputed variants. As expected, most associated variants novel to WGS 
are rare variants, including 86% of associations with minor allele fre-
quency (MAF) <0.0001, whereas only 2% of associations with MAF > 0.1 
are novel to WGS (Supplementary Fig. 3). Among the 29,357 associations 
identified using array imputed variants, 2,984 had a different, more 
significant, lead variant in the WGS variants, resulting in improved fine 
mapping of the association signals observed (Supplementary Table 8). 
For example, a common variant association uncovered by WGS that 
was previously missed by the imputed array data is near genes MRC1 
and TMEM236 in chromosome 10, where we identified an association 
between rs371858405 (NFE MAF = 0.24) and reduced hypothyroidism 
risk (odds ratio (OR) = 0.94, P value = 2.6 × 10−11 ). In the imputed data, 
the region within the WGS lead variant has sparse SNP coverage when 
compared to adjacent regions (Supplementary Fig. 4b), probably a 
result of a patch to the hg19 reference genome (chr10_gl383543_fix) 
that occurred after the UKB genotyping array was designed. A second 
example illustrating a new biological findings with rare genetic varia-
tion is the observation of a rare frameshift variant (MAF = 5.1 × 10−5 ) in 
FOXE3 chr. 1: 47417015:GC:G (rs1176723126) found to be significantly 
associated with the first occurrence phenotype ‘other cataract’ (ICD-10 
code H26; P value = 6.2 × 10−9 ; Supplementary Fig. 4b). The link between 
FOXE3 and cataract, and other ocular diseases, was reported in previous 
familial studies and human and mouse disease models28, but the asso-
ciation was not observed in the UKB imputed array or meta-analyses 
that included the UKB imputed array29.
Multi-ancestry meta-GWAS
T o examine multi-ancestry genetics of tested health-related pheno-
types, we performed trans-ancestry meta-analysis of the GraphTyper 
GWAS data across 5 ancestries for 68 quantitative traits with ≥1,000 
measurements in at least 2 ancestries and 228 ICD-10 disease out -
comes with ≥200 cases in at least 2 ancestries. We identified 28,674 
genome-wide significant (GWS; P value < 5.0 × 10−8 ) associations in the 
meta-analysis (Supplementary Methods, Supplementary Fig. 5 and Sup-
plementary Table 9); of these, 1,934 associations were observed only 
in the meta-analysis, 26,478 were also observed in the NFE analysis, 82 
were observed only in 1 of the non-NFE cohort analyses, and the remain-
ing 180 associations were observed in more than 1 ancestry cohort 
(Fig. 2 and Supplementary Table 10). Among the 28,674 identified 
associations, 4,760 (16.6%) were not previously reported in the GWAS 
Catalog or OpenTargets30 (Supplementary Methods, Supplementary 
Fig. 3b and Supplementary Table 9).
Of the meta-analysis significant associations, 126 were more sig -
nificant in non-NFE ancestries (lead variant with the smallest P value) 
despite the much smaller sample size compared to NFE (Supplementary 
Fig. 6a): 83 with strongest signals in AFR, 37 in SAS, 5 in EAS and 1 in ASJ. 
Almost all 126 significant sentinel variants had MAF <0.5% in NFE; the 
median MAF enrichment compared with NFE is highest in AFR (MAFAFR/
MAFNFE) = 828.49, followed by EAS and SAS with a relatively wide range 
of enrichment (Supplementary Fig. 6b). For example, we observed 
ancestry-specific associations in the HBB locus (Extended Data Fig. 3). 
The lead variant, rs334 (chr. 11:5227002:T:A), a missense variant in 
the HBB gene, is the primary cause of sickle cell disease, resulting in 
abnormal haemoglobin. Despite causing sickle cell disease, rs334-A 
is specifically common in AFR, driven by its protective effect against 
malaria and selective advantage in AFR31. One HBB splice site variant 
rs33915217 (chr. 11:5226925:C:G) is associated with β-thalassaemia and 
anaemia with elevated frequency specifically in SAS, potentially shaped 
by genetic drift, founder effect or unknown selective advantage 32. 
Another HBB nonsense variant, rs11549407 (chr. 11:5226774:G:A), is 
associated with thalassaemia and anaemia detectable only in NFE given 
the large size (P value < 5.6 × 10−62 , β  = 6.9). rs11549407-A introduces 
a premature stop codon, leading to an unstable haemoglobin mol -
ecule, but it has not been shown to confer protection against malaria 
or other pathogens. Under the same selection pressure of malaria,  
a G6PD missense variant rs1050828 (chr. X:154536002:C:T), which 
Table 1 | Numbers of variants identified in at least one individual stratified by annotation across the GraphTyper dataset, 
using Ensembl version 101 annotations comparing WES and WGS data releases
Annotation WGS WES Intersection Union Unique to 
WES
Present  
WES (%)
Missing  
WES (%)
Present  
WGS (%)
Missing 
WGS (%)
Coding 12,563,849 10,997,033 10,813,189 12,747,693 183,844 86.267 13.733 98.558 1.442
Splice 922,111 799,114 784,865 936,360 14,249 85.343 14.657 98.478 1.522
5′ UTR 3,127,742 973,615 944,458 3,156,899 29,157 30.841 69.159 99.076 0.924
3′ UTR 13,941,989 1,406,375 1,366,180 13,982,184 40,195 10.058 89.942 99.713 0.287
Proximal 490,613,217 12,482,022 11,988,515 491,106,724 493,507 2.542 97.458 99.900 0.100
Intergenic 601,209,600 182,763 165,217 601,227,146 17,546 0.030 99.970 99.997 0.003
Sum 1,122,378,508 26,840,922 26,062,424 1,123,157,006 778,498 2.390 97.610 99.931 0.069
Percentages are based on the number of variants compared to the union across WES and WGS variants per annotation type. Supplementary Tables 1 and 2 show stratified versions of this table.
Table 2 | Numbers of variants identified in at least one individual stratified by annotation across the DRAGEN single-sample 
dataset annotated using SnpEff v4.3 against Ensembl Build 38.92
Annotation WGS WES Intersection Union Unique to WES Present WES (%) Unique to WGS Present WGS (%)
Coding 12,226,571 11,596,546 11,522,471 12,300,646 74,075 94.28% 704,100 99.40%
Splice 1,180,346 1,107,034 1,086,157 1,201,223 20,877 92.16% 94,189 98.26%
5′ UTR 4,867,014 1,892,335 1,859,132 4,900,217 33,203 38.62% 3,007,882 99.32%
3′ UTR 16,211,884 4,030,034 3,976,725 16,265,193 53,309 24.78% 12,235,159 99.67%
For DRAGEN, high-quality variant counts are limited to the 460,552 samples for which we had both WES and WGS available. Percentages are based on the number of variants compared to the 
union across WES and WGS variants per annotation type. Supplementary Table 3 shows a stratified version of this table.

## Page 5

696 | Nature | Vol 645 | 18 September 2025
Article
causes the G6PD deficiency and haemolytic anaemia but provides pro-
tection against severe malaria, reaches high frequency in AFR (14.7%) 
but remains rare in NFE (0.005%). It is an AFR-specific GWS signal linked 
to increased reticulocyte and bilirubin levels, indicating compensatory 
release triggered by haemolysis.
Loss-of-function variants in WGS
Naturally occurring human genetic variation known to result in dis-
ruption of protein-coding genes provides an in vivo model of human 
gene inactivation. Individuals with loss-of-function (LoF) variants, 
particularly those with homozygous genotypes, can therefore be 
considered a form of human ‘knockouts’ . Studying human knock-
outs affords an opportunity to predict phenotypic consequences 
of pharmacological inhibition. Besides putative LoF (pLoF) variants 
that can be predicted on the basis of variant annotation, ClinVar 23 
also reported pathogenic or likely pathogenetic (P or LP, respectively) 
variants with clinical pathogenicity. Among the 490,000 UKB WGS 
participants (GraphTyper dataset), we found that there are 10,071 
autosomal genes with at least 100 heterozygous carriers and 1,202 
autosomal genes with at least 3 homozygous carriers. Among the 81 
genes recommended by the American College of Medical Genetics 
and Genomics (ACMG)33 for clinical diagnostic reporting, we found 
7,313 pLoF , P or LP variants carried by 51,107 individuals. Furthermore, 
there are 81 homozygous carriers of pLoF , P or LP variants found in 14 
ACMG genes, of which 56 participants carry mutations in DNA repair 
pathway genes such as MUTYH, PMS2 and MSH6 (Supplementary 
Table 11). Among them, a subset are clinically actionable genotypes 
with a confirmed functional impact in the corresponding inherit -
ance mode. Further validation, and confirmation with ACMG diag -
nostic criteria, is needed to determine which variants are clinically  
actionable.
Comparing the UKB WGS dataset versus the WES dataset, among 
the same set of 450,000 participants, about 16,000 autosomal genes 
harbouring pLoF , P or LP variants in ≥1 carriers in both WGS and WES. 
However, WGS enabled us to find more carriers of high-impact variants 
(for example, the median difference in the number of carriers is 44 more 
in the WGS dataset compared to the WES dataset for the gene sets with 
>100 carriers; Fig. 3). Partially attributable to quality control criteria 
(Supplementary Methods), this is also expected given the more even 
and deeper coverage in WGS.
Rare-coding-variant association studies with WES and WGS
Gene-level collapsing analysis, in which aggregation of rare vari -
ants is tested for association with disease, has emerged as a power-
ful method for identifying gene–phenotype associations with high 
allelic heterogeneity21,34. So far, most collapsing analyses have used 
WES data35. We reasoned that the greater coverage of WGS compared 
to WES could increase power to detect gene–phenotype associations. 
We performed two collapsing analysis-based phenome-wide associa-
tion studies (PheWAS) on an identical sample of 460,552 individuals 
using both WES- and WGS-based protein-coding regions (Supplemen-
tary Methods). All results for rare-variant collapsing analyses use the 
single-sample DRAGEN variant calls. In total, we tested for the associa-
tion between 18,930 genes and 751 phenotypes (687 binary ‘first occur-
rence’ phenotypes and 64 quantitative traits that met our inclusion 
criteria; Supplementary Methods and Supplementary Table 12) using 
10 non-synonymous and 1 synonymous control collapsing analysis 
models (Supplementary Table 13 and Supplementary Methods). We 
meta-analysed the separate ancestry strata and set the significance 
threshold at P value ≤ 1 × 10−8 , which was previously empirically  
validated21.
In total, we identified 1,359 significant gene–phenotype associa -
tions, of which 87.4% (1,188) were significant in both the WES and WGS 
PheWASs (184 binary and 1,004 quantitative associations), 7.7% (105) 
were significant only in the WGS PheWAS (23 binary and 82 quantitative 
associations), and 4.9% (66) were significant only in the WES PheWAS 
(15 binary and 51 quantitative associations; Supplementary Table 14). 
There was high correlation between −log10[P values] derived from WES 
1,934
26,478
57
22
3
87
32
3
26
8
1
9
3
1
10
1
10
100
1,000
10,000
Number of GWS associations
Meta
NFE
SAS
AFR
ASJ
EAS
010,00020,00030,000
Set size
Fig. 2 | UpSet plot of GWS associations across ancestries. Ancestry labels are sorted by number of GWS associations in each set: meta-analysis (Meta), NFE, SAS, 
AFR, ASJ and EAS.

## Page 6

Nature | Vol 645 | 18 September 2025 | 697
and WGS (Spearman’s rank correlation coefficient = 0.95, P < 2.2 × 10−16 ; 
Supplementary Fig. 7). Across both binary and quantitative traits, there 
were 29 genes with significant associations unique to WGS and 20 genes 
with significant associations unique to WES (Supplementary Fig. 8). 
Three genes uniquely associated with either technology are in the major 
histocompatibility complex region: V WA7 (WES) and HLA-C and C2 
(WGS). Fewer than 3.3% of gene–phenotype pairs had an absolute differ-
ence in −10 × log10[P values] of greater than 5 units and fewer than 0.56% 
had greater than 10 units (Supplementary Fig. 9). Across all 14,130,325 
gene–phenotype associations (significant and non-significant), there 
were 54,818 with greater than a 10-unit difference that achieved a lower 
P value in the WGS results, compared to 23,687 that achieved a lower 
P value in the WES results (Extended Data Fig. 4).
We identified 95 significant gene–phenotype associations with 15 
genes recurrently mutated in clonal haematopoiesis and myeloid can-
cers as described previously36, which are potentially driven by somatic 
qualifying variants. Of these, 70 were detected by both technologies, 
11 were unique to WGS and 14 were unique to WES. Associations unique 
to WGS included protein-truncating variants in TET2 and other dis -
orders of white blood cells (WGS P  value = 3.62 × 10−13 , OR = 8.08, 
95% confidence interval (CI) = 5.02–12.40; WES P value = 4.23 × 10−7 , 
OR = 6.18, 95% CI = 3.26–10.70). We also found an association between 
protein-truncating and predicted damaging missense variants in SRSF2 
and reticulocyte percentage (WGS P value = 1.92 × 10−6 , β  = 0.30, 95% 
CI = 0.17–0.42; WES P value = 3.7 × 10−18 , β  = 0.60, 95% CI = 0.47–0.74) 
significant only in the WES results (Supplementary Table 14).
Overall, although association results between the WES and WGS 
DRAGEN datasets are highly correlated, there are genes for which 
coverage is improved in WGS, resulting in modestly improved asso-
ciation statistics. One example is PKHD1, for which associations with 
three quantitative phenotypes were more significant in WGS than 
WES: γ-glutamyl transferase (WES P  value = 4.63 × 10−18 , β  = 0.19, 95% 
CI = 0.15–0.24; WGS P value = 1.24 × 10−19 , β  = 0.20, 95% CI = 0.16–0.24), 
creatinine (WES P  value = 3.85 × 10−10 , β  = −0.04, 95% CI = −0.06 to 
−0.03; WGS P value = 2.14 × 10−12 , β  = −0.05, 95% CI = −0.06 to −0.03) 
and cystatin C, which achieves significance only in the WGS data 
(WES P value = 3.02 × 10−8 , β  = −0.05, 95% CI = −0.07 to −0.03; WGS 
P value = 3.04 × 10−9 , β  = −0.04, 95% CI = −0.06 to −0.03; Supplemen-
tary Table 14). The number of samples with ≥10× coverage of PKHD1 is 
lower in WES than WGS at specific protein-coding sites (Supplementary 
Fig. 10), demonstrating the value of WGS to ascertain variants and 
associations in regions not well captured by WES.
We calculated coverage statistics in the WES and WGS datasets for 
each protein-coding gene (Supplementary Table 15). There are only 
638 genes in the WGS for which <95% of the protein-coding sequence 
had on average at least 10× coverage across the cohort, compared to 
around twice as many (1,299) in the WES dataset21. This improved cover-
age of some genes in the WGS data compared to WES demonstrates the 
value of WGS for improved discovery potential in some protein-coding 
regions.
Rare-variant PheWAS of UTRs
T o understand the contributions of rare UTR variants to phenotypes, 
we used the UKB single-sample DRAGEN WGS data to compile about 
13.4 million rare (MAF < 0.1%) variants from both 5′ and 3′ UTRs of 
protein-coding genes across the 5 defined ancestries. We performed 
two multi-ancestry collapsing PheWASs: UTR alone and UTR plus pro-
tein coding.
We tested the aggregate effect of UTR-alone qualifying variants on 
binary and quantitative phenotypes for 5′ UTRs alone, 3′ UTRs alone 
and 5′ and 3′ UTRs combined (Supplementary Table 12). Each was run 
using six collapsing analysis models to capture a range of MAF and 
CADD37– 39 thresholds. Any UTR sites that overlapped a protein-coding 
site were omitted. Using a previously described n -of-1 permutation 
approach 21, we confirmed that P  value ≤ 1 × 10−8  is an appropriate 
significance threshold (Supplementary Methods). We observed 63 
significant associations (1 binary trait and 62 quantitative traits) 
comprising 32 unique genes and 37 unique phenotypes (Fig. 4  and 
Supplementary Table 16). Many of these gene–phenotype associa -
tions have previously been identified with rare protein-coding vari-
ants or have GWAS support 38,39. For example, 32 of 63 (51%) signals 
were also significant in the WGS protein-coding collapsing PheWAS 
already described, and 52 of 63 (83%) had a common variant within 
500 kilobases (kb) significantly associated with the same phenotype 
in the UKB WGS Consortium GWAS already described (Supplementary 
Methods and Supplementary Table 16). The observed associations 
are likely to include some UTR variants that are causally linked to the 
phenotype, and some that are in partial linkage disequilibrium with 
nearby common variant associations.
We next explored the combined effect of rare UTR variants and 
protein-truncating variants using two different models. We observed 
27 and 157 significant associations for binary and quantitative pheno-
types, respectively (Supplementary Table 16). T en associations that 
achieved significance in this UTR plus protein-coding PheWAS were not 
significant in the protein-coding-alone collapsing PheWAS, suggesting 
that those associations were augmented by incorporating UTRs (Sup-
plementary Table 16). Furthermore, 27 suggestive (1 × 10−8  < P < 1 × 10−6 ) 
associations in the UTR plus protein-coding PheWASs did not reach 
this threshold in the protein-coding-alone collapsing PheWAS (Sup-
plementary Table 16). For instance, NWD1 is suggestively associated 
with kidney calculus (P value = 7.53 × 10−7 , OR = 1.63) in the UTR plus 
protein-coding PheWAS, but not in the protein-coding-alone or the 
UTR-alone collapsing PheWASs. This is mostly driven by rare 3′ UTR 
variants (Supplementary Table 17), although the qualifying variants are 
distributed throughout the gene. No significant common variant asso-
ciations were observed between NWD1 (±500 kb) and kidney calculus 
in the UKB WGS Consortium GWAS; however, a common synonymous 
variant, rs773852, is associated with kidney calculus in a Chinese Han 
population40 Our study demonstrates the potential of WGS in identify-
ing non-protein-coding variant to phenotype associations.
Phenotypic effects of SVs
Associations identified in the previous UKB 150,119 release22 from the 
WGS consortium were mostly replicated. The new UKB release allows 
0
5,000
10,000
15,000
1 5 10 50 100 200 400
Number of individuals (×103)
Number of genes
Platform
WGS
WES
Number of
carriers
1
25
50
100
Fig. 3 | Observed number of genes in carriers of heterozygous pLoF, P or LP 
variants in WGS and WES.  The number of autosomal genes ( y axis) with at least 
1, 25, 50 and 100 heterozygous carriers among the number of individuals (x axis) 
to the total number of 452,728 participants with both WES and WGS data.

## Page 7

698 | Nature | Vol 645 | 18 September 2025
Article
the identification of rarer SVs and assesses their impact on phenotypes. 
We present exemplary associations, anchoring on genes and variants 
that have a well-established association with phenotype.
Genes are typically affected by several SVs. Previously22, we high-
lighted an association of non-HDL cholesterol with a 14,154-bp deletion 
overlapping PCSK9, a gene encoding a proprotein convertase involved 
in the degradation of LDL receptors in the liver. In the current release, 
13 SVs overlapping coding exons in PCSK9 are found, carried by 163 
individuals, bringing the total number of PCSK9 pLoF carriers to 1,124 
The previously reported SV is the most common of the 13 variants, seen 
in 111 individuals. The carriers had (1.22 s.d.) lower levels of non-HDL 
cholesterol, with carriers of other PCSK9 deletions collectively averag-
ing 0.51 s.d. lower levels.
A 5,200-bp deletion on chr. 12: 56,451,164–56,456,364, is carried by 
15 NFE individuals and it strongly associates with cataracts (OR = 25.3, 
P value = 6.3 × 10−7 , MAF = 0.0015%). It deletes all 4 coding exons of MIP 
while preserving its 5′ UTR region and not affecting other genes. MIP 
encodes the major intrinsic protein of the lens fibre and rare delete-
rious missense, and LoF variants are linked to autosomal dominant 
cataract41,42.
The ACMG43 recommends reporting actionable genotypes in genes 
linked with diseases that are highly penetrant with established interven-
tions. We previously reported22 that 4.1% of UKB individuals carry an 
actionable SNP or indel genotype. An additional 0.60% of individuals 
carry SVs predicted to cause LoF in autosomal dominant LoF , P or LP 
genes. If confirmed44, this increases the number of individuals with an 
actional genotype by 14.8%.
ClinVar45, a database of clinically significant variants, contains 
2,256,088 records at present, but only 4,062 are SVs. Of these, 458 SVs 
presented here matched 486 (12.0%) in ClinVar. As expected, benign 
or likely benign variants have a higher frequency than P or LP variants 
(Supplementary Table 18). The large cohort and rich medical history 
allows us to assess the likely clinical impact of these variants and poten-
tially refine the ClinVar classification.
Most ClinVar-annotated pathogenic SVs are very rare (MAF < 0.01%; 
Supplementary Table 18). One example is a 52-bp deletion on chr. 
19: 12,943,750–12,943,802 in the first exon of CALR resulting in a stop 
gain. This recurrent somatic mutation46– 48 is listed as pathogenic for 
primary myelofibrosis and thrombocythaemia is carried by 47 NFE 
individuals and 1 AFR individual. It strongly associates with measures of 
platelet distribution; most strongly with platelet width, effect 2.02 s.d. 
(95% CI = 1.72–2.34, P value = 3.1 × 10−38 ). It is present in the SNP and 
indel call set, but is not found in the WES data, despite being exonic.
Although most ClinVar variants are very rare in the UKB some have a 
higher frequency in the sub-cohorts. One example is a 2,502-bp deletion 
on chr. 2: 151,645,755–151,648,057 deleting exon 55 of NEB, linked with 
nemaline myopathy and traced to a single founder mutation49; it is car-
ried by 33 individuals in the cohort, 17 of whom belong to the ASJ cohort. 
Another example is a 613-bp deletion on chr. 11 : 5,225,255–5,225,868 
removing the first 3 exons of HBB seen in 19 individuals all belonging 
to the SAS cohort. The deletion has been annotated in ClinVar to be 
clinically significant for β-thalassaemia, and we find it to be associ -
ated with a 1.96 s.d. (95% CI = 1.49–2.43, P value = 5.4 × 10−16 ) decrease 
in haemoglobin concentration.
5
10
15
20
25
1
2
3
4
5
6
7
8
9
10
Chromosome
11
12
13
14
15
16
17
18
19
20
21
22
X
Y
Binary, –log10[P]
10
20
30
40
50
60
Quantitative, –log10[P] 
5/uni2032 UTR 3/uni2032 UTR 5/uni2032 + 3/uni2032 UTR
SLC22A3
Lipoprotein A
P = 4.54 × 10–33
CBL
Plateletcrit
P = 3.23 × 10–36
ACOT13
Alkaline phosphatase
P = 5.70 × 10–58
HBB
Thalassaemia
P = 9.16 × 10–25
HBB
Mean corpuscular volume
P =  1.01 × 10–58
APOC3
HDL cholesterol
P = 6.15 × 10–43
Fig. 4 | UTR-based collapsing analysis. Miami plot of UTR-based rare-variant 
PheWAS associations for 687 binary (top) and 64 quantitative (bottom) 
phenotypes across all 6 collapsing models. Significant 5′, 3′ and 5′ and 3′ 
combined associations are represented in different colours. The top 
significant binary associations and the significant quantitative associations 
with P value < 1 × 10−30  are labelled. P values are unadjusted and are from Fisher’s 
exact two-sided tests (for binary traits) and linear regression (for quantitative 
traits).

## Page 8

Nature | Vol 645 | 18 September 2025 | 699
Discussion
The UKB WGS project offers a groundbreaking opportunity to explore 
human genetic variation and its application to disease research. The 
vast dataset generated in this study will advance our understanding of 
human genetics and substantially impact drug discovery and develop-
ment, disease risk assessment and precision medicine applications on 
a global scale. Furthermore, this work will provide essential insights 
into the contribution of rare non-coding variation to human biologi-
cal variation and will facilitate the translation of human genetics into 
therapies over the next decade.
UKB WGS identified an 18.8-fold increase in variants compared with 
the imputed array and a greater than 40-fold increase compared with 
WES. This is consistent with multiple studies that highlight the power of 
WGS versus WES for identifying coding variants5, especially consider-
ing the decreased cost of WGS over time6. In accordance with previous 
efforts14,22, this information can also be used to identify regions that 
have a lower tolerance of variation. WGS allowed us to identify more 
genes harbouring pLoF , P or LP variants in more carriers, which offers 
more opportunities for evaluating gene targets in LoF heterozygous 
carriers or even human knockouts. WGS also allowed us to find many 
clinically relevant and disease-associated SVs.
Current human genomic reference and biobank data do not fully 
reflect the diversity of human populations and are still dominated 
by European ancestries 50, thus limiting the detection of variation 
specific to non-European regions and leading to a fundamental bias 
in the understanding of the genetic basis of disease in diverse popula-
tions. In this study, we used cross-ancestry meta-analysis to confirm 
known associations and identify new ones with new indications and/
or in non-European ancestries. Even though non-NFE ancestries had 
smaller sample sizes, 82 meta-GWS associations were found signifi-
cant only in non-NFE ancestries (Supplementary Table 10), probably 
driven by selection pressure from regional-specific environment 
factors. For example, the missense causal variants of HBB and G6PD  
for sickle cell disease and anaemia, respectively, were >1,500× more 
common in AFR versus NFE, owing to their protection against severe 
malaria and the fact that 95% of malaria cases occur in Africa 51. By 
contrast, a thalassaemia-causing HBB LoF mutation (rs11549407 -A) 
and splice site variant (rs33915217 -G) were most prevalent in NFE 
and SAS. These variants are rare in AFR and have no reported pro -
tective effects against malaria or other infectious diseases endemic 
to Africa. Whereas an HBB nonsense variant was detected in WES 
(allele frequency = 0.003%) but more enriched in WGS (allele fre-
quency = 0.005%), the splice site variant was exclusively detected in 
WGS (not in WES or in imputed array genotypes), again highlighting 
the unique value of WGS.
T o understand the impact of rare variants captured by WGS on 
human disease, we present a series of examples using collapsing 
analysis including protein-coding and non-protein-coding variants. 
Our observation that WGS can boost significance for certain genetic 
associations compared to WES in a collapsing analysis PheWAS con-
text is consistent with other studies that show better coverage (and 
therefore better sensitivity to call variants) in WGS compared to WES 
for particular genes 52. The benefit of WGS for protein-coding SNVs 
and indels is modest, which is expected and consistent with previ -
ous reports 53. Defining qualifying variants in non-protein-coding 
regions remains challenging. In silico predictions of variant func -
tional effect are less accurate in non-protein-coding regions than in 
protein-coding regions. Additionally, biological effects of variation in 
non-protein-coding regions are likely to be on average more modest 
than those in protein-coding regions. Nevertheless, our observation of 
significant rare-variant associations in UTRs, and a few phenotypes for 
which adding UTRs augments protein-coding signals, demonstrates 
the great potential of using this dataset to explore disease-relevant 
rare-variant associations in neglected non-protein-coding regions. 
Next steps could include further refining the non-protein-coding 
qualifying variant definitions with additional filters, conditional 
analysis to test for independence of non-protein-coding signals, 
expanding to other phenotypes, and expanding to other classes of 
non-protein-coding regions. In the UKB, additional data modalities 
provide a valuable opportunity to discriminate functionally impor-
tant variants and therefore refine qualifying variant criteria. For 
example, a recent study using Olink plasma proteomics data in the 
UKB boosts signals by combining protein quantitative trait loci with 
protein-truncating variants in collapsing analyses 36.
We have described and characterized this large WGS-based genetic 
study and provided examples showing that combining WGS data with 
the rich phenotypic data in the UKB gives new insights into the complex 
relationship between human variation and sequence variation. This 
resource not only can facilitate improved imputation performance for 
rare variants in individuals across five different ancestries22,54, but also 
will be useful for describing variation in complex regions, such as HLA, 
KIR and red blood cell antigen systems, and serve as a gold standard for 
future population-scale studies. We are confident that leveraging the 
combined expertise of scientists worldwide will lead to new insights 
that will meaningfully affect our understanding of human disease biol-
ogy and thereby advance the search for safe and effective medicines.
Online content
Any methods, additional references, Nature Portfolio reporting summa-
ries, source data, extended data, supplementary information, acknowl-
edgements, peer review information; details of author contributions 
and competing interests; and statements of data and code availability 
are available at https://doi.org/10.1038/s41586-025-09272-9.
1. Bycroft, C. et al. The UK Biobank resource with deep phenotyping and genomic data. 
Nature 562, 203–209 (2018).
2. Szustakowski, J. D. et al. Advancing human genetics research and drug discovery through 
exome sequencing of the UK Biobank. Nat. Genet. 53, 942–948 (2021).
3. Van Hout, C. V. et al. Exome sequencing and characterization of 49,960 individuals in the 
UK Biobank. Nature 586, 749–756 (2020).
4. Miller, K. L. et al. Multimodal population brain imaging in the UK Biobank prospective 
epidemiological study. Nat. Neurosci. 19, 1523–1536 (2016).
5. Sun, B. B. et al. Plasma proteomic associations with genetics and health in the UK 
Biobank. Nature 622, 329–338 (2023).
6. Julkunen, H. et al. Atlas of plasma NMR biomarkers for health and disease in 118,461 
individuals from the UK Biobank. Nat. Commun. 14, 604 (2023).
7. Backman, J. D. et al. Exome sequencing and analysis of 454,787 UK Biobank participants. 
Nature 599, 628–634 (2021).
8. Smedley, D. et al. 100,000 Genomes pilot on rare-disease diagnosis in health care — 
preliminary report. N. Engl. J. Med. 385, 1868–1880 (2021).
9. Selvaraj, M. S. et al. Whole genome sequence analysis of blood lipid levels in >66,000 
individuals. Nat. Commun. 13, 5995 (2022).
10. Hawkes, G. et al. Whole genome association testing in 333,100 individuals across three 
biobanks identifies rare non-coding single variant and genomic aggregate associations 
with height. Nat. Commun. 15, 8549 (2024).
11. Carss, K. J. et al. Using human genetics to improve safety assessment of therapeutics. 
Nat. Rev. Drug Discov. 22, 145–162 (2022).
12. Nelson, M. R. et al. The support of human genetic evidence for approved drug 
indications. Nat. Genet. 47, 856–860 (2015).
13. Vitsios, D., Dhindsa, R. S., Middleton, L., Gussow, A. B. & Petrovski, S. Prioritizing 
non-coding regions based on human genomic constraint and sequence context with 
deep learning. Nat. Commun. 12, 1504 (2021).
14. Chen, S. et al. A genome-wide mutational constraint map quantified from variation in 
76,156 human genomes. Nature 625, 92–100 (2024).
15. Chen, S. et al. A genomic mutational constraint map using variation in 76,156 human 
genomes. Nature 625, 92–100 (2023).
16. Karczewski, K. J. et al. The mutational constraint spectrum quantified from variation in 
141,456 humans. Nature 581, 434–443 (2020).
17. Auton, A. et al. A global reference for human genetic variation. Nature 526, 68–74  
(2015).
18. Jun, G. et al. Structural variation across 138,134 samples in the TOPMed consortium. 
Preprint at bioRxiv https://doi.org/10.1101/2023.01.25.525428 (2023).
19. Bergström, A. et al. Insights into human genetic variation and population history from 929 
diverse genomes. Science 367, eaay5012 (2020).
20. Moore, J. E. et al. Expanded encyclopaedias of DNA elements in the human and mouse 
genomes. Nature 583, 699–710 (2020).
21. Wang, Q. et al. Rare variant contribution to human disease in 281,104 UK Biobank exomes. 
Nature 597, 527–532 (2021).
22. Halldorsson, B. V. et al. The sequences of 150,119 genomes in the UK Biobank. Nature 607, 
732–740 (2022).

## Page 9

700 | Nature | Vol 645 | 18 September 2025
Article
23. Beyter, D. et al. Long-read sequencing of 3,622 Icelanders provides insight into the role of 
structural variants in human diseases and other traits. Nat. Genet. 53, 779–786 (2021).
24. Eggertsson, H. P. et al. GraphTyper2 enables population-scale genotyping of structural 
variation using pangenome graphs. Nat. Commun. 10, 5402 (2019).
25. Collins, R. L. et al. A structural variation reference for medical and population genetics. 
Nature 581, 444–451 (2020).
26. Chen, X. et al. Manta: rapid detection of structural variants and indels for germline and 
cancer sequencing applications. Bioinformatics 32, 1220–1222 (2016).
27. Sudlow, C. et al. UK Biobank: an open access resource for identifying the causes of a wide 
range of complex diseases of middle and old age. PLoS Med. 12, e1001779 (2015).
28. Brémond-Gignac D. et al. Identification of dominant FOXE3 and PAX6 mutations in 
patients with congenital cataract and aniridia. Mol. Vis. 22, 1705–1711 (2010).
29. Choquet, H. et al. A large multiethnic GWAS meta-analysis of cataract identifies new risk 
loci and sex-specific effects. Nat. Commun. 12, 3595 (2021).
30. Buniello, A. et al. Open Targets Platform: facilitating therapeutic hypotheses building in 
drug discovery. Nucleic Acids Res. 53, D1467–D1475 (2025).
31. Band, G. et al. Malaria protection due to sickle haemoglobin depends on parasite 
genotype. Nature 602, 106–111 (2021).
32. Hu, Y. et al. Whole-genome sequencing association analysis of quantitative red blood cell 
phenotypes: the NHLBI TOPMed program. Am. J. Hum. Genet. 108, 874–893 (2021).
33. Miller, D. T. et al. ACMG SF v3.2 list for reporting of secondary findings in clinical exome 
and genome sequencing: a policy statement of the American College of Medical 
Genetics and Genomics (ACMG). Genet. Med. 25, 100866 (2023).
34. Petrovski, S. et al. An exome sequencing study to assess the role of rare genetic variation 
in pulmonary fibrosis. Am. J. Respir. Crit. Care Med. 196, 82–93 (2017).
35. Povysil, G. et al. Rare-variant collapsing analyses for complex traits: guidelines and 
applications. Nat. Rev. Genet. 20, 747–759 (2019).
36. Dhindsa, R. S. et al. Rare variant associations with plasma protein levels in the UK Biobank. 
Nature 622, 339–347 (2023).
37. Rentzsch, P., Witten, D., Cooper, G. M., Shendure, J. & Kircher, M. CADD: predicting  
the deleteriousness of variants throughout the human genome. Nucleic Acids Res. 47, 
D886–D894 (2019).
38. Ochoa, D. et al. The next-generation Open Targets Platform: reimagined, redesigned, 
rebuilt. Nucleic Acids Res. 51, D1353–D1359 (2023).
39. Sollis, E. et al. The NHGRI-EBI GWAS Catalog: knowledgebase and deposition resource. 
Nucleic Acids Res. 51, D977–D985 (2023).
40. Li, Y., Lu, X., Yu, Z., Wang, H. & Gao, B. Meta-data analysis of kidney stone disease 
highlights ATP1A1 involvement in renal crystal formation. Redox Biol. 61, 102648  
(2023).
41. Shiels, A. & Bassnett, S. Mutations in the founder of the MIP gene family underlie cataract 
development in the mouse. Nat. Genet. 12, 212–215 (1996).
42. Gu, F. et al. A novel mutation in major intrinsic protein of the lens gene (MIP) underlies 
autosomal dominant cataract in a Chinese family. Mol. Vis. 13, 1651–1656 (2007).
43. Miller, D. T. et al. ACMG SF v3.0 list for reporting of secondary findings in clinical exome 
and genome sequencing: a policy statement of the American College of Medical 
Genetics and Genomics (ACMG). Genet. Med. 23, 1381–1390 (2021).
44. Jensson, B. O. et al. Actionable genotypes and their association with life span in Iceland. 
N. Engl. J. Med. 389, 1741–1752 (2023).
45. Landrum, M. J. et al. ClinVar: public archive of interpretations of clinically relevant 
variants. Nucleic Acids Res. 44, D862–D868 (2016).
46. Klampfl, T. et al. Somatic mutations of calreticulin in myeloproliferative neoplasms.  
N. Engl. J. Med. 369, 2379–2390 (2013).
47. Maier, C. L. et al. Development and validation of CALR mutation testing for clinical 
diagnosis. Am. J. Clin. Pathol. 144, 738–745 (2015).
48. Seghatoleslami, M. et al. Coexistence of p190 BCR/ABL transcript and CALR 52-bp 
deletion in chronic myeloid leukemia blast crisis: a case report. Mediterr. J. Hematol. 
Infect. Dis. 8, e2016002 (2016).
49. Lehtokari, V. L. et al. The exon 55 deletion in the nebulin gene - one single founder 
mutation with world-wide occurrence. Neuromuscul. Disord. 19, 179 (2009).
50. Fatumo, S. et al. A roadmap to increase diversity in genomic studies. Nat. Med. 28,  
243–250 (2022).
51. Thiam, F. et al. G6PD and HBB polymorphisms in the Senegalese population: prevalence, 
correlation with clinical malaria. PeerJ 10, e13487 (2022).
52. Lelieveld, S. H., Spielmann, M., Mundlos, S., Veltman, J. A. & Gilissen, C. Comparison of 
exome and genome sequencing technologies for the complete capture of protein- 
coding regions. Hum. Mutat. 36, 815–822 (2015).
53. Gaynor, S. M. et al. Yield of genetic association signals from genomes, exomes and 
imputation in the UK Biobank. Nat. Genet. 56, 2345–2351 (2024).
54. Rubinacci, S., Hofmeister, R. J., Sousa da Mota, B. & Delaneau, O. Imputation of low- 
coverage sequencing data from 150,119 UK Biobank genomes. Nat. Genet. 55, 1088–1090 
(2023).
Publisher’s note Springer Nature remains neutral with regard to jurisdictional claims in 
published maps and institutional affiliations.
Open Access This article is licensed under a Creative Commons Attribution 
4.0 International License, which permits use, sharing, adaptation, distribution 
and reproduction in any medium or format, as long as you give appropriate 
credit to the original author(s) and the source, provide a link to the Creative Commons licence, 
and indicate if changes were made. The images or other third party material in this article are 
included in the article’s Creative Commons licence, unless indicated otherwise in a credit line 
to the material. If material is not included in the article’s Creative Commons licence and your 
intended use is not permitted by statutory regulation or exceeds the permitted use, you will 
need to obtain permission directly from the copyright holder. To view a copy of this licence, 
visit http://creativecommons.org/licenses/by/4.0/.
© The Author(s) 2025, corrected publication 2025
The UK Biobank Whole-Genome Sequencing Consortium
Manuscript Writing Group
Keren Carss1, Bjarni V . Halldorsson2,3 ✉, Liping Hou4, Jimmy Liu5, Eleanor Wheeler1, 
Yancy Lo5, Kousik Kundu1, Zhuoyi Huang6, Ben Lacey7, Ryan S. Dhindsa8, Diana Rajan9, 
Jelena Randjelovic10, Neil Marriott9, Carol E. Scott9, Ahmet Sinan Yavuz10, Ian Johnston9, 
Trevor Howe11, Mary Helen Black4,27, Kari Stefansson2,12, Robert Scott13, Slavé Petrovski1 ✉, 
Shuwei Li4 ✉ & Adrian Cortes14 ✉
AstraZeneca
Keren Carss1, Eleanor Wheeler1, Kousik Kundu1, Fengyuan Hu1, Quanli Wang8, 
Oliver S. Burren1, Ryan S. Dhindsa8, Sri V . V . Deevi1, Carolina Haefliger1, Kieren Lythgow1, 
Peter H. Maccallum1,15, Karyn Mégy1, Jonathan Mitchell1, Sean O’Dell1, Amanda O’Neill1, 
Katherine R. Smith1, Haeyam Taiy1, Menelas Pangalos16, Ruth March17, Sebastian Wasilewski1 
& Slavé Petrovski1
Amgen deCode genetics
Bjarni V . Halldorsson2,3, Hannes P . Eggertsson2, Kristjan H. S. Moore2, Hannes Hauswedell2, 
Ogmundur Eiriksson2, Aron Skaftason2, Nokkvi Gislason2, Svanhvit Sigurjonsdottir2, 
Magnus O. Ulfarsson2,18, Gunnar Palsson2, Marteinn T . Hardarson2,3, Asmundur Oddsson2, 
Brynjar O. Jensson2, Snaedis Kristmundsdottir2, Brynja D. Sigurpalsdottir2,3, 
Olafur A. Stefansson2, Doruk Beyter2, Guillaume Holley2, Vinicius Tragante2, 
Arnaldur Gylfason2, Pall I. Olason2, Florian Zink2, Margret Asgeirsdottir2, 
Sverrir T . Sverrisson2, Brynjar Sigurdsson2, Sigurjon A. Gudjonsson2, Gunnar T . Sigurdsson2, 
Gisli H. Halldorsson2, Gardar Sveinbjornsson2, Unnur Styrkarsdottir2, 
Droplaug N. Magnusdottir2, Steinunn Snorradottir2, Kari Kristinsson2, Emilia Sobech2, 
Gudmar Thorleifsson2, Frosti Jonsson2, Pall Melsted2,18, Ingileif Jonsdottir2,12, 
Thorunn Rafnar2, Hilma Holm2, Hreinn Stefansson2, Jona Saemundsdottir2, 
Daniel F. Gudbjartsson2,18, Olafur T . Magnusson2, Gisli Masson2, Unnur Thorsteinsdottir2,12, 
Agnar Helgason2,19, Hakon Jonsson2, Patrick Sulem2 & Kari Stefansson2,12
GSK
Jimmy Liu5, Yancy Lo5, Jatin Sandhuria20, Tom G. Richardson13, Laurence Howe13, 
Chloe Robins5, Dongjing Liu5, Patrick Albers14, Mariana Pereira13, Daniel Seaton13, 
Yury Aulchenko13, John Whittaker13,28, Manolis Dermitzakis13, Toby Johnson13, 
Jonathan Davitte5, Erik Ingelsson5, Robert Scott13 & Adrian Cortes14
Johnson & Johnson
Liping Hou4, Julio Molineros4, Yanfei Zhang4, Alexander H. Li4, Evan H. Baugh4, 
Elisabeth Mlynarski4, Abolfazl Doostparast Torshizi4, Gamal Abdel-Azim4, Brian Mautz4, 
Karen Y . He4, Jingyue Xi4, Shirley Nieves-Rodriguez4, Asif Khan4, Songjun Xu4, Xingjun Liu4, 
Brice Sarver4,29, Dongnhu Truong4,27, Mohamed-Ramzi Temanni4, Christopher D. Whelan21, 
Letizia Goretti22,30, Najat Khan23,31, Belen Fraile23, Tommaso Mansi4, Guna Rajagopal24,32, 
Mary Helen Black4,27, Trevor Howe11 & Shuwei Li4
Sanger (Velsera Seven Bridges)
Shaheen Akhtar9, Siobhan Austin-Guest9, Robert Barber9, Daniel Barrett9, 
Tristram Bellerby9, Adrian Clarke9, Richard Clark9, Maria Coppola9, Linda Cornwell9, 
Abby Crackett9, Joseph Dawson9, Callum Day9, Alexander Dove9, Jillian Durham9, 
Robert Fairweather9, Marcella Ferrero9, Michael Fenton9, Howerd Fordham9, 
Audrey Fraser9, Paul Heath9, Emily Heron9, Gary Hornett9, Lena Hughes-Hallett9, 
David K. Jackson9, Alexander Jakubowski Smith9, Adam Laverack9, Katharine Law9, 
Steven R. Leonard9, Kevin Lewis9, Jennifer Liddle9, Alice Lindsell9, Sally Linsdell9, 
Jamie Lovell9, James Mack9, Henry Mallalieu9, Irfaan Mamun9, Neil Marriott9, Ana Monteiro9, 
Leanne Morrow9, Barbora Pardubska9, Alexandru Popov9, Carol E. Scott9, Lisa Sloper9, 
Jan Squares9, Ian Still9, Oprah Taylor9, Sam Taylor9, Jaime M. Tovar Corona9, Elliott Trigg9, 
Valerie Vancollie9, Paul Voak9, Danni Weldon9, Alan Wells9, Eloise Wells9, Mia Williams9, 
Sean Wright9, Ahmet Sinan Yavuz10, Jelena Randjelovic10, Nevena Miletic10,  
Lea Lenhardt Ackovic10, Marijeta Slavkovic-Ilic10, Mladen Lazarevic10, Diana Rajan9, 
Louise Aigrain9, Nicholas Redshaw9, Michael Quail9, Lesley Shirley9, Scott Thurston9, 
Peter Ellis9, Laura Grout9, Natalie Smerdon9, Emma Gray9, Richard Rance9, 
Cordelia Langford9 & Ian Johnston9
UK Biobank
Rory Collins7, Mark Effingham7, Naomi Allen7, Jonathan Sellors7, Ben Lacey7, Simon Sheard7, 
Mahesh Pancholi7, Caroline Clark7, Lucy Burkitt-Gray7, Samantha Welsh7, Daniel Fry7, 
Rachel Watson7, Lauren Carson7 & Alan Young7
Illumina
Rami Mehio25, Zhuoyi Huang6 & Ole Schulz-Trieglaff26
1Centre for Genomics Research, Discovery Sciences, BioPharmaceuticals R&D, AstraZeneca, 
Cambridge, UK. 2Amgen deCODE genetics, Reykjavik, Iceland. 3School of Technology, 
Reykjavik University, Reykjavik, Iceland. 4AI/ML, Data Science & Digital Health, Janssen 
Research & Development, Spring House, PA, USA. 5Human Genetics & Genomics, GSK, 
Collegeville, PA, USA. 6Population Genetics, Illumina, San Diego, CA, USA. 7UK Biobank, 
Stockport, UK. 8Centre for Genomics Research, Discovery Sciences, BioPharmaceuticals 
R&D, AstraZeneca, Waltham, MA, USA. 9Wellcome Sanger Institue, Hinxton, UK. 10Velsera, 
Charlestown, MA, USA. 11External Innovation, Data Science & Digital Health, Janssen 
Research & Development, London, UK. 12Faculty of Medicine, School of Health Sciences, 
University of Iceland, Reykjavik, Iceland. 13Human Genetics & Genomics, GSK, Stevenage, 
UK. 14Human Genetics & Genomics, GSK, Heidelberg, Germany. 15ELIXIR, Hinxton, UK. 
16BioPharmaceuticals R&D, AstraZeneca, Cambridge, UK. 17Precision Medicine & Biosamples, 
Oncology R&D, AstraZeneca, Cambridge, UK. 18School of Engineering and Natural Sciences,

## Page 10

Nature | Vol 645 | 18 September 2025 | 701
University of Iceland, Reykjavik, Iceland. 19Department of Anthropology, University of 
Iceland, Reykjavik, Iceland. 20R&D Data Science & Data Engineering, Collegeville, PA, USA. 
21DS NS, Data Science & Digital Health, Janssen Research & Development, Boston, MA,  
USA. 22External Innovation, Discovery, Product Development & Supply, Janssen Research  
& Development, Beerse, Belgium. 23Data Science & Digital Health, Janssen Research & 
Development, Spring House, PA, USA. 24Computational Science, Discovery, Product 
Development & Supply, Janssen Research & Development, Spring House, PA, USA. 
25Software Informatics, Illumina, San Diego, CA, USA. 26Population Genetics, Illumina, 
Cambridge, UK. 27Present address: Foresite Labs, Boston, MA, USA. 28Present address: MRC 
Biostatistics Unit, University of Cambridge, Cambridge, UK. 29Present address: ZS Discovery, 
Evanston, IL, USA. 30Present address: Alia Therapeutics SRL, Milano, Italy. 31Present address: 
Recursion, Salt Lake City, UT, USA. 32Present address: Samsara BioCapital, Palo Alto, CA, 
USA. ✉e-mail: bjarnih@decode.is; slav.petrovski@astrazeneca.com; sli101@its.jnj.com; 
adrian.s.cortes@gsk.com

## Page 11

Article
Reporting summary
Further information on research design is available in the Nature Port-
folio Reporting Summary linked to this article.
Data availability
WGS data are available via the UKB research analysis platform (https://
ukbiobank.dnanexus.com/landing), which is open to researchers 
from academic, charity, government and commercial organiza -
tions with an approved UKB project (https://www.ukbiobank.ac.uk/
enable-your-research/apply-for-access). The Allele Frequency 
Browser is available at https://afb.ukbiobank.ac.uk/. Single-variant 
analysis results are available through the GWAS Catalog (study acces-
sion numbers are available in Supplementary Table 19). Rare-variant 
collapsing analysis association statistics are available through the 
AstraZeneca Centre for Genomics Research PheWAS Portal (http://
azphewas.com/). SV association data are available at https://www.
decode.com/summarydata/. All association summary statistics 
are made available for general research use and available at the 
time of access without access request. Human reference genome 
data GRCh38 are available at http://ftp.1000genomes.ebi.ac.uk/
vol1/ftp/technical/reference/GRCh38_reference_genome/. Genome 
in a Bottle WGS samples are available at https://ftp-trace.ncbi.nlm.
nih.gov/ReferenceSamples/giab/data/ and ENSEMBL annotation 
data at https://m.ensembl.org/info/data/mysql.html, versions 92  
and 101.
Acknowledgements This research has been conducted using the UKB resource (application 
no. 52293) and with the support of Wellcome (grant numbers 218880/Z/19/Z to Amgen, 218723/ 
Z/19/Z to AstraZeneca, 218789/Z/19/Z to GSK, 219414/Z/19/Z to Janssen and 219603/Z/19/Z to 
UKB), UK Research and Innovation (Innovate UK grant numbers 105637 to Amgen, 105635 to 
AstraZeneca, 105634 to GSK and 105636 to Janssen) and a Medical Research Council award 
for the Vanguard programme (grant number MC_PC_17223). We thank the laboratory and wider 
support teams at UKB for contributions; all 500,000 UKB participants; S. Mehtalia and the 
Illumina DRAGEN team for technical support with DRAGEN data processing and aggregate 
calling; J. Jacob for the design of the DRAGEN data processing pipeline; and F. Middleton, 
R. Wenier and B. Smalley for technical leadership.
Author contributions Study conceptualization, project coordination and consortium leadership: 
A. Cortes, A.H., B.F., B.V.H., C.C., C.D.W., C.H., C.L., D.F., D.F.G., F.J., G.M., G.R., I. Johnston, 
J. Sellors, J.W., K.S., L.B.-G., L. Carson, L.G., M.E., M.H.B., M.P., N.A., N.K., O.T.M., P.S., R. Collins, 
R. March, R.S., S. Li, S.P., S. Sheard, S. Wasilewski, T.H., T.M. and U.T. DNA sequencing and sample 
preparation: A. Clarke, A. Crackett, A.D., A.F., A.J.S., A. Laverack, A. Lindsell, A.M., A.P., A.W., 
B.P., C.D., C.L., D. Barrett, D.F., D.N.M., D.W., E.G., E.S., E.T., E. Wells, G. Hornett, H.F., H.M., 
I. Johnston, I.M., I.S., J. Dawson, J. Durham, J. Liddle, J. Mack, J. Saemundsdottir, J. Squares, 
K. Kristinsson, K. Law, L. Cornwell, L.G., L.H.-H., L.M., L. Shirley, M.C., M. Fenton, M. Ferrero, 
M.W., N. Marriott, N.S., O.T., O.T.M., P.H., P.V., R. Clark, R.F., R.R., R.W., S.A., S.A.-G., S. Linsdell, 
S. Snorradottir, S. Taylor, S. Welsh, S. Wright, R.B., T.B. and V.V. Design and implementation of 
statistical analyses and data interpretation: A. Cortes, A.O., B.D.S., B.O.J., B.V.H., D. Beyter, 
E. Wheeler, F.H., G. Holley, G.P., G.S., G.T., H. Holm, H.J., H.P.E., H.S., I. Jonsdottir, J. Liu, J. Mitchell, 
J. Molineros, K.C., K.H.S.M., K. Kundu, K.R.S., L. Hou, M.T.H., O.A.S., O.E., O.S.B., O.S.T., P.M., 
Q.W., R. Mehio, R.S.D., S.L., S.P., T.R., V.T., Y.L. and Z.H. Data processing: A. Cortes, A.D.T., A.G., 
A.K., A.H.L., A.O’N., A.S.Y., A.Y., B.M., B. Sarver, B. Sigurdsson, B.V.H., C.C., C.E.S., D.K.J., D.T., 
E.H.B., E.M., F.H., F.Z., G.A.-A., G.M., G.T.S., H. Hauswedell, H.P.E., H.T., J. Davitte, J. Dawson, 
J. Liu, J. Lovell, J. Molineros, J.M.T.C., J.R., J. Sandhuria, J.X., K. Lewis, K. Lythgow, K.M., K.Y.H., 
L.B.-G., L. Hou, L.L.A., M.A., M.L., M.P., M.-R.T., M.S.-I., M.T., N. Miletic, O.S.-T., P.I.O., P.M., Q.W., 
R. Mehio, S.A.G., S.K., S.N.-R., S.O’D., S.R.L., S.T.S., S.X., S.V.V.D., T.G.R., X.L., Y.L., Y.Z. and Z.H. 
Figure preparation: A. Cortes, E. Wheeler, J. Liu, J. Molineros, K.H.S.M., K. Kundu, L. Hou, M.T.H., 
S.L., Y.L., Y.Z. and Z.H. Manuscript writing: A. Cortes, A.S.Y., B.L., B.V.H., C.E.S., D.K.J., D.R., 
E. Wheeler, I. Johnston, J. Liu, J.R., K.C., K. Kundu, K.S., M.H.B., N. Miletic, R.S., R.S.D., S.L., S.P., 
T.H., Y.L. and Z.H. All of the authors reviewed the manuscript.
Competing interests K.C., E. Wheeler, K. Kundu, F.H., Q.W., O.S.B., R.S.D., S.V.V.D., C.H., K. Lythgow, 
P.H.M., K.M., J. Mitchell, S.O., A.O’N., K.R.S., H.T., M.P., R.M., S. Wasilewski and S.P. are or have 
been employees or contractors of AstraZeneca during the time of this research and may own 
stock or stock options. J. Liu, Y.L., J. Sandhuria, T.G.R., L. Howe, C.R., D.L., P.A., M.P., D.S., Y.A., 
J.W., M.D., T.J., J. Davitte, E.I., R.S. and A. Cortes are or have been employees of GSK during the 
time of this research and may own stock or stock options. B.V.H., H.P.E., K.H.S.M., H. Hauswedell, 
O.E., A.S., N.G., S. Snorradottir, M.O.U., G.P., M.T.H., A.O., B.O.J., S.K., B.D.S., O.A.S., D. Beyter, 
G. Holley, V.T., A.G., P.I.O., F.Z., M.A., S.T.S., B. Sigurdsson, S.A.G., G.T.S., G.H.H., G.S., U.S., D.N.M., 
S.S., K. Kristinsson, E.S., G.T., F.J., P.M., I.J., T.R., H. Holm, H.S., J.S., D.F.G., O.T.M., G.M., U.T., A.H., 
H.J., P.S. and K.S. are or have been employees of Amgen deCODE genetics and may own stock 
or stock options. L. Hou, J. Molineros, Y.Z., A.H.L., E.H.B., E.M., A.D.T., G.A.-A., B.M., K.Y.H., J.X., 
S.N., A.K., S.X., B.F., T.M., T.H. and S.L. are employees and/or stockholders of Janssen Research 
& Development. R.M., Z.H. and O.S.-T. are employees and/or stockholders of Illumina. The other 
authors declare no competing interests.
Additional information
Supplementary information The online version contains supplementary material available at 
https://doi.org/10.1038/s41586-025-09272-9.
Correspondence and requests for materials should be addressed to Bjarni V. Halldorsson, 
Slavé Petrovski, Shuwei Li or Adrian Cortes.
Peer review information Nature thanks Yukinori Okada and the other, anonymous, reviewer(s) 
for their contribution to the peer review of this work.
Reprints and permissions information is available at http://www.nature.com/reprints.

## Page 12

Extended Data Fig. 1 | Graphical summary: framework followed in this  
UK Biobank study. Participant’s sample were collected from UK Biobank  
and underwent whole genome sequencing as described in the Supplementary 
Information. Sequencing data was analyzed with two distinct bioinformatic 
pipelines generating datasets GraphTyper and DRAGEN, both datasets, and  
the followed by variant calling of SNPs, indels, and structural variants (SV). 
Participants were identified to one of five ancestry groups for association 
analysis of genetic variants for a series of disease endpoints and quantitative 
traits. Cross-ancestry meta-analysis was then performed. The UK Biobank logo 
is reproduced with permission.

## Page 13

Article
Extended Data Fig. 2 | Effect of sample size on variant number. Number  
of variants in UK Biobank DRAGEN aggregated variant dataset (release 2 PASS 
variants) in different allele frequency ranges as the number of samples increase 
from 1000 to 490,541 (based on random downsampling). Variant alleles  
are collected from all autosomes, sex chromosomes, mitochondria, and  
ALT contigs.

## Page 14

Extended Data Fig. 3 | Regional plot for HBB-HBE1 locus associated with 
Hemolytic anemias (ICD10: D55-59) and Thalassaemia (ICD10: D56) in NFE, 
AFR, SAS populations. NFE: non-Finnish European; AFR: African; SAS: South 
Asian; EAS: East Asian. GWAS for D56 was not conducted in the AFR population 
due to a sample size of fewer than 200 cases; therefore, no locuszoom plot is 
available for D56 in AFR. rs11549407  (no LD estimation for this rare variant) 
MAF: 0.005% in NFE, 0 in SAS, 0.003% in AFR; rs33915217  MAF: 0.00008% in 
NFE, 0.41% in SAS, 0.004% in AFR; rs334: 0.004% in NFE, 0.089% in SAS, 6.26%  
in AFR. P-values are uncorrected and are from two-sided tests performed with 
approximate Firth logistic regression.

## Page 15

Article
Extended Data Fig. 4 | The change in Phred scores (−10*log10[p-values]) 
between the WGS and WES analyses for 12,963,003 binary genotype- 
phenotype associations (filled circle) and 1,167,322 quantitative 
associations (empty circle) stratified by chapter.  For gene–phenotype 
associations that appear in multiple collapsing models, we display only those 
with the lowest P value within each dataset. The green circles indicate 
associations that were not significant in the WES analysis but were significant 
in the WGS analysis. The orange dots represent associations that were originally 
significant in the WES analysis but became not significant in the WGS analysis. 
The y axis is capped at ΔPhred = 60 (and −60), equivalent to a P value change of 
0.000001.

## Page 16

1 nature portfolio  |  reporting summaryApril 2023
Slave Petrovski 
Adrian Cortes
Bjarni Halldorsson
Shuwei Li
Corresponding author(s):
Last updated by author(s): May 21, 2024
Reporting Summary
Nature Portfolio wishes to improve the reproducibility of the work that we publish. This form provides structure for consistency and transparency 
in reporting. For further information on Nature Portfolio policies, see our Editorial Policies and the Editorial Policy Checklist.
Statistics
For all statistical analyses, confirm that the following items are present in the figure legend, table legend, main text, or Methods section.
n/a Confirmed
The exact sample size (n) for each experimental group/condition, given as a discrete number and unit of measurement
A statement on whether measurements were taken from distinct samples or whether the same sample was measured repeatedly
The statistical test(s) used AND whether they are one- or two-sided 
Only common tests should be described solely by name; describe more complex techniques in the Methods section.
A description of all covariates tested
A description of any assumptions or corrections, such as tests of normality and adjustment for multiple comparisons
A full description of the statistical parameters including central tendency (e.g. means) or other basic estimates (e.g. regression coefficient) 
AND variation (e.g. standard deviation) or associated estimates of uncertainty (e.g. confidence intervals)
For null hypothesis testing, the test statistic (e.g. F, t, r) with confidence intervals, effect sizes, degrees of freedom and P value noted 
Give P values as exact values whenever suitable.
For Bayesian analysis, information on the choice of priors and Markov chain Monte Carlo settings
For hierarchical and complex designs, identification of the appropriate level for tests and full reporting of outcomes
Estimates of effect sizes (e.g. Cohen's d, Pearson's r), indicating how they were calculated
Our web collection on statistics for biologists contains articles on many of the points above.
Software and code
Policy information about availability of computer code
Data collection
Data analysis
No software was used for data collection. Software used to generate the data from sequencing reads is described elsewhere in this 
manuscript.
| tool                        | | version
|------------------+-------------------| 
| bambi            | 0.14.0            | 
| bamseqchecksum   | v2.0.79           | 
| BamQC            | v1.0.0            | 
| bcl2fastq        | v2.20.0.422       | 
| biobambam        | v2.0.79           | 
| bgzip | 1.9 | 
| BOLT-LMM         |               v2.4.1    | 
| bwa mem          | v0.7.17           | 
| CADD             | v1.4              | 
| ClinVar          | version 20231007  | 
| Dipcall          | v0.1              | 
| DRAGEN           | v3.7.8            | 
| Ensembl Build    | 38.92             | 
| FastQC           | 0.11.5            | 
| GATK             | v4.0.12           |

## Page 17

2 nature portfolio  |  reporting summaryApril 2023
| gnomAD           | v3.1              | 
| GraphTyper       | v2.7.5            | 
| Manta            | 1.4.0             | 
| minimap2         | v2.10             | 
| MTR              | N/A | 
| Picard           | 2.18.26           | 
| Plink2        | v20240318 
| R | v3.6.0            | 
| REGENIE          | v3.2.5            | 
| REVEL            | N/A | 
| RTG Tools        | v3.8.4            | 
| Samblaster       | v0.1.24           | 
| samtools         | 1.9               | 
| SnpEff           | v4.3              | 
| svimmer          | v0.1              | 
|
| tabix             v0.2.6
| | vcftools         |v4.2 | 
| VEP              | release 101, hg38 | 
| VerifyBamID      | v1.1.3            | 
For manuscripts utilizing custom algorithms or software that are central to the research but not yet described in published literature, software must be made available to editors and 
reviewers. We strongly encourage code deposition in a community repository (e.g. GitHub). See the Nature Portfolio guidelines for submitting code & software for further information.
Data
Policy information about availability of data
All manuscripts must include a data availability statement. This statement should provide the following information, where applicable: 
- Accession codes, unique identifiers, or web links for publicly available datasets 
- A description of any restrictions on data availability 
- For clinical datasets or third party data, please ensure that the statement adheres to our policy
WGS data is accessed via the UK Biobank research analysis platform (RAP;  https://ukbiobank.dnanexus.com/landing), which is open to researchers from academic, 
charity, government and commercial organizations with an approved UKB projectn (https://www.ukbiobank.ac.uk/enable-your-research/apply-for-access). Allele 
frequency browser is available at https://afb.ukbiobank.ac.uk/. Single-variant analysis results are available through the GWAS Catalogue (study accession numbers 
available in Suppl. Table 19). Rare variant collapsing analysis association statistics are available through the AstraZeneca Centre for Genomics Research (CGR) 
PheWAS Portal (http://azphewas.com/). SV association data is available at https://www.decode.com/summarydata/. Summary statistics are made available for 
general research use and available at the time of access without access request. Human reference genome GRCh38, http://ftp.1000genomes.ebi.ac.uk/vol1/ftp/
technical/reference/GRCh38_reference_genome/. GIAB WGS samples https://ftp-trace.ncbi.nlm.nih.gov/ReferenceSamples/giab/data/ ENSEMBL https://
m.ensembl.org/info/data/mysql.html , versions 92 and 101.
Research involving human participants, their data, or biological material
Policy information about studies with human participants or human data. See also policy information about sex, gender (identity/presentation),
and sexual orientation and race, ethnicity and racism.
Reporting on sex and gender Biological sex was determined from the genetic data. Association analyses were performed with all individuals and sex status 
used as a covariate. No individual-level data is shown. No gender-based analyses were performed or data presented.
Reporting on race, ethnicity, or 
other socially relevant 
groupings
Genetic data was agregated across five ancestry groups defined with the genetic data. The analysis performed to derive such 
labels is described in Methods. Association analysis were performed per ancestry group and population stratification within 
group was controlled with principal components covariates. 
Population characteristics In association analysis we controlled for age and biological sex. Age was determined at baseline when individuals attended 
the first assessment in UK Boiobank. For controlling for population structure we used principal components as covariates 
derived from the genenotype information.
Recruitment No recruitment was performed for this study. The recruitment in UK Biobank is described elsewhere and we reference such 
studies.
Ethics oversight The UKB phenotype and genotype data were collected following an informed consent obtained from all participants. The 
North West Research Ethics Committee reviewed and approved UKB’s scientific protocol and operational procedures (REC 
Reference Number: 06/MRE08/65). Data for this study was obtained and research conducted under the UKB applications 
license numbers 24898 and 68574.  
Note that full information on the approval of the study protocol must also be provided in the manuscript.
Field-specific reporting
Please select the one below that is the best fit for your research. If you are not sure, read the appropriate sections before making your selection.
Life sciences Behavioural & social sciences  Ecological, evolutionary & environmental sciences

## Page 18

3 nature portfolio  |  reporting summaryApril 2023
For a reference copy of the document with all sections, see nature.com/documents/nr-reporting-summary-flat.pdf
Life sciences study design
All studies must disclose on these points even when the disclosure is negative.
Sample size
Data exclusions
Replication
Randomization
Blinding
Whole-genome sequencing was performed in all individuals where biological sample was available and this was of sufficient quality for the 
sequencing protocol. 
The sequencing of 914 participants failed due to either insufficient or poor-quality DNA, for a total of 490,640 successfully sequenced 
individuals. An additional 91 individuals withdrew consent from the time of start of sequencing until commencement of joint calling. 
No replication was attempted for the findings presented here. The data resource presented here is first of its kind. Associations presented 
here are either known and validated elsewhere or illustrated as potential uses of this data resource.
Participant's samples were received as provided by UK Biobank and sent for sequencing to two distinct centres. Samples were not 
ascertained by any clinical end-point, and the biobank was sequenced for all participants where possible.
Blinding was not relevant to this study. There was no intervention that was not already randomised before recruitment of study 
participants.  
Reporting for specific materials, systems and methods
We require information from authors about some types of materials, experimental systems and methods used in many studies. Here, indicate whether each material, 
system or method listed is relevant to your study. If you are not sure if a list item applies to your research, read the appropriate section before selecting a response. 
Materials & experimental systems
n/a Involved in the study
Antibodies
Eukaryotic cell lines
Palaeontology and archaeology
Animals and other organisms
Clinical data
Dual use research of concern
Plants
Methods
n/a Involved in the study
ChIP-seq
Flow cytometry
MRI-based neuroimaging
Novel plant genotypes Describe the methods by which all novel plant genotypes were produced. This includes those generated by transgenic approaches, 
gene editing, chemical/radiation-based mutagenesis and hybridization. For transgenic lines, describe the transformation method, the 
number of independent lines analyzed and the generation upon which experiments were performed. For gene-edited lines, describe 
the editor used, the endogenous sequence targeted for editing, the targeting guide RNA sequence (if applicable) and how the editor 
was applied.
Seed stocks Report on the source of all seed stocks or other plant material used. If applicable, state the seed stock centre and catalogue number. If 
plant specimens were collected from the field, describe the collection location, date and sampling procedures.
Authentication Describe any authentication procedures for each seed stock used or novel genotype generated. Describe any experiments used to 
assess the effect of a mutation and, where applicable, how potential secondary effects (e.g. second site T-DNA insertions, mosiacism, 
off-target gene editing) were examined.
Plants

