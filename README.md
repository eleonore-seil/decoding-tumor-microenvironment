# Decoding the Tumor Microenvironment

## A Single-Cell Transcriptomic Study of T-Cell States and Immunotherapy Response in Melanoma

### Project Overview

This project investigates the relationship between T-cell transcriptional states and immunotherapy response in melanoma using publicly available transcriptomic datasets.

The objective is to characterize immune-related gene expression signatures associated with response and non-response to immune checkpoint blockade and assess their reproducibility in an independent bulk RNA-sequencing dataset.

### Research Question

**Which T-cell transcriptional states are associated with response to immune checkpoint blockade in melanoma?**

### Datasets

- **GSE120575:** Single-cell RNA-sequencing dataset used for discovery and T-cell characterization.
- **GSE91061:** Bulk RNA-sequencing dataset used for external validation.

Both datasets are available from the [NCBI Gene Expression Omnibus](https://www.ncbi.nlm.nih.gov/geo/).

### Methods

- Transcriptomic data exploration and preprocessing
- Cell- and gene-level quality control
- Sample and patient metadata integration
- Marker-based T-cell identification
- Cytotoxicity, exhaustion-associated and naïve/memory gene signatures
- Patient-level expression analysis
- Differential expression analysis
- Non-parametric statistical testing
- Cliff's delta effect size estimation
- Benjamini–Hochberg multiple-testing correction
- Leave-one-out sensitivity analysis
- External validation

### Main Findings

The GSE120575 discovery analysis identified exploratory differences between responders and non-responders:

- Cytotoxicity-associated signature scores were higher in non-responders.
- Exhaustion-associated signature scores were higher in non-responders.
- Naïve/memory-associated signature scores were higher in responders.

These patterns were also observed in the anti-PD-1 subgroup.

However, the external validation using GSE91061 did not identify statistically significant differences in these signatures between response groups.

The findings emphasize the importance of independent validation and should not be interpreted as establishing predictive biomarkers.

### Results and Figures

#### Response Distribution

![Response distribution](results/figures/01_response_distribution.png)

#### Immunotherapy Distribution

![Immunotherapy distribution](results/figures/02_therapy_distribution.png)

#### Cell-Level Quality Control

![Cell-level QC](results/figures/03_cell_level_QC.png)

#### Gene Detection Distribution

![Gene detection distribution](results/figures/04_gene_detection_distribution.png)

#### Quality Control Across Samples

![QC by sample](results/figures/05_QC_by_sample.png)

#### External Validation – GSE91061

![External validation](results/figures/GSE91061_baseline_signature_validation.png)

### Technologies

- Python
- Pandas and NumPy
- SciPy
- Matplotlib and Seaborn
- Jupyter Notebook
- Git and GitHub

### Repository Structure

```text
decoding-tumor-microenvironment/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_t_cell_annotation.ipynb
│   └── 03_external_validation.ipynb
├── src/
├── results/
│   ├── figures/
│   └── tables/
├── reports/
├── tests/
├── .gitignore
└── README.md
```

### Reproducibility

The analysis was conducted using Python and Jupyter notebooks.

Raw datasets are not included in this repository. They can be downloaded from GEO:

- [GSE120575](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE120575)
- [GSE91061](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE91061)

Processed results, figures and notebooks are organized within the repository.

### Limitations

- The discovery cohort contains a limited number of baseline patient samples.
- T-cell identification relies on marker-based classification.
- Bulk RNA-sequencing does not provide cell-type-resolved expression measurements.
- External validation did not confirm statistically significant associations.
- The signatures remain exploratory and are not established predictive biomarkers.

### Project Status

**Computational analysis completed.Scientific report completed and uploaded to the repository.**

The project includes the analysis notebooks, results, figures, and final scientific report.

---

Independent bioinformatics research project exploring computational immunology, cancer transcriptomics and immunotherapy response.
