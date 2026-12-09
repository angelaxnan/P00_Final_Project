# ----------------------------------
##R pipeline part 1
#Run after Python main pipeline complete for all SRAs
#Steps:
#Load metadata for SRAs output of Metadata.py (last step of python pipeline)
#Add additional metadata information to table
# Link transcriptome to metadata
# Run tximeta to load metadata and quant as se object
# Run summarize to gene and obtain gse object
# Perform differential expression analysis DEseq
# Final output is gse R object
# ----------------------------------

#loading libraries
library(tximeta)
library(SummarizedExperiment)
install.packages("tidyverse", repos = "https://cloud.r-project.org")
library(tidyverse)

# Part 1 loading metadata table
#loading sra metadata
coldata <- read.csv(
  "sra_metadata.csv",
  row.names = 1,
  stringsAsFactors = FALSE
) %>% rownames_to_column(var = "names")
head(coldata)

#generate file path files column
directory <- "~/P00_Final_Project_Data"
coldata$files <- file.path(directory, coldata$names, "salmon_quant", "quant.sf")
head(coldata)

#make table of additional metadata to add to coldata
names <- c("SRR40406518", "SRR40406517", "SRR40406510", "SRR40406509")
timepoint <- c("D21", "D21", "D0", "D0")

coldata_temp <- data.frame(names, timepoint)
print(coldata_temp)

#join tables
coldata <- coldata %>% left_join(coldata_temp, by = "names")

head(coldata)
# ----------------------------------

# Part 2 retrieve metadata from salmon quant
#to retrieve salmon quant index metadata and link reference transcriptome
#load library
library(jsonlite)

#use first sample for all
sra <- "SRR40406510"

#retrieve meta info using first sample as all use same transcriptome
meta <- fromJSON(
  file.path(
    directory,
    sra,
    "salmon_quant",
    "aux_info",
    "meta_info.json"
  )
)

#save metadata
digest <- meta$index_seq_hash

# Part 3 make linked transcriptome
#manually link transcriptome using metadata due to lack of auto recognition
makeLinkedTxome(
  indexName = "gencode_v50_index",
  digest = digest,
  source = "LocalGENCODE",
  organism = "Homo sapiens",
  release = "50",
  genome = "GRCh38",
  fasta = file.path(directory, "references", "gencode.v50.transcripts.fa.gz"),
  gtf = file.path(directory, "references", "gencode.v50.annotation.gtf.gz")
)

# ----------------------------------

#README:
#for following steps run locally due to memory constraints, do not run on cocalc

# Part 4 run tximeta and gene level summarize se object
se <- tximeta(coldata)
#run summary to collapse transcript counts to gene level expression
gse <- summarizeToGene(se)

# Part 5 save output as Rdata object accessible
#after running locally save to be uploaded on cocalc
save(
  gse,
  file = "~/P00_Final_Project_Data/gse.RData"
)
