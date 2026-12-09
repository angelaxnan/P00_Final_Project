# ----------------------------------
##R main pipeline
#Run after Python main pipeline complete for all SRAs
#Input is sra_metadata and Salmon mapping outputs
#Salmon quant used to create summarized experiment object
#Summarized experiment processed and normalized with DEseq
#Significance calculated, plotted for all genes with significant reads
#Generates enrichment plot and csv of gene results ordered by significance
# ----------------------------------

#set working directory as final project
setwd("~/P00_Final_Project_Data")

# 1. import data 
source("RNAseq_analysis.R")

# 2. analysis
source("DESeq.R")

# 3. make plots
source("Plot.R")