# ----------------------------------
##Python pre-pipeline
#Downloads and builds the human reference genome annotations for mapping RNAseq reads with Salmon
#Run only once to obtain reference transcripts and build index
# ----------------------------------

# %%
#loading libraries
from pathlib import Path
import urllib.request
import subprocess
# %%

# %%
#download v50 transcripts from gencode database
url = "https://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_human/release_50/gencode.v50.transcripts.fa.gz"
# %%

# %%
print("Starting download...")
#set directory to final project folder 
reference_dir = Path("~/P00_Final_Project_Data/references").expanduser()
reference_dir.mkdir(parents = True, exist_ok = True)
reference_file = reference_dir / "gencode.v50.transcripts.fa.gz"
urllib.request.urlretrieve(url, reference_file)
print("Download complete")
# %%

# %%
#define index directory
output_dir = Path("~/P00_Final_Project_Data/salmon_indices").expanduser()
output_dir.mkdir(parents = True, exist_ok = True)
index_dir = output_dir / "gencode_v50_index"
# %%

# %%
# Build Salmon index
print("Starting index build...")
#salmon = "/home/user/miniforge3/bin/salmon" #for CoCalc
salmon = "/opt/homebrew/Caskroom/miniconda/base/envs/salmon_env/bin/salmon" #local in salmon_env environment
subprocess.run([
    salmon,
    "index",
    "-t", str(reference_file),
    "-i", str(index_dir)
], check = True)
print("Index build completed")
# %%