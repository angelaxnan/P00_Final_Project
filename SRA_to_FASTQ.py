# ----------------------------------
##Python pipeline part 4
#Run after Fetch_SRA
#Converts SRA to FASTQ
# ----------------------------------

# %%
#loading libraries
import subprocess
# %%

# %%
#downloading fastq and truncating to keep first 100k reads
def sra_to_fastq(sra, sra_dir, fastq_dir):
    print("Converting SRA to FASTQ...")
    #fastq_path = "/home/user/miniforge3/bin/fastq-dump" #for CoCalc
    fastq_path = "/opt/homebrew/Caskroom/miniconda/base/envs/bioninfo/bin/fastq-dump" #local in bioninfo environment
    subprocess.run([
        fastq_path, 
        str(sra_dir / sra), 
        "--split-files", 
        "--skip-technical",
        "-X", "1000000",
        "--outdir", str(fastq_dir)
    ], check = True)
    print("FASTQ file download complete")
# %%