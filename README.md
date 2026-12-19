# Decoding the Tumor Microenvironment

## Single-cell transcriptomic analysis of T-cell states and immunotherapy response in melanoma

### Project overview

This project investigates the tumor microenvironment in melanoma using single-cell RNA sequencing data.

The main objective is to identify transcriptional states of T cells associated with response or resistance to immunotherapy.

### Research question

**Which T-cell transcriptional states are associated with response to immune checkpoint blockade in melanoma?**

### Dataset

- **GSE120575** — Single-cell RNA sequencing data from melanoma patients treated with immunotherapy.
- Source: NCBI Gene Expression Omnibus (GEO).

### Methods

- Single-cell transcriptomic data exploration
- Quality control and exploratory data analysis
- Dimensionality reduction (PCA, UMAP)
- Cell-state characterization
- T-cell marker and gene-signature analysis
- Differential expression analysis
- Functional enrichment analysis
- Exploratory statistical and machine learning approaches

### Tools

- Python
- Scanpy
- AnnData
- Pandas, NumPy, SciPy
- Matplotlib, Seaborn
- Scikit-learn
- GSEApy

### Project structure

```text
data/        # Raw and processed datasets
notebooks/   # Jupyter notebooks
src/         # Reusable Python code
results/     # Figures and tables
reports/     # Research reports
tests/       # Tests
```

### Reproducibility

The analysis will be conducted using Python, with documented methods and reproducible notebooks.

Raw datasets are not included in the Git repository.

### Status

Project in development.
