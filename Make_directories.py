# ----------------------------------
##Python pipeline part 2
#Run after Get_SRA
#Makes directories for SRA and FASTQ with given accession number
# ----------------------------------

# %%
#loading libraries
from pathlib import Path
# %%

# %%
#create output directory for SRA# within final project folder
def sra_dir(sra):
    output_dir = Path("~/P00_Final_Project_Data").expanduser().resolve() / sra
    output_dir.mkdir(parents = True, exist_ok = True)
    print(f"Created new directory for {sra}")

#create directories for SRA and FASTQ files for SRA#
    sra_dir = output_dir/"SRA"
    fastq_dir = output_dir/"FASTQ"
    sra_dir.mkdir(parents = True, exist_ok = True)
    fastq_dir.mkdir(parents = True, exist_ok = True)
    print(f"Created SRA and FASTQ folders for {sra}")
    return sra_dir, fastq_dir, output_dir
# %%
