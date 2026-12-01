# -*- coding: utf-8 -*-
"""
03_diagnose_sector_VI.py
Item-level diagnostic breakdown of Sector VI (Applied Rationalism),
work-ethic/mastery candidates (Q5, Q9, Q10, Q14), and religious anchors on WVS-7 + QoG (~2022).
"""
import os, zipfile
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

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

def load_wvs7(use_cols):
    csv_p = find_file(['WVS_Cross-National_Wave_7_csv_v6_0.csv', 'WVS_Cross-National_Wave_7_csv_v6_1.csv'], required=False)
    if csv_p:
        hdr = pd.read_csv(csv_p, nrows=0).columns.tolist()
        return pd.read_csv(csv_p, usecols=[c for c in use_cols if c in hdr], low_memory=False)
    zip_p = find_file(['F00011356-WVS_Cross-National_Wave_7_csv_v6_0.zip', 'F00011356-WVS_Cross-National_Wave_7_csv_v6_1.zip'], required=True)
    with zipfile.ZipFile(zip_p) as zf:
        csv_name = [n for n in zf.namelist() if n.lower().endswith('.csv')][0]
        with zf.open(csv_name) as f:
            hdr = pd.read_csv(f, nrows=0).columns.tolist()
        with zf.open(csv_name) as f:
            return pd.read_csv(f, usecols=[c for c in use_cols if c in hdr], low_memory=False)

Q_VI_63   = ['Q44', 'Q158', 'Q159', 'Q163', 'Q160', 'Q100']
Q_VI_ADD  = ['Q162', 'Q169', 'Q75']
Q_MASTERY = ['Q5', 'Q9', 'Q10', 'Q14']
Q_RELIG   = ['Q6', 'Q15', 'Q164', 'Q174']
ALL_Q = Q_VI_63 + Q_VI_ADD + Q_MASTERY + Q_RELIG

df = load_wvs7(['B_COUNTRY_ALPHA', 'W_WEIGHT'] + ALL_Q)
df['Country'] = df['B_COUNTRY_ALPHA'].astype(str).str.strip().str.upper()
df['W_WEIGHT'] = pd.to_numeric(df['W_WEIGHT'], errors='coerce').fillna(1.0).clip(lower=0.01)
for c in ALL_Q:
    if c in df.columns:
        df[c] = pd.to_numeric(df[c], errors='coerce')
        df.loc[df[c] < 0, c] = np.nan

def lik(lo, hi, rev=False):
    def f(s):
        v = s.clip(lo, hi)
        return (hi - v) / (hi - lo) if rev else (v - lo) / (hi - lo)
    return f

z = lambda s: (s - s.mean()) / s.std()

items = pd.DataFrame({
    'Q44_TechFuture':   lik(1, 3, True)(df['Q44']),
    'Q158_TechComfort': lik(1, 10, False)(df['Q158']),
    'Q159_TechOpport':  lik(1, 10, False)(df['Q159']),
    'Q163_TechBetter':  lik(1, 10, False)(df['Q163']),
    'Q160_SciVsFaith':  lik(1, 10, True)(df['Q160']),
    'Q100_ProfOrg':     lik(0, 2, False)(df['Q100']),
    'Q162_SciDaily':    lik(1, 10, True)(df['Q162']),
    'Q169_SciVsRelig':  lik(1, 4, False)(df['Q169']),
    'Q75_ConfUniv':     lik(1, 4, True)(df['Q75']),
    'Q5_WorkImp':       lik(1, 4, True)(df['Q5']),
    'Q9_HardWork':      lik(1, 2, True)(df['Q9']),
    'Q10_Responsib':    lik(1, 2, True)(df['Q10']),
    'Q14_Persever':     lik(1, 2, True)(df['Q14']),
    'Q164_GodImp':      lik(1, 10, False)(df['Q164']),
    'Q6_ReligImp':      lik(1, 4, True)(df['Q6']),
    'Q15_ReligChild':   lik(1, 2, True)(df['Q15']),
    'Q174_ReligDoGood': (df['Q174'] == 2).where(df['Q174'].isin([1, 2])).astype(float),
}, index=df.index)

z_it = items.apply(z)
z_it['VI_TechOpt4']      = z_it[['Q44_TechFuture', 'Q158_TechComfort', 'Q159_TechOpport', 'Q163_TechBetter']].mean(axis=1)
z_it['VI_AntiDogma2']    = z_it[['Q160_SciVsFaith', 'Q169_SciVsRelig']].mean(axis=1)
z_it['VI_Mastery4']      = z_it[['Q5_WorkImp', 'Q9_HardWork', 'Q10_Responsib', 'Q14_Persever']].mean(axis=1)
z_it['VI_Mastery_Clean'] = z_it[['Q10_Responsib', 'Q14_Persever']].mean(axis=1)
z_it['III_GodRelig3']    = z_it[['Q164_GodImp', 'Q6_ReligImp', 'Q15_ReligChild']].mean(axis=1)
z_it['Country'] = df['Country']
z_it['W'] = df['W_WEIGHT']

def wmean(g):
    w = g['W'].to_numpy(float)
    out = {}
    for c in g.columns:
        if c in ('Country', 'W'):
            continue
        v = g[c].to_numpy(float)
        ok = np.isfinite(v) & np.isfinite(w)
        out[c] = np.average(v[ok], weights=w[ok]) if ok.sum() >= 30 else np.nan
    return pd.Series(out)

ctry = z_it.groupby('Country', sort=True).apply(wmean, include_groups=False).reset_index()
pan = pd.read_csv(find_file(['wvs7_63q_country_scores.csv', 'Cube_WVS_Panel_W5_W6_W7_FIXED.csv']))
if not {'IW_Sec', 'IW_Self'}.issubset(pan.columns):
    aux = pd.read_csv(find_file(['Cube_WVS_Panel_W5_W6_W7.csv']))
    take = [c for c in ['IW_Sec', 'IW_Self', 'GDP_W7'] if c in aux.columns and c not in pan.columns]
    if take:
        pan = pan.merge(aux[['Country', 'Wave'] + take].drop_duplicates(['Country', 'Wave']), on=['Country', 'Wave'], how='left')
w7 = pan[pan['Wave'] == 7].copy() if 'Wave' in pan.columns else pan.copy()

qog = pd.read_csv(find_file(['qog_std_cs_jan26.csv']), low_memory=False)
ext = pd.DataFrame({
    'Country':  qog['ccodealp'].astype(str).str.strip().str.upper(),
    'Hom_log':  np.log(pd.to_numeric(qog['wdi_homicides'], errors='coerce').where(lambda s: s > 0)),
    'Gini':     pd.to_numeric(qog['wdi_gini'], errors='coerce'),
    'AntiCorr': pd.to_numeric(qog['wbgi_cce'], errors='coerce'),
    'RuleLaw':  pd.to_numeric(qog['wbgi_rle'], errors='coerce'),
    'Freedoms': pd.to_numeric(qog['wbgi_vae'], errors='coerce'),
    'LibDem':   pd.to_numeric(qog['vdem_libdem'], errors='coerce'),
})
gdp_q = next((c for c in ['wdi_gdpcappppcon2017', 'wdi_gdpcapcon2015', 'wdi_gdpcappppcur', 'mad_gdppc'] if c in qog.columns), None)
ext['GDP_QoG'] = pd.to_numeric(qog[gdp_q], errors='coerce') if gdp_q else np.nan

m = w7.merge(ctry, on='Country', how='inner').merge(ext, on='Country', how='inner')
m['GDP_use'] = m['GDP_W7'].fillna(m['GDP_QoG']) if 'GDP_W7' in m.columns else m['GDP_QoG']
m['lnGDP'] = np.log(m['GDP_use'].where(m['GDP_use'] > 0))
m = m.dropna(subset=['lnGDP', 'IW_Sec', 'IW_Self']).copy()

def resid(y, X):
    return y - X @ np.linalg.lstsq(X, y, rcond=None)[0]

TEST_VARS = [
    'S_VI', 'VI_TechOpt4', 'Q44_TechFuture', 'Q158_TechComfort', 'Q159_TechOpport', 'Q163_TechBetter',
    'VI_AntiDogma2', 'Q160_SciVsFaith', 'Q169_SciVsRelig', 'Q162_SciDaily', 'Q100_ProfOrg', 'Q75_ConfUniv',
    'VI_Mastery4', 'VI_Mastery_Clean', 'Q5_WorkImp', 'Q9_HardWork', 'Q10_Responsib', 'Q14_Persever',
]
OUTS = ['Hom_log', 'Gini', 'AntiCorr', 'RuleLaw', 'Freedoms', 'LibDem']
tab = pd.DataFrame(index=TEST_VARS, columns=OUTS + ['Uniq%'], dtype=str)
for v in TEST_VARS:
    dv = m.dropna(subset=[v])
    Xv = np.column_stack([np.ones(len(dv)), dv['lnGDP'], dv['IW_Sec'], dv['IW_Self']])
    yv = dv[v].to_numpy(float)
    r2 = 1.0 - np.var(resid(yv, Xv)) / np.var(yv)
    tab.loc[v, 'Uniq%'] = f"{(1-r2)*100:4.1f}%"
    for o in OUTS:
        do = dv.dropna(subset=[o])
        Xo = np.column_stack([np.ones(len(do)), do['lnGDP'], do['IW_Sec'], do['IW_Self']])
        res = spearmanr(resid(do[v].to_numpy(float), Xo), resid(do[o].to_numpy(float), Xo))
        st = '**' if res.pvalue < 0.01 else ('*' if res.pvalue < 0.05 else '  ')
        tab.loc[v, o] = f"{res.statistic:+.2f}{st}"

print(tab.to_string())
