# Data

Two datasets: `features.csv` (the paper's data, as in part 1) and `perovskite_database.csv.gz`.

## Dataset 1: Luo 2025 (team C, and team A for comparison)

All data come from the Supporting Information of

> Luo et al., *Accelerated Development of Vapor Deposition Technology for Efficient Perovskite
> Solar Cells via Accurate and Practical Machine Learning Tools*, Adv. Sci. 2025,
> DOI [10.1002/advs.202510946](https://doi.org/10.1002/advs.202510946)

The authors collected 202 lab devices from 136 papers (2013–2024) and trained ML models to predict
the power conversion efficiency (PCE) from 23 input features.

`features.csv` (load with `load_features()`): 201 devices, the paper's 23 model inputs + 4 targets, as in part 1.

### `features.csv` columns

Targets: `Voc_V`, `Jsc_mA_cm2`, `FF_pct`, `PCE_pct`. Inputs (names as in the paper):

- **Method**: deposition technique (categorical)
- **Energy levels** (eV, positive numbers): `Sub_WF` (substrate work function), `ETL_HOMO_1/2`,
  `ETL_LUMO_1/2`, `HTL_HOMO_1/2`, `HTL_LUMO_1/2`, `Ele_WF` (back electrode work function)
- **Composition**: `MA_ratio`, `FA_ratio`, `Cs_ratio` (share of each cation), `I_ratio`, `Br_ratio` (share of each halide)
- **Process**: `AX_evaporation_rate`, `BX2_evaporation_rate`, `Annealing_temperature`, `Annealing_time`,
  `Pressure`, `Perovskite_thickness`, `Device_area`

Empty cells = not reported.


### Important: the energy levels and compositions are reconstructed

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



## Dataset 2: Perovskite Database (teams A and B)

`perovskite_database.csv.gz` (load with `load_database()`) is a cleaned subset of the
**Perovskite Database** (Jacobsson et al., *Nature Energy* 7, 107–115 (2022),
DOI [10.1038/s41560-021-00941-3](https://doi.org/10.1038/s41560-021-00941-3)), exported from NOMAD
on 1 Dec 2026. It covers perovskite solar cells made with **all** deposition techniques, not only
vapor deposition.

**49 558 devices from 10 058 papers.** Kept: single-junction cells (no tandems, no modules) with
0.1 % ≤ PCE ≤ 27.5 % and a known DOI. Values above 27.5 % are beyond the single-junction record and
were treated as errors.

| Column | Meaning |
|---|---|
| `device_id` | running number |
| `doi`, `year` | source publication; **group by `doi`** when you split (one paper often reports many similar cells) |
| `route` | deposition technique of the perovskite layer, e.g. `spin_coating`, `coevaporation`, `evaporation+spin_coating` |
| `vapor` | `True` if any perovskite deposition step is an evaporation (1 308 devices) |
| `architecture` | `nip` or `pin` |
| `composition` | perovskite composition, e.g. `MAPbI3`, `Cs0.05FA0.79MA0.16PbBr0.51I2.49` |
| `lead_free` | `True` if the B-site contains no lead (1 698 devices, mostly tin) |
| `band_gap_eV` | band gap of the perovskite |
| `thickness_nm` | perovskite thickness (only 29 % reported) |
| `area_cm2` | active area |
| `anneal_temp_C`, `anneal_time_min` | final annealing step of the perovskite |
| `etl`, `htl`, `back_contact` | layer stacks as text, several layers separated by ` \| ` |
| `Voc_V`, `Jsc_mA_cm2`, `FF_pct`, `PCE_pct` | measured performance |
| `source` | `curated` (entered by people, mostly papers up to 2019) or `llm_extracted` (8 401 newer entries extracted from papers with a language model) |
| `in_luo2025` | `True` if the paper is also in the Luo 2025 dataset (98 papers) |

Empty cells = not reported. `DB_NUMERIC`, `DB_CATEGORICAL` and `DB_FEATURES` in `solar_helpers.py`
are a suggested set of model inputs. These are **not** the 23 features of the Luo paper (no energy
levels, no evaporation rates), so scores are not directly comparable with part 1.

**Known issues:** 55 % of all devices are MAPbI3, and the same material can appear under different names (`MAPbI3`, `MAPb1.0I3`); papers mostly report their best cells
(publication bias); the categorical columns have thousands of rare values (use
`OneHotEncoder(min_frequency=...)`); about 3 % of devices have PCE ≠ Voc·Jsc·FF/100.
