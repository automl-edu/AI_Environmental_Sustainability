# Session 10 - AI for Environmental Pollution Monitoring

Hands-on exercise on predicting pollutant concentrations from sparse sensor data.
Students build a regression pipeline on the UCI Air Quality dataset, interpret model decisions
with SHAP, and simulate the effect of degraded sensor coverage on prediction performance.

## What is in this folder

| File | What it is |
|---|---|
| `session10_air_quality_student.ipynb` | The notebook you work on. Selected code cells are left blank for you to implement. |
| `environment.yml` | Conda environment with all required packages. |

## Dataset

**UCI Air Quality** - hourly readings from a multi-sensor device co-located with a certified
reference analyser in an Italian city (March 2004 - February 2005).  
Loaded automatically at runtime via `ucimlrepo` - no manual download needed.

> De Vito S. et al. (2008). *Sensors and Actuators B*, 129(2), 750–757.
> DOI: [10.1016/j.snb.2007.09.060](https://doi.org/10.1016/j.snb.2007.09.060)  
> UCI ML Repository ID 360. DOI: [10.24432/C59K5F](https://doi.org/10.24432/C59K5F)

## Set up the environment

You need **Python 3.11** and `conda`. In a terminal in this folder:

```bash
conda env create -f environment.yml
conda activate air-quality-monitoring
jupyter notebook
```

Open `session10_air_quality_student.ipynb` and run the cells in order.
The `# TODO` comments mark the code you need to implement.

## Exercise structure

| Section | Task |
|---|---|
| 0 | Environment setup — run as-is |
| 1 | **Load & preprocess** - implement data loading and missing-value handling |
| 2 | **Model benchmark** - implement the train/test split and evaluation metrics (MAE, MRE, R²) |
| 3 | SHAP explainability - run as-is, interpret the output |
| 4 | **Sparse monitoring** - implement the MRE computation and results logging; implement random feature selection in the top-k comparison |
