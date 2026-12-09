# ----------------------------------
##Python pipeline part 7
#This code runs alignment onto reference annotation assembly
#Requires Salmon_reference to be run first
#Run for each SRA
# ----------------------------------

# %%
#loading libraries
from pathlib import Path
import subprocess
# %%

def run_salmon(sra, fastq_dir, output_dir):
    #from Make_directories: output_dir = "~/P00_Final_Project_Data" / sra
    #index from Salmon_reference: "~/P00_Final_Project_Data/salmon_indices/gencode_v50_index"
    #define directories
    index_dir = Path("~/P00_Final_Project_Data/salmon_indices/gencode_v50_index").expanduser().resolve() #created in Salmon_reference
    quant_dir = output_dir / "salmon_quant"
    #create quant output directory
    quant_dir.mkdir(parents = True, exist_ok = True)

    #define FASTQ files
    fastq_1 = fastq_dir / f"{sra}_1.fastq.gz"
    fastq_2 = fastq_dir / f"{sra}_2.fastq.gz"

    #run Salmon quantification
    #salmon = "/home/user/miniforge3/bin/salmon" #for CoCalc
    salmon = "/opt/homebrew/Caskroom/miniconda/base/envs/salmon_env/bin/salmon" #local in bioninfo environment
    print("Starting Salmon...")

    subprocess.run([
        salmon,
        "quant",
        "-i", str(index_dir),
        "-l", "A",
        "-1", str(fastq_1),
        "-2", str(fastq_2),
        "-o", str(quant_dir)
    ], check=True)
    print("Salmon complete")
    return quant_dir