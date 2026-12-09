
# ----------------------------------
##R pipeline part 2
#Performs DEseq 
#Differential gene expression 
#Extracts gene name for ENSG IDs
#Outputs table of genes and significance
#Outputs top 10 most significantly changed genes
# ----------------------------------


#RNAseq analysis pipeline pt2

#Install BiocManager if not already
#extract gene symbols from ENSG 
#install packages if needed
if (!requireNamespace("BiocManager", quietly = TRUE))
    install.packages("BiocManager")

BiocManager::install("org.Hs.eg.db")
BiocManager::install("AnnotationDbi")


#Loading libraries
library('DESeq2')
library('tidyverse')
library(org.Hs.eg.db)
library(AnnotationDbi)


#load gse output from RNAseq_analysis and check object
load("~/P00_Final_Project_Data/gse.RData")
head(gse)
colData(gse)

#set experimental design
dds <- DESeqDataSet(gse, design = ~ timepoint)
head(dds)

#filter out low read genes and check row number before and after filtering
nrow(dds)
keep <- rowSums(counts(dds)) > 10
dds <- dds[keep, ]
nrow(dds)

#run normalization model distribution and calculate p value 
dds <- DESeq(dds)

#display results for testing timepoint change in gene expression
#compares D21/D0
res <- results(dds,contrast=c("timepoint","D21","D0"),tidy=T)
res <- res %>% as_tibble() %>% separate(row,into=c("ensembl_gene_id","tx_id_num"), sep="[.]")
head(res)

#sort genes by significance padjusted
res <- res %>% arrange(padj)
head(res)

#extract gene symbols
gene_symbols <- mapIds(
    org.Hs.eg.db,
    keys = as.character(res$ensembl_gene_id),
    column = "SYMBOL",
    keytype = "ENSEMBL",
    multiVals = "first"
)

#add gene symbols to your DESeq2 results
res$gene_symbol <- gene_symbols

# View results
head(res)

#add column for significance
res <- res %>% mutate(significant = pvalue < 0.05)

#extract top 10 most upregulated genes and symbols
top10 <- res %>%
  filter(!is.na(padj), !is.na(gene_symbol), gene_symbol != "") %>%
  arrange(padj) %>%
  slice_head(n = 10)
print(top10)

#write results to csv
write.csv(top10, file = "top10.csv", row.names = FALSE)
write.csv(res, file = "results.csv", row.names = FALSE)