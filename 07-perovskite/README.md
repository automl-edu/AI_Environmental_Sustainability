# Solar seminar: ML for vapor-deposited perovskite solar cells

Hands-on session based on Luo et al., *Adv. Sci.* 2025 (DOI [10.1002/advs.202510946](https://doi.org/10.1002/advs.202510946)).

## What is in this folder

| File | What it is |
|---|---|
| `analysis_solar.ipynb` | The notebook you work in. Start here. |
| `data/` | The dataset (201 devices) and tables from the paper. Read `data/README.md` before you begin. |
| `solar_helpers.py` | Loads the data and defines the feature lists. Imported in the first cell of the notebook. |
| `solar_toolbox.py` | Optional building blocks (pipeline, scores, plot, augmentation), for when the programming gets in the way. |
| `requirements.txt` | The Python packages you need. |

## Set up the environment

You need **Python 3.9 or newer**. Check with `python3 --version` (Windows: `python --version`).

### Option A: venv (recommended)

Open a terminal **in this folder** and run:

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

**Windows (PowerShell)**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```
If PowerShell refuses to run the activation script, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once and try again.

### Option B: conda

```bash
conda create -n solar python=3.11
conda activate solar
python -m pip install -r requirements.txt
```

## Start the notebook

With the environment activated, in this folder:

```bash
jupyter notebook analysis_solar.ipynb
```

**VS Code instead:** open this folder, open `analysis_solar.ipynb`, click *Select Kernel* (top right) and choose the `.venv` (or `solar`) environment. VS Code may ask to install `ipykernel`; say yes.

Run the first code cell (*0 · Load the data*). If it prints the number of devices without errors, you are ready.

## Troubleshooting

| Problem | Fix |
|---|---|
| `ModuleNotFoundError: No module named 'solar_helpers'` | The notebook must run from **this** folder. Do not move the notebook away from `solar_helpers.py`. |
| `FileNotFoundError: data/...` | Same cause: start Jupyter in this folder so that `data/` is found. |
| `ModuleNotFoundError: No module named 'sklearn'` (or pandas, ...) | The notebook is using a different Python than the one you installed into. Activate the environment before starting Jupyter, or select the right kernel in VS Code. |
| Installation fails on a very old Python | Install Python 3.11 (python.org or conda) and create the environment again. |
| Task 2.6: you want SHAP plots as in the paper | Optional: `python -m pip install shap` |

The setup was tested with Python 3.9, numpy 2.0, pandas 2.3, matplotlib 3.9 and scikit-learn 1.6.
