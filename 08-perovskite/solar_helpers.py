"""Helpers for the solar seminar notebook: loading the data and some shared constants.

Data: Supporting Information of Luo et al., Adv. Sci. 2025 (DOI 10.1002/advs.202510946),
reconstructed into the paper's 23 input features, and a subset of the Perovskite Database
(Jacobsson et al., Nature Energy 2022). See data/README.md.
"""
import os
import warnings

import pandas as pd
import matplotlib.pyplot as plt

warnings.filterwarnings('ignore', message='.*encountered in matmul')   # harmless numpy/macOS warning
warnings.filterwarnings('ignore', message='IProgress not found')        # harmless tqdm warning when importing shap

DATA_DIR = os.environ.get('SOLAR_DATA_DIR', 'data')
SEED = 42

TARGETS = ['Voc_V', 'Jsc_mA_cm2', 'FF_pct', 'PCE_pct']

# the 23 input features of the paper (Table S3), in three numeric groups + the deposition method
ENERGY = ['Sub_WF', 'ETL_HOMO_1', 'ETL_LUMO_1', 'ETL_HOMO_2', 'ETL_LUMO_2',
          'HTL_HOMO_1', 'HTL_LUMO_1', 'HTL_HOMO_2', 'HTL_LUMO_2', 'Ele_WF']
COMPOSITION = ['MA_ratio', 'FA_ratio', 'Cs_ratio', 'I_ratio', 'Br_ratio']
PROCESS = ['AX_evaporation_rate', 'BX2_evaporation_rate', 'Annealing_temperature',
           'Annealing_time', 'Pressure', 'Perovskite_thickness', 'Device_area']
NUMERIC = ENERGY + COMPOSITION + PROCESS
FEATURES = ['Method'] + NUMERIC

# columns of the Perovskite Database subset (research projects A and B)
DB_NUMERIC = ['band_gap_eV', 'thickness_nm', 'area_cm2', 'anneal_temp_C', 'anneal_time_min']
DB_CATEGORICAL = ['route', 'architecture', 'composition', 'etl', 'htl', 'back_contact']
DB_FEATURES = DB_CATEGORICAL + DB_NUMERIC

METHOD_ORDER = ['Co-evaporation', 'Sequential evaporation', 'Evaporation-gas',
                'Evaporation-solution', 'Solution-evaporation', 'Single-source evaporation']

plt.rcParams.update({'figure.dpi': 110, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.grid': True, 'grid.alpha': .3, 'font.size': 10})


def _read(name, **kw):
    return pd.read_csv(os.path.join(DATA_DIR, name), **kw)


def load_features():
    """The paper's 23 model inputs + 4 targets (201 devices)."""
    return _read('features.csv')


def load_reliability():
    """Where each reconstructed feature value comes from, per device."""
    return _read('feature_reliability.csv')


def load_database():
    """Perovskite Database (Jacobsson et al., Nature Energy 2022), cleaned subset: ~50 000 devices."""
    return _read('perovskite_database.csv.gz')
