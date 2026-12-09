# ----------------------------------
##Python pipeline part 5
#Run after SRA_to_FASTQ
#Compresses FASTQ to .gz
# ----------------------------------

# %%
#loading libraries
import subprocess
# %%

# ----------------------------------
#this code block compresses all fastq to fastq.gz

# %%
def fastq_gz(fastq_dir):
    print("Compressing fastq files...")
    gzip = "/usr/bin/gzip" #universal location
    for fastq_file in fastq_dir.glob("*.fastq"):
        subprocess.run([gzip, str(fastq_file)], check = True)
        print(f"Compression complete for {fastq_file}")
# %%
