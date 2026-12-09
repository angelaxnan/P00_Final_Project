# ----------------------------------
##Python pipeline part 6
#Run after FASTQ_gz 
#Performs quality control check on sequence files and outputs analysis in same directory
# ----------------------------------

# %%
#loading libraries
import subprocess
# %%

# ----------------------------------
#this code block runs fastqc on fastq.gz files and stores output in same fastq folder

# %%
def fastQC(fastq_dir):
    print("Running fastQC...")
    #fastqc = "/home/user/miniforge3/bin/fastqc" #for CoCalc
    fastqc = "/opt/homebrew/Caskroom/miniconda/base/envs/bioninfo/bin/fastqc" #local in bioninfo environment

    for fastq_gz in fastq_dir.glob("*.fastq.gz"):
        subprocess.run([fastqc, str(fastq_gz)], check = True)
        print(f"FastQC complete for {fastq_gz}")
# %%
