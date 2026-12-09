# ----------------------------------
##Python pipeline part 3
#Run after Make_directories
#Downloads SRA into directory
# ----------------------------------

# %%
#loading libraries
import subprocess
# %%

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