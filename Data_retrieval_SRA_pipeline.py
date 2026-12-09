# ----------------------------------
##Python pipeline part 1
#Run once per unique SRA#
#SRA accession number obtained through user input
#SRA downloaded to SRA folder and convertd to FASTQ
#FASTQ compressed and replaced with FASTQ.GZ files
#FASTQC run and results saved
# ----------------------------------

# %%
#loading libraries
from pathlib import Path
import subprocess
import re
# %%

# %%
#create output directory for SRA# within final project folder
def sra_dir(sra):
    output_dir = Path("~/P00_Final_Project").expanduser().resolve() / sra
    output_dir.mkdir(parents = True, exist_ok = True)
    print(f"Created new directory for {sra}")

#create directories for SRA and FASTQ files for SRA#
    sra_dir = output_dir/"SRA"
    fastq_dir = output_dir/"FASTQ"
    sra_dir.mkdir(parents = True, exist_ok = True)
    fastq_dir.mkdir(parents = True, exist_ok = True)
    print(f"Created SRA and FASTQ folders for {sra}")
    return sra_dir, fastq_dir
# %%

# ----------------------------------
#this code block fetches sra with user given accession number

# %%
#downloading sra
def fetch_sra(sra, sra_dir):
    print("Downloading SRA...")
    #prefetch_path = "/home/user/miniforge3/bin/prefetch" #for CoCalc
    prefetch_path = "/opt/homebrew/Caskroom/miniconda/base/envs/bioninfo/bin/prefetch" #local in bioninfo environment

    subprocess.run([
        prefetch_path,
        sra,
        "--output-directory",
        str(sra_dir)
    ], check = True)
    print("SRA download complete")
# %%

# ----------------------------------
#this code block downloads fastq using sra via fasterq-dump

# %%
#downloading fastq
def sra_to_fastq(sra, fastq_dir):
    print("Converting SRA to FASTQ...")
    #fasterq_path = "/home/user/miniforge3/bin/fasterq-dump" #for CoCalc
    fasterq_path = "/opt/homebrew/Caskroom/miniconda/base/envs/bioninfo/bin/fasterq-dump" #local in bioninfo environment
    subprocess.run([
        fasterq_path, 
        str(sra_dir / sra), 
        "--split-files", 
        "--threads", "4", 
        "--outdir", str(fastq_dir)
    ], check = True)
    print("FASTQ file download complete")
# %%

# ----------------------------------
#this code block compresses all fastq to fastq.gz

# %%
print("Compressing fastq files...")
gzip = "/usr/bin/gzip" #universal location
for fastq_file in fastq_dir.glob("*.fastq"):
    subprocess.run([gzip, str(fastq_file)], check = True)
    print(f"Compression complete for {fastq_file}")
# %%

# ----------------------------------
#this code block runs fastqc on fastq.gz files and stores output in same fastq folder

# %%
print("Running fastQC...")
#fastqc = "/home/user/miniforge3/bin/fastqc" #for CoCalc
fastqc = "/opt/homebrew/Caskroom/miniconda/base/envs/bioninfo/bin/fastqc" #local in bioninfo environment

for fastq_gz in fastq_dir.glob("*.fastq.gz"):
    subprocess.run([fastqc, str(fastq_gz)], check = True)
    print(f"FastQC complete for {fastq_gz}")
# %%
