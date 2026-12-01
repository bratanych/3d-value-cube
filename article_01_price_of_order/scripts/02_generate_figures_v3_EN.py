# -*- coding: utf-8 -*-
"""
02_generate_figures_v3_EN.py
Reproduces Figure 1 and Figure 2 for Article #1 (300 DPI).
Works directly with data/processed/wvs7_63q_country_scores.csv + data/raw/qog_std_cs_jan26.csv.
"""
import os
import numpy as np
import pandas as pd
from scipy.stats import spearmanr, t as t_dist
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'axes.edgecolor': '#333333',
    'axes.linewidth': 0.8,
    'figure.facecolor': '#FFFFFF',
    'axes.facecolor': '#FAFAFA',
})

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

w7 = pan[pan['Wave'] == 7].copy() if 'Wave' in pan.columns else pan.copy()

W6 = ['S_III', 'S_IV', 'S_V', 'S_VI', 'S_VII', 'S_VIII']
mean6 = w7[W6].mean(axis=1)
for c in W6:
    w7['C_' + c[2:]] = w7[c] - mean6

w7['Col4_Mass_Raw'] = (w7['S_IV'] + w7['S_VIII']) / 2
w7['Col4_Mass_Ctr'] = (w7['C_IV'] + w7['C_VIII']) / 2
w7['Col4_Pol_Raw']  = w7['S_VIII'] - w7['S_IV']
w7['Face_Y_Raw']    = (w7['S_IV'] + w7['S_VI'] + w7['S_VIII']) / 3
w7['Face_Y_Ctr']    = (w7['C_IV'] + w7['C_VI'] + w7['C_VIII']) / 3

qog = pd.read_csv(find_file(['qog_std_cs_jan26.csv']), low_memory=False)
gdp_q = next((c for c in ['wdi_gdpcappppcon2017', 'wdi_gdpcapcon2015', 'wdi_gdpcappppcur', 'mad_gdppc'] if c in qog.columns), None)
ext = pd.DataFrame({
    'Country':    qog['ccodealp'].astype(str).str.strip().str.upper(),
    'Less_Hom':  -np.log(pd.to_numeric(qog['wdi_homicides'], errors='coerce').where(lambda s: s > 0)),
    'Less_Gini': -pd.to_numeric(qog['wdi_gini'], errors='coerce'),
    'AntiCorr':   pd.to_numeric(qog['wbgi_cce'], errors='coerce'),
    'RuleLaw':    pd.to_numeric(qog['wbgi_rle'], errors='coerce'),
    'Freedoms':   pd.to_numeric(qog['wbgi_vae'], errors='coerce'),
    'LibDem':     pd.to_numeric(qog['vdem_libdem'], errors='coerce'),
    'GDP_QoG':    pd.to_numeric(qog[gdp_q], errors='coerce') if gdp_q else np.nan,
})

m = w7.merge(ext, on='Country', how='inner')
m['GDP_use'] = m['GDP_W7'].fillna(m['GDP_QoG']) if 'GDP_W7' in m.columns else m['GDP_QoG']
m['lnGDP'] = np.log(m['GDP_use'].where(m['GDP_use'] > 0))
m = m.dropna(subset=['lnGDP', 'IW_Sec', 'IW_Self']).copy()

def resid(y, X):
    return y - X @ np.linalg.lstsq(X, y, rcond=None)[0]

def pval_from_r(r, df):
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

# --- FIGURE 1 ---
fig = plt.figure(figsize=(16.2, 7.2), dpi=300)
gs = fig.add_gridspec(1, 2, width_ratios=[1.04, 1.32], wspace=0.18)

ax1 = fig.add_subplot(gs[0], projection='3d')
ax1.set_facecolor('#FFFFFF')
ax1.grid(False)
ax1.set_axis_off()

y_plus_face = [[[-1, 1, -1], [1, 1, -1], [1, 1, 1], [-1, 1, 1]]]
ax1.add_collection3d(Poly3DCollection(y_plus_face, facecolors='#1F6F8B', alpha=0.11, edgecolors='none'))

for s in [-1, 1]:
    for t in [-1, 1]:
        ax1.plot([-1, 1], [s, s], [t, t], color='#AEB7C2', lw=1.0)
        ax1.plot([s, s], [-1, 1], [t, t], color='#AEB7C2', lw=1.0)
        ax1.plot([s, s], [t, t], [-1, 1], color='#AEB7C2', lw=1.0)

ax1.plot([1, 1], [1, 1], [-1, 1], color='#B83B5E', lw=3.6, zorder=10)

nodes = {
    'I\nImpulse':               (-1, -1, -1, '#9E9E9E', 'o', 75,  False, (-0.30, -0.10, -0.15)),
    'II\nGain':                 (-1,  1, -1, '#9E9E9E', 'o', 75,  False, ( 0.05,  0.22, -0.22)),
    'III\nCanon':               ( 1, -1, -1, '#D97706', 'o', 120, True,  ( 0.16, -0.25, -0.34)),
    'IV\nState\nMachine':       ( 1,  1, -1, '#B83B5E', 's', 145, True,  ( 0.44,  0.22, -0.14)),
    'V\nAutonomy':              (-1, -1,  1, '#2E86AB', 'o', 120, True,  (-0.36, -0.12,  0.18)),
    'VI\nApplied\nRationalism': (-1,  1,  1, '#1F6F8B', 's', 145, True,  (-0.14,  0.20,  0.40)),
    'VII\nEmpathy':             ( 1, -1,  1, '#2A9D8F', 'o', 120, True,  (-0.10, -0.38,  0.26)),
    'VIII\nLaw':                ( 1,  1,  1, '#145374', 's', 165, True,  ( 0.34,  0.18,  0.20)),
}

for lbl, (x, y, z, col, mk, sz, active, (dx, dy, dz)) in nodes.items():
    ax1.scatter([x], [y], [z], color=col, marker=mk, s=sz,
                edgecolors='#222222' if active else '#777777',
                linewidths=1.1 if active else 0.8, alpha=0.96 if active else 0.50, zorder=12)
    ax1.text(x + dx, y + dy, z + dz, lbl,
             fontsize=8.3 if active else 7.5,
             fontweight='bold' if active else 'normal',
             color='#1A1A1A' if active else '#777777',
             ha='center', va='center')

ax1.quiver(-0.92, -1.35, -1.30, 1.55, 0, 0, color='#333333', lw=1.4, arrow_length_ratio=0.10)
ax1.text(-0.85, -1.62, -1.56, 'Axis X:\nIndividual → Collective', fontsize=8.0, fontweight='bold', color='#333333', ha='center', va='top')

ax1.quiver(1.34, -0.82, -1.34, 0, 1.42, 0, color='#1F6F8B', lw=1.4, arrow_length_ratio=0.11)
ax1.text(1.66, 0.12, -1.54, 'Axis Y:\nSpontaneous →\nRational', fontsize=8.0, fontweight='bold', color='#1F6F8B', ha='center', va='center')

ax1.quiver(-1.38, -1.18, -0.85, 0, 0, 1.70, color='#145374', lw=1.4, arrow_length_ratio=0.10)
ax1.text(-1.54, -1.22, 0.05, 'Axis Z:\nClosed →\nHarmonized', fontsize=8.0, fontweight='bold', color='#145374', ha='right', va='center')

ax1.view_init(elev=19, azim=-34)
ax1.set_xlim(-2.30, 1.82); ax1.set_ylim(-1.95, 1.88); ax1.set_zlim(-1.78, 1.72)
ax1.set_title('A. 3D Value Cube Architecture & WVS-7 Working Contour', fontsize=11.3, fontweight='bold', pad=6, color='#111111')

ax2 = fig.add_subplot(gs[1])
ax2.axhline(0, color='#666666', lw=0.9, ls='--', zorder=1)
ax2.axvline(0, color='#666666', lw=0.9, ls='--', zorder=1)

vmin_vi, vmax_vi = w7['S_VI'].quantile(0.05), w7['S_VI'].quantile(0.95)
sc = ax2.scatter(w7['Col4_Mass_Raw'], w7['Col4_Pol_Raw'],
                 c=w7['S_VI'], cmap='YlGnBu', vmin=vmin_vi, vmax=vmax_vi,
                 s=64, edgecolors='#222222', linewidths=0.65, alpha=0.92, zorder=4)

anchors = {
    'DEU': ('Germany',     (-0.024, -0.025)),
    'JPN': ('Japan',       ( 0.018, -0.005)),
    'NLD': ('Netherlands', ( 0.018, -0.035)),
    'USA': ('USA',         ( 0.024,  0.025)),
    'TWN': ('Taiwan',      (-0.022,  0.048)),
    'UKR': ('Ukraine',     (-0.022,  0.042)),
    'RUS': ('Russia',      ( 0.024, -0.055)),
    'CHN': ('China',       ( 0.016,  0.048)),
    'TJK': ('Tajikistan',  (-0.018,  0.055)),
    'VNM': ('Vietnam',     (-0.020,  0.015)),
    'MEX': ('Mexico',      ( 0.016, -0.045)),
    'BRA': ('Brazil',      ( 0.018,  0.025)),
    'TUR': ('Turkey',      (-0.016, -0.065)),
    'KOR': ('S. Korea',    (-0.015,  0.068)),
    'IRN': ('Iran',        ( 0.016, -0.050)),
}

if {'UKR', 'RUS'}.issubset(set(w7['Country'])):
    u = w7[w7['Country'] == 'UKR'].iloc[0]
    r = w7[w7['Country'] == 'RUS'].iloc[0]
    ax2.plot([u['Col4_Mass_Raw'], r['Col4_Mass_Raw']],
             [u['Col4_Pol_Raw'],  r['Col4_Pol_Raw']],
             color='#B83B5E', lw=1.4, ls=':', zorder=3)

for iso, (en_name, (dx, dy)) in anchors.items():
    sub = w7[w7['Country'] == iso]
    if len(sub) == 0:
        continue
    row = sub.iloc[0]
    ax2.scatter([row['Col4_Mass_Raw']], [row['Col4_Pol_Raw']],
                s=94, facecolors='none', edgecolors='#111111', linewidths=1.35, zorder=5)
    ha = 'right' if dx < 0 else 'left'
    ax2.annotate(en_name,
                 xy=(row['Col4_Mass_Raw'], row['Col4_Pol_Raw']),
                 xytext=(row['Col4_Mass_Raw'] + dx, row['Col4_Pol_Raw'] + dy),
                 fontsize=8.4, fontweight='bold' if iso in ('DEU','CHN','TJK','MEX','UKR','RUS','JPN') else 'normal',
                 color='#111111', ha=ha, va='center',
                 arrowprops=dict(arrowstyle='-', color='#777777', lw=0.65),
                 bbox=dict(boxstyle='round,pad=0.10', facecolor='#FAFAFA', edgecolor='none', alpha=0.78),
                 zorder=6)

ax2.set_xlim(-0.295, 0.305)
ax2.set_ylim(-1.06, 1.16)

ax2.text(0.985, 0.980, 'Dense Legal Order\n(high mass + law VIII)', transform=ax2.transAxes,
         fontsize=7.9, color='#145374', ha='right', va='top', style='italic')
ax2.text(0.985, 0.020, 'Coercive Vertical\n(high mass + coercion IV)', transform=ax2.transAxes,
         fontsize=7.9, color='#8E243B', ha='right', va='bottom', style='italic')
ax2.text(0.015, 0.020, 'Thinned Framework\n(low mass + legal deficit)', transform=ax2.transAxes,
         fontsize=7.9, color='#666666', ha='left', va='bottom', style='italic')
ax2.text(0.015, 0.980, 'Light Legal Contour\n(low mass + law VIII)', transform=ax2.transAxes,
         fontsize=7.9, color='#2E6F7E', ha='left', va='top', style='italic')

cbar = plt.colorbar(sc, ax=ax2, pad=0.02, fraction=0.036)
cbar.set_label('Sector VI: Applied Rationalism (Z-score)', fontsize=8.4, color='#333333')
cbar.ax.tick_params(labelsize=8)

ax2.set_xlabel('Order Mass: Mean of Sectors IV & VIII  [Z-scores]', fontsize=9.4, fontweight='bold', color='#222222')
ax2.set_ylabel('Order Polarization: Law (VIII) minus Coercion (IV)', fontsize=9.4, fontweight='bold', color='#222222')
ax2.set_title('B. 65 WVS-7 Countries in Order Column Space', fontsize=11.3, fontweight='bold', pad=10, color='#111111')
ax2.grid(True, color='#E5E5E5', lw=0.6, zorder=0)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)

fig.suptitle('Figure 1. Three-Dimensional Value Geometry Separates Social Order into Mass and Direction',
             fontsize=12.8, fontweight='bold', y=0.98, color='#111111')
fig.text(0.5, -0.005,
         'Panel A: Squares mark the Rational Face (IV, VI, VIII); red vertical marks the Order Column; grey nodes mark the survey distortion zone (I, II).\n'
         'Panel B: 63-item cross-wave WVS-7 core (N = 65 countries, linear Z-scores). Horizontal spread (SD = 0.13) is 3× narrower than vertical (SD = 0.42)\n'
         'due to negative IV–VIII correlation (r = −0.42), yet replicates over 15 years (r = +0.71). Dotted line links Ukraine and Russia.',
         ha='center', fontsize=7.9, color='#555555')

plt.savefig('Fig1_Article1_Cube_and_OrderSpace_v3_EN.png', dpi=300, bbox_inches='tight', pad_inches=0.25, facecolor='#FFFFFF')
plt.close(fig)

# --- FIGURE 2 ---
OUTS = [
    ('Less_Hom',  'Lower\nHomicides\n(−ln, WDI)'),
    ('Less_Gini', 'Lower\nInequality\n(−Gini, WDI)'),
    ('AntiCorr',  'Control of\nCorruption\n(WGI)'),
    ('RuleLaw',   'Rule of\nLaw\n(WGI)'),
    ('Freedoms',  'Voice &\nAccountability\n(WGI)'),
    ('LibDem',    'Liberal\nDemocracy\n(V-Dem)'),
]

ROWS = [
    ('Col4_Mass_Raw', 'Order Mass (mean of IV & VIII)'),
    ('Col4_Mass_Ctr', 'Order Mass (relative profile)'),
    ('Col4_Pol_Raw',  'Order Polarization (Law VIII minus IV)'),
    ('Face_Y_Raw',    'Rational Face (mean of IV, VI & VIII)'),
    ('Face_Y_Ctr',    'Relative Rationality Axis (Y)'),
    ('S_III',         'Sector III — Canon & Closed Circle'),
    ('S_IV',          'Sector IV — State Machine / Coercion'),
    ('S_V',           'Sector V — Free Autonomy'),
    ('S_VI',          'Sector VI — Applied Rationalism'),
    ('S_VII',         'Sector VII — Universal Empathy'),
    ('S_VIII',        'Sector VIII — Rule-of-Law State'),
]

mat_r = np.zeros((len(ROWS), len(OUTS)))
mat_p = np.ones((len(ROWS), len(OUTS)))
n_list = []

for j, (out_col, _) in enumerate(OUTS):
    d_o = m.dropna(subset=[out_col])
    n_list.append(len(d_o))
    Xc = np.column_stack([np.ones(len(d_o)), d_o['lnGDP'], d_o['IW_Sec'], d_o['IW_Self']])
    ey = resid(d_o[out_col].to_numpy(float), Xc)
    df_deg = len(d_o) - 5
    for i, (pred_col, _) in enumerate(ROWS):
        ex = resid(d_o[pred_col].to_numpy(float), Xc)
        r = spearmanr(ex, ey).statistic
        mat_r[i, j] = r
        mat_p[i, j] = pval_from_r(r, df_deg)

mat_q = bh_fdr(mat_p)

fig2, ax = plt.subplots(figsize=(12.8, 7.9), dpi=300)
im = ax.imshow(mat_r, cmap='RdBu', vmin=-0.60, vmax=0.60, aspect='auto')

ax.axhline(4.5, color='#111111', lw=2.3)
ax.axvline(1.5, color='#111111', lw=1.4, ls='--')

for i in range(len(ROWS)):
    for j in range(len(OUTS)):
        r, q = mat_r[i, j], mat_q[i, j]
        mk = '✓✓' if q < 0.01 else ('✓' if q < 0.05 else ('~' if q < 0.10 else ''))
        txt = f"{r:+.2f}{mk}"
        is_fdr = q < 0.05
        txt_col = '#FFFFFF' if abs(r) >= 0.33 else ('#111111' if q < 0.10 else '#555555')
        ax.text(j, i, txt, ha='center', va='center',
                fontsize=9.4 if is_fdr else 8.7,
                fontweight='bold' if is_fdr else 'normal',
                color=txt_col)

x_labels = [f"{lbl}\nN={n}" for (_, lbl), n in zip(OUTS, n_list)]
y_labels = [lbl for _, lbl in ROWS]

ax.set_xticks(range(len(OUTS)))
ax.set_xticklabels(x_labels, fontsize=8.8, fontweight='bold', color='#222222')
ax.xaxis.tick_top()

ax.set_yticks(range(len(ROWS)))
ax.set_yticklabels(y_labels, fontsize=9.2, color='#1A1A1A')
for idx in range(5):
    ax.get_yticklabels()[idx].set_fontweight('bold')

ax.text(5.65, 2.0, 'Composite\nCoordinates\n(linear combos\nof lower block)', fontsize=8.3, fontweight='bold', color='#145374', va='center', ha='left')
ax.text(5.65, 7.5, 'Six Working\nSectors\n(III–VIII)', fontsize=8.4, fontweight='bold', color='#444444', va='center', ha='left')

ax.set_xticks(np.arange(-0.5, len(OUTS), 1), minor=True)
ax.set_yticks(np.arange(-0.5, len(ROWS), 1), minor=True)
ax.grid(which='minor', color='#FFFFFF', linestyle='-', linewidth=1.6)
ax.tick_params(which='minor', bottom=False, left=False, top=False)
ax.tick_params(which='major', length=0, pad=6)

cbar2 = plt.colorbar(im, ax=ax, pad=0.15, fraction=0.032)
cbar2.set_label('Residual Spearman ρ  (← worse outcome  |  better outcome →)', fontsize=8.8, color='#333333')

fig2.suptitle('Figure 2. External Test: Value Cube Coordinates vs. QoG Outcomes (~2022) Beyond GDP & Inglehart',
              fontsize=12.0, fontweight='bold', y=1.06, color='#111111')
fig2.text(0.5, -0.035,
          'Note: Spearman rank correlation on OLS residuals after controlling for ln(GDP per capita) and both Inglehart–Welzel axes (df = n − 5).\n'
          'Homicide and Gini signs are flipped so blue (+) consistently indicates better outcomes and red (−) worse outcomes. Benjamini–Hochberg FDR\n'
          '(66 tests): ✓✓ q < 0.01; ✓ q < 0.05; ~ q < 0.10. Top 5 rows are linear combinations of the six sectors below, not independent tests.',
          ha='center', fontsize=7.9, color='#555555')

plt.savefig('Fig2_Article1_QoG_Partial_Heatmap_v3_EN.png', dpi=300, bbox_inches='tight', facecolor='#FFFFFF')
plt.close(fig2)
print("Saved: Fig1_Article1_Cube_and_OrderSpace_v3_EN.png & Fig2_Article1_QoG_Partial_Heatmap_v3_EN.png")
