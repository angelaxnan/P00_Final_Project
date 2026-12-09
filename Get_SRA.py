# ----------------------------------
##Python pipeline part 1
#Run once per unique SRA#
#SRA accession number obtained through user input
#Saves as variable sra
# ----------------------------------

# %%
#function to obtain user input SRA# and save as variable sra
def sra_input():
    sra = input("Enter SRA accession number (e.g. SRA12345678):")
    return sra
# %%