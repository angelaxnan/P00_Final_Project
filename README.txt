# ----------------------------------
### Project title: Identification of diagnostic gene markers for quality controlling iPSC derived 3D organoid myotube differentiation with bulk RNAseq
Author: Angela Nan
Date created: Dec 9, 2026
Date modified: Dec 9, 2026
Course: BIOM5350-26
# ----------------------------------

# ----------------------------------
### Overview: 
This pipeline consists of two parts. 
First a Python script that performs RNAseq data download from NCBI SRA, builds transcriptome reference, and aligns data to generate transcript abundances using Salmon aligner. 
Second a R script that reads Salmon quants and performs for differential gene expression analysis, enrichment plot, and list of top enriched hits.
Working log on local directory provided as terminal_session.log.
# ----------------------------------

# ----------------------------------
### System requirements:
System: Linux x86_64 (tested on MacOS v26.7.3)
Package manager: Conda/Bioconda
# ----------------------------------

# ----------------------------------
### Dependencies:
Python v3.x: standard Python library, SRA Toolkit, FastQC, Salmon
R v4.x: tidyverse, tximeta, SummarizedExperiment, BiocManager, DESeq2, org.Hs.eg.db, AnnotationDbi, ggrepel
# ----------------------------------

# ----------------------------------
### References:
GENCODE v50 transcript FASTA
GENCODE v50 annotation GTF
# ----------------------------------

# ----------------------------------
### Workflow:
Python pipeline: 
- Build_Salmon_reference.py: run once before analysis to build Salmon reference transcriptome
- Main.py: runs entire script once per sample in the following order:
    - Get_SRA.py: prompts user for SRA# of sample of interest
    - Make_directories.py: create new directories for downloads and outputs
    - Fetch_SRA.py: prefetches SRA
    - SRA_to_FASTQ.py: fastq-dump FASTQ first 1M reads
    - FASTQ_gz.py: compresses FASTQ to FASTQ.gz
    - FastQC.py: runs fastQC on FASTQ.gz 
    - Salmon_alignment.py: runs Salmon on FASTQ.gz using Salmon reference transcriptome
- Metadata.py: retrieves metadata for all samples 

### R pipeline:
- Main.py: runs entire R script calling the following scripts in order: 
    - RNAseq_analysis.R: takes metadata and salmon quants to generate summarized experiment object then perform DEseq analysis 
    - DESeq.R: takes output from RNAseq_analysis and outputs csv table of genes and significance
    - Plot.R: takes output from DESeq and plots volcano plot
# ----------------------------------

# ----------------------------------
### Directory:
~/P00_Final_Project_Data/
    -Build_Salmon_reference.py
    -Data_retrieval_SRA_pipeline.py
    -DESeq.R
    -FASTQ_gz.py
    -FastQC.py
    -Fetch_SRA.py
    -gene_plot.png
    -Get_SRA.py
    -gse.RData
    -Main.py
    -Main.R
    -Make_directories.py
    -Metadata.py
    -Plot.R
    -README.txt 
    references/
        -gencode.v50.annotation.gtf.gz
        -gencode.v50.transcripts.fa.gz
    -RNAseq_analysis.R
    -Salmon_alignment.py
    salmon_indices/
        -gencode_v50_index/
            -duplicate_clusters.tsv
            -index.ctab
            -index.ectab
            -index.refinfo
            -index.ssi
            -index.ssi.mphf
            -info.json
            -refseq_offsets.json
            -refseq.bin
    -sra_metadata.csv
    -SRA_to_FASTQ.py
    SRR40406509/
        FASTQ/
            -SRR40406509_1_fastqc.html
            -SRR40406509_1_fastqc.zip
            -SRR40406509_1.fastq.gz
            -SRR40406509_2_fastqc.html
            -SRR40406509_2_fastqc.zip
            -SRR40406509_2.fastq.gz
        salmon_quant/
            aux_info/
                -ambig_info.tsv
                -expected_bias.gz
                -fld.gz
                -meta_info.json
                -observed_bias_3p.gz
                -observed_bias.gz
            -cmd_info.json
            -lib_format_counts.json
            libParams/
                -flenDist.txt
            logs/
                -salmon_quant.log
            -quant.sf
        SRA/
            SRR40406509/
                -SRR40406509.sralite
    SRR40406510/
        FASTQ/
            -SRR40406510_1_fastqc.html
            -SRR40406510_1_fastqc.zip
            -SRR40406510_1.fastq
            -SRR40406510_1.fastq.gz
            -SRR40406510_2_fastqc.html
            -SRR40406510_2_fastqc.zip
            -SRR40406510_2.fastq
            -SRR40406510_2.fastq.gz
        salmon_quant/
            aux_info/
                -ambig_info.tsv
                -expected_bias.gz
                -fld.gz
                -meta_info.json
                -observed_bias_3p.gz
                -observed_bias.gz
            -cmd_info.json
            -lib_format_counts.json
            libParams/
                -flenDist.txt
            logs/
                -salmon_quant.log
            -quant.sf
        SRA/
            SRR40406510/
                -SRR40406510.sralite
    SRR40406517/
        FASTQ/
            -SRR40406517_1_fastqc.html
            -SRR40406517_1_fastqc.zip
            -SRR40406517_1.fastq.gz
            -SRR40406517_2_fastqc.html
            -SRR40406517_2_fastqc.zip
            -SRR40406517_2.fastq.gz
        salmon_quant/
            aux_info/
                -ambig_info.tsv
                -expected_bias.gz
                -fld.gz
                -meta_info.json
                -observed_bias_3p.gz
                -observed_bias.gz
            -cmd_info.json
            -lib_format_counts.json
            libParams/
                -flenDist.txt
            logs/
                -salmon_quant.log
            -quant.sf
        SRA/
            SRR40406517/
                -SRR40406517.sralite
    SRR40406518/
        FASTQ/
            -SRR40406518_1_fastqc.html
            -SRR40406518_1_fastqc.zip
            -SRR40406518_1.fastq.gz
            -SRR40406518_2_fastqc.html
            -SRR40406518_2_fastqc.zip
            -SRR40406518_2.fastq.gz
        salmon_quant/
            aux_info/
                -ambig_info.tsv
                -expected_bias.gz
                -fld.gz
                -meta_info.json
                -observed_bias_3p.gz
                -observed_bias.gz
            -cmd_info.json
            -lib_format_counts.json
            libParams/
                -flenDist.txt
            logs/
                -salmon_quant.log
            -quant.sf
        SRA/
            SRR40406518/
                -SRR40406518.sralite
# ----------------------------------