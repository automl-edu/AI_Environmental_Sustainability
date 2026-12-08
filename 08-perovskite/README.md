# Solar seminar, part 2: research projects

Follow-up to the hands-on session on Luo et al., *Adv. Sci.* 2025 (DOI
[10.1002/advs.202510946](https://doi.org/10.1002/advs.202510946)). Each team answers one small
research question:

| Team | Question |
|---|---|
| **A · Better evaluation** | Does a random train-test split overestimate model performance? |
| **B · Better data** | Does adding more real experimental data improve generalisation? |
| **C · Better explainability** | Does explaining one tree give the same feature importance as the entire ensemble? |

## What is in this folder

| File | What it is |
|---|---|
| `explore_database.ipynb` | A first look at the Perovskite Database: what is in it and what to watch out for. Complete, just run it. Start here. |
| `research_projects.ipynb` | The notebook your team works in. |
| `data/` | The Luo 2025 dataset (201 devices) and a subset of the Perovskite Database (~50 000 devices). Read `data/README.md` first. |
| `solar_helpers.py` | Loads the data and defines the feature lists. |
| `solar_toolbox.py` | Optional building blocks (pipeline, scores, plot). |
| `requirements.txt` | The Python packages you need (now including `shap` for team C). |

## Set up the environment

Same as in part 1. You need **Python 3.9 or newer**. In a terminal **in this folder**:

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

**Windows (PowerShell)**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If you still have the environment from part 1, activating it and running
`python -m pip install shap` is enough.

Then start `jupyter notebook` (or open the folder in VS Code and select the environment as
kernel). Run `explore_database.ipynb` first, then section 0 of `research_projects.ipynb`: it should
print the size of both datasets.

