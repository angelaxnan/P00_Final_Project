# ----------------------------------
##Python main pipeline
#Run once per unique SRA#
#Steps:
#SRA accession number obtained through user input
#Make directories for new SRA output
#SRA downloaded to SRA folder
#SRA convertd to FASTQ
#FASTQ compressed and replaced with fastq.gz files
#FASTQC run and results saved
#Run salmon to align fastq.gz files 
# ----------------------------------

# %%
#importing functions
import Get_SRA
import Make_directories
import Fetch_SRA
import SRA_to_FASTQ
import FASTQ_gz
import FastQC
import Salmon_alignment
# %%

# %%
#running pipeline for obtaining files and running alignment
sra = Get_SRA.sra_input()
sra_dir, fastq_dir, output_dir = Make_directories.sra_dir(sra)
Fetch_SRA.fetch_sra(sra, sra_dir)
SRA_to_FASTQ.sra_to_fastq(sra, sra_dir, fastq_dir)
FASTQ_gz.fastq_gz(fastq_dir)
FastQC.fastQC(fastq_dir)
quant_dir = Salmon_alignment.run_salmon(sra, fastq_dir, output_dir)
# %%


