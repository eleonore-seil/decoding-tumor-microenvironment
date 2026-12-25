# Decoding the Tumor Microenvironment

## A Single-Cell Transcriptomic Study of T-Cell States and Immunotherapy Response in Melanoma

### Project Overview

This project investigates the relationship between T-cell transcriptional states and immunotherapy response in melanoma using publicly available transcriptomic datasets.

The main objective is to characterize immune-related gene expression signatures associated with response and non-response to immune checkpoint blockade, and to assess whether these patterns are supported by an independent bulk RNA-sequencing dataset.

### Research Question

**Which T-cell transcriptional states are associated with response to immune checkpoint blockade in melanoma?**

### Datasets

Two publicly available datasets from the NCBI Gene Expression Omnibus (GEO) were analyzed:

- **GSE120575** — Single-cell RNA-sequencing dataset from melanoma patients treated with immunotherapy. Used for the discovery analysis and T-cell transcriptional characterization.
- **GSE91061** — Bulk RNA-sequencing dataset from melanoma patients treated with immune checkpoint inhibitors. Used for external validation.

### Methods

The project includes:

- Transcriptomic data exploration and preprocessing
- Quality control at cell and gene levels
- Sample and patient metadata integration
- Exploratory T-cell identification using canonical markers
- Characterization of cytotoxic, exhaustion-associated, and naïve/memory-related gene signatures
- Patient-level gene expression analysis
- Differential expression analysis
- Non-parametric statistical testing
- Effect size estimation using Cliff's delta
- Multiple-testing correction using the Benjamini–Hochberg procedure
- Leave-one-out sensitivity analysis
- External validation using an independent bulk RNA-sequencing cohort

### Main Findings

The discovery analysis using GSE120575 identified differences in T-cell-related transcriptional signatures between immunotherapy responders and non-responders:

- **Cytotoxicity-associated signature:** higher scores in non-responders.
- **Exhaustion-associated signature:** higher scores in non-responders.
- **Naïve/memory-associated signature:** higher scores in responders.

These patterns were also observed in the anti-PD-1 subgroup, although the analysis was exploratory and based on a limited number of patients.

However, the external validation using GSE91061 did not reproduce statistically significant differences in these signatures between response groups.

These findings highlight the importance of independent validation and the limitations of interpreting exploratory transcriptomic associations as predictive biomarkers.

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
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_t_cell_annotation.ipynb
│   └── 03_external_validation.ipynb
│
├── src/
├── results/
│   ├── figures/
│   └── tables/
│
├── reports/
├── tests/
│
├── .gitignore
└── README.md
```

### Reproducibility

The analysis was conducted using Python and Jupyter notebooks.

Raw datasets are not included in this repository. They can be obtained from the NCBI GEO database:

- [GSE120575](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE120575)
- [GSE91061](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE91061)

Processed results, figures, and analysis notebooks are organized within the repository.

### Limitations

- The discovery cohort contains a limited number of baseline patient samples.
- T-cell identification relies on marker-based classification rather than definitive experimental cell annotation.
- Bulk RNA-sequencing does not provide cell-type-resolved expression measurements.
- The external validation did not confirm statistically significant associations.
- The identified signatures should be considered exploratory and not established predictive biomarkers.

### Project Status

**Computational analysis completed.**

Scientific report and project presentation are the next steps.

---

Developed as an independent bioinformatics research project exploring computational immunology, cancer transcriptomics, and immunotherapy response.



### Results and Figures

#### 1. Response Distribution

![Response distribution](results/figures/01_response_distribution.png)

#### 2. Immunotherapy Distribution

![Immunotherapy distribution](results/figures/02_therapy_distribution.png)

#### 3. Cell-Level Quality Control

![Cell-level QC](results/figures/03_cell_level_QC.png)

#### 4. Gene Detection Distribution

![Gene detection distribution](results/figures/04_gene_detection_distribution.png)

#### 5. Quality Control Across Samples

![QC by sample](results/figures/05_QC_by_sample.png)

#### 6. External Validation – GSE91061

![External validation](results/figures/GSE91061_baseline_signature_validation.png)

