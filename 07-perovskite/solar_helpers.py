"""Helpers for the solar seminar notebook: loading the data and some shared constants.

Data: Supporting Information of Luo et al., Adv. Sci. 2025 (DOI 10.1002/advs.202510946),
reconstructed into the paper's 23 input features. See data/README.md.
"""
import os
import warnings

import pandas as pd
import matplotlib.pyplot as plt

warnings.filterwarnings('ignore', message='.*encountered in matmul')   # harmless numpy/macOS warning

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

METHOD_ORDER = ['Co-evaporation', 'Sequential evaporation', 'Evaporation-gas',
                'Evaporation-solution', 'Solution-evaporation', 'Single-source evaporation']

plt.rcParams.update({'figure.dpi': 110, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.grid': True, 'grid.alpha': .3, 'font.size': 10})


def _read(name, **kw):
    return pd.read_csv(os.path.join(DATA_DIR, name), **kw)


def load_devices():
    """Cleaned Table S2: one row per device with material names (202 devices)."""
    return _read('devices.csv', keep_default_na=False, na_values=[''])


def load_features():
    """The paper's 23 model inputs + 4 targets (201 devices)."""
    return _read('features.csv')


def load_reliability():
    """Where each reconstructed feature value comes from, per device."""
    return _read('feature_reliability.csv')


def load_feature_descriptions():
    """Table S3 of the paper."""
    return _read('feature_descriptions.csv')


def load_paper_results():
    """Table S5 of the paper: R2, RMSE, MAPE of 10 models (PCE)."""
    return _read('paper_model_performance.csv')


def load_paper_optima():
    """Table S9 of the paper: predicted PCE of the 'optimal' device for each method."""
    return _read('paper_optimal_predictions.csv')
