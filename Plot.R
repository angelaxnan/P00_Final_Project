
# ----------------------------------
##R pipeline part 3
#Takes outputs from DESeq and plots results
#Saves log fold change plot
# ----------------------------------


#load libraries for plots
library(tidyverse)
library(ggplot2)
library(ggrepel)

#load results and top10 as data table
data <- read_csv("results.csv")
top10 <- read_csv("top10.csv")

head(data)
head(top10)

#count significant genes
data <- data %>% mutate(significant = pvalue < 0.05)
print(
  paste("number of significant genes is",
        length(which(data$pvalue < 0.05)))
)

#plot differential gene expression and label most significant genes
p <- data %>%
  ggplot(aes(x = log2FoldChange, y = -log10(pvalue), col = significant)) +
  geom_point(alpha = 0.6) +
  geom_point(data = top10, color = "blue", size = 2) +
  geom_text_repel(
    data = top10,
    aes(label = gene_symbol),
    size = 3.5,
    max.overlaps = Inf
  ) +
  theme_minimal() +
  labs(title =
      "Differential gene expression of iPSC derived 3D myotubes D21 vs D0"
  )

#export plot as png
ggsave("gene_plot.png", plot = p, width = 8, height = 6, dpi = 300)