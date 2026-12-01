"""OPTIONAL toolbox for the solar notebook.

You do not have to use this. It is here for when you get stuck on the programming part and want to
focus on the analysis. Import what you need, e.g.

    from solar_toolbox import make_model, scores, parity_plot, augment_gaussian
"""
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from solar_helpers import NUMERIC, SEED


def make_model(regressor, numeric=NUMERIC):
    """Preprocessing as in the paper + a regressor of your choice.

    'Method' is one-hot encoded; numeric features get median imputation (our choice, the paper does
    not say what it did) and are standardised. Example: make_model(ExtraTreesRegressor(random_state=42))
    """
    pre = ColumnTransformer([
        ('cat', OneHotEncoder(handle_unknown='ignore'), ['Method']),
        ('num', make_pipeline(SimpleImputer(strategy='median'), StandardScaler()), list(numeric)),
    ])
    return Pipeline([('preprocessor', pre), ('regressor', regressor)])


def scores(y_true, y_pred):
    """R2, RMSE and MAPE (%) as used in the paper."""
    y_true, y_pred = np.asarray(y_true, float), np.asarray(y_pred, float)
    return {'R2': r2_score(y_true, y_pred),
            'RMSE': float(np.sqrt(mean_squared_error(y_true, y_pred))),
            'MAPE': float(np.mean(np.abs((y_true - y_pred) / y_true)) * 100)}


def parity_plot(ax, y_true, y_pred, title='', color='#1f77b4', lim=(0, 28)):
    """Predicted versus measured PCE on a matplotlib axis; returns the scores."""
    s = scores(y_true, y_pred)
    ax.scatter(y_true, y_pred, s=22, alpha=.7, color=color, edgecolor='white', linewidth=.4)
    ax.plot(lim, lim, 'k--', lw=.8)
    ax.set_xlim(lim); ax.set_ylim(lim); ax.set_aspect('equal')
    ax.set_xlabel('measured PCE (%)'); ax.set_ylabel('predicted PCE (%)')
    ax.set_title(f"{title}\nR² = {s['R2']:.2f}, RMSE = {s['RMSE']:.2f} %-pt")
    return s


def augment_gaussian(X, y, copies=5, rel_sigma=0.05, seed=SEED):
    """Make `copies` noisy copies of (X, y), as described in the paper's SI.

    Every numeric feature gets Gaussian noise with sigma = rel_sigma * (standard deviation of that
    feature); the target y is copied unchanged. Returns (X_augmented, y_augmented, origin), where
    origin[i] is the position (0 ... len(X)-1) of the original row that row i was copied from.
    """
    rng = np.random.default_rng(seed)
    parts = []
    for _ in range(copies):
        Z = X.copy()
        for c in NUMERIC:
            Z[c] = Z[c] + rng.normal(0, rel_sigma * X[c].std(), len(Z))
        parts.append(Z)
    X_aug = pd.concat(parts, ignore_index=True)
    y_aug = pd.concat([pd.Series(np.asarray(y))] * copies, ignore_index=True)
    return X_aug, y_aug, np.tile(np.arange(len(X)), copies)
