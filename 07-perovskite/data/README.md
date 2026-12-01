# Data: vapor-deposited perovskite solar cells

All data come from the Supporting Information of

> Luo et al., *Accelerated Development of Vapor Deposition Technology for Efficient Perovskite
> Solar Cells via Accurate and Practical Machine Learning Tools*, Adv. Sci. 2025,
> DOI [10.1002/advs.202510946](https://doi.org/10.1002/advs.202510946)

The authors collected 202 lab devices from 136 papers (2013–2024) and trained ML models to predict
the power conversion efficiency (PCE) from 23 input features.

## Files

| File | Rows | What it is |
|---|---|---|
| `devices.csv` | 202 | Table S2 of the paper, cleaned. One row per device, with material **names**. |
| `features.csv` | 201 | The paper's 23 model inputs (Table S3) + 4 targets. Built from `devices.csv` (see below). The tin-based device was removed, as the paper says it should be. |
| `feature_reliability.csv` | 201 | For every device: how trustworthy the reconstructed features are. |
| `feature_descriptions.csv` | 23 | Table S3: the paper's description of the 23 features. |
| `paper_model_performance.csv` | 10 | Table S5: R², RMSE, MAPE of the paper's 10 models (PCE). |
| `paper_optimal_predictions.csv` | 6 | Table S9: the "optimal" devices and PCE the paper's model predicts for each method. |

`device_id` links the files.

## `devices.csv` columns

| Column | Meaning |
|---|---|
| `method` | vapor deposition technique (6 categories) |
| `substrate`, `etl_1`, `etl_2`, `perovskite`, `htl_1`, `htl_2`, `back_electrode` | layer stack; ETL = electron transport layer, HTL = hole transport layer; `none` = no such layer |
| `ax_evap_rate_A_per_s`, `bx2_evap_rate_A_per_s` | evaporation rates of the organic/Cs halide (AX) and lead halide (BX2) precursors, Å/s |
| `annealed`, `anneal_temp_C`, `anneal_time_min` | annealing step (empty if not annealed or not reported) |
| `pressure_1e-6_mbar` | chamber pressure in units of 10⁻⁶ mbar |
| `thickness_nm` | perovskite layer thickness |
| `area_cm2` | active device area (most lab cells ≈ 0.1 cm²; a few are modules) |
| `voc_V`, `jsc_mA_per_cm2`, `ff_percent`, `pce_percent` | measured performance: open-circuit voltage, short-circuit current density, fill factor, efficiency |
| `doi` | source publication |

## `features.csv` columns

Targets: `Voc_V`, `Jsc_mA_cm2`, `FF_pct`, `PCE_pct`. Inputs (names as in the paper):

- **Method**: deposition technique (categorical)
- **Energy levels** (eV, positive numbers): `Sub_WF` (substrate work function), `ETL_HOMO_1/2`,
  `ETL_LUMO_1/2`, `HTL_HOMO_1/2`, `HTL_LUMO_1/2`, `Ele_WF` (back electrode work function)
- **Composition**: `MA_ratio`, `FA_ratio`, `Cs_ratio` (share of each cation), `I_ratio`, `Br_ratio` (share of each halide)
- **Process**: `AX_evaporation_rate`, `BX2_evaporation_rate`, `Annealing_temperature`, `Annealing_time`,
  `Pressure`, `Perovskite_thickness`, `Device_area`

Empty cells = not reported.

## Important: the energy levels and compositions are reconstructed

The paper publishes only the material **names** (Table S2), not the numbers it fed into its models.
To get the 23 features, we had to translate names into numbers:

- **Energy levels:** each material got one HOMO/LUMO or work function value: taken from the
  authors' own code where possible, otherwise from supplier datasheets, the source papers, or typical
  literature values. Literature values for the same material often differ by 0.2–0.3 eV.
- **No second layer:** if a device has no 2nd ETL/HTL, the values of the 1st layer are copied (this is
  what the paper's code does).
- **Composition:** taken from the chemical formula. For formulas like `CsxFA1-xPbI3` (x not given)
  the dataset median was assumed. Chlorine is ignored (there is no Cl feature).

So `features.csv` is a close approximation of the paper's data, not the original.
`feature_reliability.csv` tells you, for every device, where each value comes from:

| Label | Meaning |
|---|---|
| `paper_code` | value used by the paper's authors (from their code) |
| `source_paper` | measured in the cited source paper |
| `supplier` | supplier datasheet |
| `literature` | typical literature value |
| `rough_estimate` | rough estimate |
| `missing` | no value available |
| `copy_of_layer_1` | no 2nd layer, copy of the 1st layer |
| `exact` / `derived` / `median_guess` | composition: stated in the formula / calculated from precursor amounts / unknown, median assumed |

