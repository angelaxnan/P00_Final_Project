#citation manager for R packages


# List of packages used in your pipeline
packages <- c(
  "tidyverse",
  "tximeta",
  "SummarizedExperiment",
  "BiocManager",
  "DESeq2",
  "org.Hs.eg.db",
  "AnnotationDbi",
  "ggrepel"
)

# Retrieve citations for all packages
for (pkg in packages) {
  cat("\n\n====================================\n")
  cat("PACKAGE:", pkg, "\n")
  cat("====================================\n")

  print(citation(pkg))
}