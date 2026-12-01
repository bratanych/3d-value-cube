# -*- coding: utf-8 -*-
"""
01_verify_63q_claude_round2.py
Statistical verification for Article #1 (WVS-7 63-item cross-wave core + QoG ~2022):
  1. Novelty R² beyond ln(GDP per capita) + Inglehart-Welzel axes (N = 59)
  2. Residual Spearman & strict rank-based partial Spearman with Benjamini-Hochberg FDR (66 tests, df = n - 5)
  3. Exploratory 8-region fixed effects (ht_region from QoG)
  4. Order Mass dispersion, IV-VIII correlation, and 5-to-15-year test-retest (W5->W6->W7, if panel file present)
  5. Joint OLS regression entering S_IV and S_VIII simultaneously beyond ln(GDP) + Inglehart
"""
import os
import numpy as np
import pandas as pd
from scipy.stats import spearmanr, rankdata, t as t_dist

SEARCH_ROOTS = [
    '.',
    'data/processed',
    'data/raw',
    '../../data/processed',
    '../../data/raw',
    '/content',
    '/content/drive/MyDrive/Matvey',
    '/content/drive/MyDrive',
]

def find_file(names, required=True):
    for base in SEARCH_ROOTS:
        if not os.path.isdir(base):
            continue
        for fn in names:
            p = os.path.join(base, fn)
            if os.path.exists(p):
                return p
    if required:
        raise FileNotFoundError(f"Required file not found: {names}")
    return None

def find_iw_source():
    p = find_file(['Cube_WVS_Panel_W5_W6_W7.csv'], required=False)
    if p:
        return p
    for base in SEARCH_ROOTS:
        if not os.path.isdir(base):
            continue
        for fn in sorted(os.listdir(base)):
            if fn.lower().endswith('.csv'):
                full = os.path.join(base, fn)
                try:
                    cols = pd.read_csv(full, nrows=0).columns.tolist()
                    if 'IW_Sec' in cols and 'IW_Self' in cols:
                        return full
                except Exception:
                    pass
    return None

# --- 1. LOAD COUNTRY SCORES ---
pan = pd.read_csv(find_file(['wvs7_63q_country_scores.csv', 'Cube_WVS_Panel_W5_W6_W7_FIXED.csv']))
if not {'IW_Sec', 'IW_Self'}.issubset(pan.columns):
    aux_path = find_iw_source()
    if aux_path:
        aux = pd.read_csv(aux_path)
        take = [c for c in ['IW_Sec', 'IW_Self', 'GDP_W7'] if c in aux.columns and c not in pan.columns]
        if take:
            key = ['Country', 'Wave'] if {'Country', 'Wave'}.issubset(aux.columns) and 'Wave' in pan.columns else ['Country']
            pan = pan.merge(aux[key + take].drop_duplicates(key), on=key, how='left')

W6 = ['S_III', 'S_IV', 'S_V', 'S_VI', 'S_VII', 'S_VIII']
mean6 = pan[W6].mean(axis=1)
for c in W6:
    pan['C_' + c[2:]] = pan[c] - mean6

pan['Col4_Mass_Raw'] = (pan['S_IV'] + pan['S_VIII']) / 2
pan['Col4_Mass_Ctr'] = (pan['C_IV'] + pan['C_VIII']) / 2
pan['Col4_Pol_Raw']  = pan['S_VIII'] - pan['S_IV']
pan['Face_Y_Raw']    = (pan['S_IV'] + pan['S_VI'] + pan['S_VIII']) / 3
pan['Face_Y_Ctr']    = (pan['C_IV'] + pan['C_VI'] + pan['C_VIII']) / 3
pan['Harmony_Z_Raw'] = (pan['S_V'] + pan['S_VI'] + pan['S_VII'] + pan['S_VIII']) / 4
pan['Axis_Z_6_Lin']  = pan['Harmony_Z_Raw'] - (pan['S_III'] + pan['S_IV']) / 2

w7 = pan[pan['Wave'] == 7].copy() if 'Wave' in pan.columns else pan.copy()

qog = pd.read_csv(find_file(['qog_std_cs_jan26.csv']), low_memory=False)
reg_col = next((c for c in ['ht_region', 'br_region', 'un_region', 'wb_region'] if c in qog.columns), None)
gdp_q   = next((c for c in ['wdi_gdpcappppcon2017', 'wdi_gdpcapcon2015', 'wdi_gdpcappppcur', 'mad_gdppc'] if c in qog.columns), None)

ext = pd.DataFrame({
    'Country':  qog['ccodealp'].astype(str).str.strip().str.upper(),
    'Hom_log':  np.log(pd.to_numeric(qog['wdi_homicides'], errors='coerce').where(lambda s: s > 0)),
    'Gini':     pd.to_numeric(qog['wdi_gini'], errors='coerce'),
    'AntiCorr': pd.to_numeric(qog['wbgi_cce'], errors='coerce'),
    'RuleLaw':  pd.to_numeric(qog['wbgi_rle'], errors='coerce'),
    'Freedoms': pd.to_numeric(qog['wbgi_vae'], errors='coerce'),
    'LibDem':   pd.to_numeric(qog['vdem_libdem'], errors='coerce'),
    'GDP_QoG':  pd.to_numeric(qog[gdp_q], errors='coerce') if gdp_q else np.nan,
    'Region':   qog[reg_col] if reg_col else np.nan,
})

m = w7.merge(ext, on='Country', how='inner')
m['GDP_use'] = m['GDP_W7'].fillna(m['GDP_QoG']) if 'GDP_W7' in m.columns else m['GDP_QoG']
m['lnGDP'] = np.log(m['GDP_use'].where(m['GDP_use'] > 0))
m['Region_use'] = m['Region'].astype(str)
m = m.dropna(subset=['lnGDP', 'IW_Sec', 'IW_Self']).copy()

def resid(y, X):
    return y - X @ np.linalg.lstsq(X, y, rcond=None)[0]

def pval_from_r(r, df):
    if df <= 0 or not np.isfinite(r):
        return np.nan
    r_c = np.clip(r, -0.999999, 0.999999)
    t_stat = abs(r_c) * np.sqrt(df / (1.0 - r_c**2))
    return 2.0 * (1.0 - t_dist.cdf(t_stat, df))

def bh_fdr(pvals_2d):
    p = np.asarray(pvals_2d, dtype=float)
    flat = p.ravel()
    m_tests = len(flat)
    order = np.argsort(flat)
    ranked = flat[order]
    q = np.empty_like(ranked)
    prev = 1.0
    for i in range(m_tests - 1, -1, -1):
        prev = min(prev, ranked[i] * m_tests / (i + 1))
        q[i] = prev
    out = np.empty_like(flat)
    out[order] = np.clip(q, 0.0, 1.0)
    return out.reshape(p.shape)

# --- 2. NOVELTY TEST (R² BEYOND GDP + INGLEHART) ---
print(f"=== 0. NOVELTY VARIANCE BEYOND ln(GDP) + IW (N = {len(m)}) ===")
X_base = np.column_stack([np.ones(len(m)), m['lnGDP'], m['IW_Sec'], m['IW_Self']])
for col in ['Col4_Mass_Raw', 'Col4_Mass_Ctr', 'Face_Y_Raw', 'Face_Y_Ctr', 'Col4_Pol_Raw', 'Harmony_Z_Raw', 'Axis_Z_6_Lin']:
    y = m[col].to_numpy(float)
    r2 = 1.0 - np.var(resid(y, X_base)) / np.var(y)
    print(f"  {col:16s} | R2 = {r2:.3f} | Unique = {(1 - r2)*100:5.1f}%")

PREDS = ['Col4_Mass_Raw', 'Col4_Mass_Ctr', 'Col4_Pol_Raw', 'Face_Y_Raw', 'Face_Y_Ctr',
         'S_III', 'S_IV', 'S_V', 'S_VI', 'S_VII', 'S_VIII']
OUTS  = ['Hom_log', 'Gini', 'AntiCorr', 'RuleLaw', 'Freedoms', 'LibDem']

def run_block(df_in, use_regions=False, rank_partial=False):
    mat_r = np.zeros((len(PREDS), len(OUTS)))
    mat_p = np.ones((len(PREDS), len(OUTS)))
    for j, o in enumerate(OUTS):
        d = df_in.dropna(subset=[o]).copy()
        cols_X = [np.ones(len(d)), d['lnGDP'].to_numpy(float), d['IW_Sec'].to_numpy(float), d['IW_Self'].to_numpy(float)]
        if rank_partial:
            cols_X = [np.ones(len(d)), rankdata(d['lnGDP']), rankdata(d['IW_Sec']), rankdata(d['IW_Self'])]
        k_ctrl = 3
        if use_regions:
            reg_dum = pd.get_dummies(d['Region_use'], drop_first=True, dtype=float)
            reg_dum = reg_dum.loc[:, reg_dum.sum(axis=0) > 0]
            cols_X.extend([reg_dum[c].to_numpy(float) for c in reg_dum.columns])
            k_ctrl += reg_dum.shape[1]
        X = np.column_stack(cols_X)
        y_raw = rankdata(d[o].to_numpy(float)) if rank_partial else d[o].to_numpy(float)
        ey = resid(y_raw, X)
        df_deg = len(d) - k_ctrl - 2
        for i, pr in enumerate(PREDS):
            x_raw = rankdata(d[pr].to_numpy(float)) if rank_partial else d[pr].to_numpy(float)
            ex = resid(x_raw, X)
            r = np.corrcoef(ex, ey)[0, 1] if rank_partial else spearmanr(ex, ey).statistic
            mat_r[i, j] = r
            mat_p[i, j] = pval_from_r(r, df_deg)
    return mat_r, mat_p, bh_fdr(mat_p)

def fmt(mat_r, mat_p, mat_q):
    tab = pd.DataFrame(index=PREDS, columns=OUTS, dtype=str)
    for i, pr in enumerate(PREDS):
        for j, o in enumerate(OUTS):
            r, p, q = mat_r[i, j], mat_p[i, j], mat_q[i, j]
            mk = "✓✓" if q < 0.01 else ("✓ " if q < 0.05 else ("~ " if q < 0.10 else ("° " if p < 0.05 else "  ")))
            tab.loc[pr, o] = f"{r:+.2f}{mk}"
    return tab

for label, ur, rp in [
    ("1A. RESIDUAL SPEARMAN + BH-FDR (df = n - 5)", False, False),
    ("1B. STRICT RANK PARTIAL SPEARMAN + BH-FDR", False, True),
    ("2. 8-REGION FIXED EFFECTS (ht_region)", True, False),
]:
    r, p, q = run_block(m, use_regions=ur, rank_partial=rp)
    print(f"\n=== {label} ===")
    print(f"Nominal p<0.05: {(p<0.05).sum()} | BH-FDR q<0.05: {(q<0.05).sum()}")
    print(fmt(r, p, q).to_string())

if 'Wave' in pan.columns and {5, 6, 7}.issubset(set(pan['Wave'].unique())):
    print("\n=== 3. ORDER MASS RELIABILITY (W5 -> W6 -> W7) ===")
    print(f"W7 SD(IV)={w7['S_IV'].std():.3f}, SD(VIII)={w7['S_VIII'].std():.3f}, SD(Mass)={w7['Col4_Mass_Raw'].std():.3f}, SD(Pol)={w7['Col4_Pol_Raw'].std():.3f}, r(IV,VIII)={w7['S_IV'].corr(w7['S_VIII']):+.3f}")
    by_w = {w: pan[pan['Wave'] == w].set_index('Country') for w in [5, 6, 7]}
    for met in ['Col4_Mass_Raw', 'Col4_Mass_Ctr', 'Col4_Pol_Raw', 'Face_Y_Raw', 'Face_Y_Ctr']:
        parts = [f"W{a}->W{b}: r={by_w[a].loc[by_w[a].index.intersection(by_w[b].index), met].corr(by_w[b].loc[by_w[a].index.intersection(by_w[b].index), met]):+.2f}" for a, b in [(5,6),(6,7),(5,7)]]
        print(f"  {met:15s} | " + " | ".join(parts))

print("\n=== 4. JOINT OLS: S_IV + S_VIII SIMULTANEOUSLY BEYOND lnGDP + IW ===")
for o in OUTS:
    d = m.dropna(subset=[o]).copy()
    X = np.column_stack([
        np.ones(len(d)),
        (d['lnGDP'] - d['lnGDP'].mean()) / d['lnGDP'].std(),
        (d['IW_Sec'] - d['IW_Sec'].mean()) / d['IW_Sec'].std(),
        (d['IW_Self'] - d['IW_Self'].mean()) / d['IW_Self'].std(),
        (d['S_IV'] - d['S_IV'].mean()) / d['S_IV'].std(),
        (d['S_VIII'] - d['S_VIII'].mean()) / d['S_VIII'].std(),
    ])
    y = (d[o] - d[o].mean()) / d[o].std()
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    df_deg = len(d) - X.shape[1]
    s2 = np.sum((y - X @ beta)**2) / df_deg
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    p_iv   = 2 * (1 - t_dist.cdf(abs(beta[4] / se[4]), df_deg))
    p_viii = 2 * (1 - t_dist.cdf(abs(beta[5] / se[5]), df_deg))
    print(f"  {o:10s} (N={len(d):2d}): beta(IV)={beta[4]:+.2f} (p={p_iv:.3f}) | beta(VIII)={beta[5]:+.2f} (p={p_viii:.3f})")
