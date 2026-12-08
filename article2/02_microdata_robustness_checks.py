#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Article 2 — Microdata Robustness & Zero-Overlap Verification Script
===================================================================
Reproduces all microdata-level checks reported in Article 2:
  Block 1: Zero-overlap item audits:
           - Clean Uz Moral Tightness (8 moral items excluding Q181, Q182, Q184, Q185)
           - Stripped 6-sector Cube (40 of 55 items excluding all 14 items shared with Inglehart–Welzel)
  Block 2: Direct threat & insecurity checks (zero-order and controlling for ln GDP):
           - Hofstede UAI vs. WVS-7 neighborhood safety (Q131), financial dissatisfaction (Q50),
             life dissatisfaction (Q49), unhappiness (Q46), and war/job/terror worries
           - European ESS Security vs. ESS interpersonal distrust, financial strain, fear in the dark,
             life dissatisfaction, distrust in courts/police, and reported crime victimization
  Block 3: Range-restriction audit for Coercive Order (S_IV) and Legal Order (S_VIII)
           in Europe (ESS ∩ Joint EVS/WVS) vs. Global WVS-7
  Block 4: Power + Achievement (raw and ipsatized) vs. Legal Order (S_VIII),
           same-wave (WVS W5–W6, N=74) and cross-wave lag (N=50), controlling for ln(GDP) and Inglehart

Usage:
  1. Place downloaded raw survey archives/CSVs in ./raw_data/ (see README.md for official links):
     - F00011356-WVS_Cross-National_Wave_7_csv_v6_0.zip  (WVS Wave 7 v6.0)
     - ESS8*.zip                                         (ESS Rounds 8–11 integrated CSV/ZIP)
     - Cube_EVS_WVS_Joint_92.csv                         (optional: Joint EVS/WVS country aggregates)
     - QoG Standard Cross-Section CSV                    (optional: for external GDP/macro checks)
  2. Run:
     python 02_microdata_robustness_checks.py
"""
import os
import glob
import zipfile
import numpy as np
import pandas as pd
from scipy.spatial import procrustes
from scipy.stats import pearsonr, t as tdist

SEARCH_DIRS = [
    ".",
    "data",
    "raw_data",
    "/content",
    "/content/drive/MyDrive/Matvey",
    "/content/drive/MyDrive",
]

def find_file(patterns, required=True):
    if isinstance(patterns, str):
        patterns = [patterns]
    for root in SEARCH_DIRS:
        if not os.path.isdir(root):
            continue
        for pat in patterns:
            direct = os.path.join(root, pat)
            if os.path.exists(direct):
                return direct
            hits = glob.glob(os.path.join(root, pat))
            if hits:
                return sorted(hits)[0]
    if required:
        raise FileNotFoundError(
            f"Required file not found: {patterns}. "
            f"See README.md for official download instructions and place raw files in ./raw_data/."
        )
    return None

def open_csv_any(path, **kwargs):
    if path.lower().endswith(".zip"):
        with zipfile.ZipFile(path, "r") as zf:
            csvs = [
                m for m in zf.infolist()
                if m.filename.lower().endswith(".csv") and "__macosx" not in m.filename.lower()
            ]
            target = max(csvs, key=lambda m: m.file_size).filename
        with zipfile.ZipFile(path, "r") as zf:
            with zf.open(target) as f:
                first = f.readline().decode("utf-8", errors="ignore")
        sep = ";" if first.count(";") > first.count(",") else ","
        with zipfile.ZipFile(path, "r") as zf:
            with zf.open(target) as f:
                return pd.read_csv(f, sep=sep, **kwargs)
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        first = f.readline()
    sep = ";" if first.count(";") > first.count(",") else ","
    return pd.read_csv(path, sep=sep, **kwargs)

def r2_adj_ang(df_in, y_col, x_cols):
    sub = df_in[[y_col] + x_cols].dropna()
    n, k = len(sub), len(x_cols)
    if n < k + 3:
        return n, np.nan, np.nan, np.nan, np.nan
    X = np.column_stack([np.ones(n), sub[x_cols].to_numpy(float)])
    y = sub[y_col].to_numpy(float)
    r2 = 1.0 - np.var(y - X @ np.linalg.lstsq(X, y, rcond=None)[0]) / np.var(y)
    adj = 1.0 - (1.0 - r2) * (n - 1) / (n - k - 1)
    a_r2  = float(np.degrees(np.arccos(np.sqrt(np.clip(r2,  0.0, 1.0)))))
    a_adj = float(np.degrees(np.arccos(np.sqrt(np.clip(adj, 0.0, 1.0)))))
    return n, float(r2), float(adj), a_r2, a_adj

def partial_r(df_in, x_col, y_col, ctrl_cols):
    if isinstance(ctrl_cols, str):
        ctrl_cols = [ctrl_cols]
    sub = df_in[[x_col, y_col] + ctrl_cols].dropna()
    n, k = len(sub), len(ctrl_cols)
    C = np.column_stack([np.ones(n), sub[ctrl_cols].to_numpy(float)])
    rx = sub[x_col].to_numpy(float) - C @ np.linalg.lstsq(C, sub[x_col].to_numpy(float), rcond=None)[0]
    ry = sub[y_col].to_numpy(float) - C @ np.linalg.lstsq(C, sub[y_col].to_numpy(float), rcond=None)[0]
    r = float(np.corrcoef(rx, ry)[0, 1])
    dof = n - 2 - k
    t_val = r * np.sqrt(dof / max(1e-12, 1.0 - r**2))
    p = float(2.0 * (1.0 - tdist.cdf(abs(t_val), dof)))
    return n, r, p

def lik(lo, hi, rev=False):
    def f(v):
        v = v.clip(lo, hi)
        return (hi - v) / (hi - lo) if rev else (v - lo) / (hi - lo)
    return f

def pick(*codes):
    return lambda v: v.isin(codes).astype(float).where(v.notna())

def pick_pair(d, c1, c2, *codes):
    has_any = d[[c1, c2]].notna().any(axis=1)
    return (d[c1].isin(codes) | d[c2].isin(codes)).astype(float).where(has_any)

def main():
    master  = pd.read_csv(find_file("Article2_Master_WVS7_AllMaps_CLEAN.csv"))
    pvq     = pd.read_csv(find_file("Article2_WVS_PVQ10_W5_W6.csv"))
    ess_c   = pd.read_csv(find_file("Article2_ESS_PVQ21_Countries.csv"))
    pvq74   = pvq.groupby("Country", as_index=False).mean(numeric_only=True)

    w7_path  = find_file(["F00011356-WVS_Cross-National_Wave_7_csv_v6_0.zip", "*WVS_Cross-National_Wave_7*.csv", "*WVS_Cross-National_Wave_7*.zip"])
    ess_path = find_file(["ESS8*.zip", "*ESS*PVQ*.csv", "*ESS8*.csv"])
    ev_path  = find_file("Cube_EVS_WVS_Joint_92.csv", required=False)

    # ==========================================================================
    # BLOCK 1. ZERO-OVERLAP ITEM AUDITS (Uz Clean 8Q + 40Q Cube without IW items)
    # ==========================================================================
    print("=" * 96)
    print("BLOCK 1. ZERO-OVERLAP AUDITS: CLEAN UZ (8Q) AND STRIPPED 6-SECTOR CUBE (40Q, NO IW ITEMS)")
    print("=" * 96)

    w7_hdr = set(open_csv_any(w7_path, nrows=0).columns)
    uz_clean_8 = ["Q177", "Q178", "Q179", "Q180", "Q183", "Q186", "Q187", "Q188"]
    uz_clean_7 = ["Q177", "Q178", "Q179", "Q180", "Q186", "Q187", "Q188"]

    # 40 working Cube items with zero overlap against canonical Inglehart-Welzel indices
    # Excluded 14 overlapping items: Q6, Q15, Q17, Q45, Q57, Q152-Q155, Q171, Q182, Q184, Q209, Q254
    cube_q_40 = [
        "Q27","Q242","Q29","Q31","Q19","Q21","Q23","Q26",                      # III (8/13)
        "Q151","Q65","Q69","Q74","Q235","Q237","Q245",                         # IV  (7/8)
        "Q11","Q96","Q48","Q185",                                              # V   (4/8)
        "Q44","Q158","Q159","Q160","Q163","Q100",                              # VI  (6/6)
        "Q12","Q16","Q101","Q99","Q61","Q62","Q63","Q111","Q156","Q157",       # VII (9/10)
        "Q181","Q238","Q250","Q243","Q246","Q249",                             # VIII(6/7)
    ]
    worry_q = ["Q131", "Q142", "Q146", "Q147", "Q148", "Q46", "Q47", "Q49", "Q50"]

    use_w7 = sorted(set(["B_COUNTRY_ALPHA", "W_WEIGHT"] + uz_clean_8 + cube_q_40 + worry_q) & w7_hdr)
    w7 = open_csv_any(w7_path, usecols=use_w7, low_memory=False)
    w7["Country"] = w7["B_COUNTRY_ALPHA"].astype(str).str.strip().str.upper()
    w7["W"]       = pd.to_numeric(w7["W_WEIGHT"], errors="coerce").fillna(1.0).clip(lower=0.01)

    for c in use_w7:
        if c not in ("B_COUNTRY_ALPHA", "W_WEIGHT"):
            s = pd.to_numeric(w7[c], errors="coerce").astype(float)
            s[s < 0] = np.nan
            w7[c] = s

    # --- 1A. Clean Uz (8Q and 7Q) ---
    uz_rows = []
    for ctry, g in w7.groupby("Country"):
        sds8 = [g[q].where((g[q] >= 1) & (g[q] <= 10)).std() for q in uz_clean_8 if q in g.columns and g[q].notna().sum() >= 100]
        sds7 = [g[q].where((g[q] >= 1) & (g[q] <= 10)).std() for q in uz_clean_7 if q in g.columns and g[q].notna().sum() >= 100]
        if len(sds8) >= 6:
            uz_rows.append({
                "Country": ctry,
                "Uz_NoOverlap_8Q": round(-float(np.mean(sds8)), 4),
                "Uz_NoOverlap_7Q": round(-float(np.mean(sds7)), 4),
            })
    m_uz = master.drop(columns=[c for c in ["Uz_NoOverlap_8Q", "Uz_NoOverlap_7Q"] if c in master.columns]).merge(
        pd.DataFrame(uz_rows), on="Country", how="left"
    )

    print("--- 1A. Clean Uz Moral Tightness (8Q without Q181, Q182, Q184, Q185; N=65) ---")
    print(f"Correlation Uz_12Q vs Uz_clean_8Q: r = {m_uz['Uz_Tightness'].corr(m_uz['Uz_NoOverlap_8Q']):+.3f}")
    print(f"Correlation Uz_clean_8Q vs Gelfand PDF (N=33): r = {m_uz['Uz_NoOverlap_8Q'].corr(m_uz['Gelfand_Tightness']):+.3f}")
    for col in ["S_III","S_IV","S_V","S_VI","S_VII","S_VIII","Order_Weight","Order_Pol","Rational_Face","Axis_Y_Rel"]:
        r12 = m_uz[col].corr(m_uz["Uz_Tightness"])
        r8  = m_uz[col].corr(m_uz["Uz_NoOverlap_8Q"])
        ang8 = np.degrees(np.arccos(np.clip(abs(r8), 0.0, 1.0)))
        print(f"  {col:15s}: Uz_12Q={r12:+.3f} | Uz_clean_8Q={r8:+.3f} ({ang8:4.1f}°)")

    # --- 1B. Stripped 40Q 6-Sector Cube (zero overlap with Inglehart-Welzel) ---
    clean_items = {
        "III":  pd.DataFrame({"Q27": lik(1,4,True)(w7["Q27"]), "Q242": lik(1,10)(w7["Q242"]),
                              "Q29": lik(1,4,True)(w7["Q29"]), "Q31": lik(1,4,True)(w7["Q31"]),
                              "Q19": lik(1,2,True)(w7["Q19"]), "Q21": lik(1,2,True)(w7["Q21"]),
                              "Q23": lik(1,2,True)(w7["Q23"]), "Q26": lik(1,2,True)(w7["Q26"])}, dtype=float),
        "IV":   pd.DataFrame({"Q151": lik(1,2,True)(w7["Q151"]), "Q65": lik(1,4,True)(w7["Q65"]),
                              "Q69": lik(1,4,True)(w7["Q69"]),  "Q74": lik(1,4,True)(w7["Q74"]),
                              "Q235": lik(1,4,True)(w7["Q235"]),"Q237": lik(1,4,True)(w7["Q237"]),
                              "Q245": lik(1,10)(w7["Q245"])}, dtype=float),
        "V":    pd.DataFrame({"Q11": lik(1,2,True)(w7["Q11"]), "Q96": lik(0,2)(w7["Q96"]),
                              "Q48": lik(1,10)(w7["Q48"]),     "Q185": lik(1,10)(w7["Q185"])}, dtype=float),
        "VI":   pd.DataFrame({"Q44": lik(1,3,True)(w7["Q44"]), "Q158": lik(1,10)(w7["Q158"]),
                              "Q159": lik(1,10)(w7["Q159"]),   "Q160": lik(1,10,True)(w7["Q160"]),
                              "Q163": lik(1,10)(w7["Q163"]),   "Q100": lik(0,2)(w7["Q100"])}, dtype=float),
        "VII":  pd.DataFrame({"Q12": lik(1,2,True)(w7["Q12"]), "Q16": lik(1,2,True)(w7["Q16"]),
                              "Q101": lik(0,2)(w7["Q101"]),    "Q99": lik(0,2)(w7["Q99"]),
                              "Q61": lik(1,4,True)(w7["Q61"]), "Q62": lik(1,4,True)(w7["Q62"]),
                              "Q63": lik(1,4,True)(w7["Q63"]), "Q111": pick(1)(w7["Q111"]),
                              "Q156_157": pick_pair(w7, "Q156", "Q157", 2)}, dtype=float),
        "VIII": pd.DataFrame({"Q181": lik(1,10,True)(w7["Q181"]), "Q238": lik(1,4,True)(w7["Q238"]),
                              "Q250": lik(1,10)(w7["Q250"]),      "Q243": lik(1,10)(w7["Q243"]),
                              "Q246": lik(1,10)(w7["Q246"]),      "Q249": lik(1,10)(w7["Q249"])}, dtype=float),
    }

    keep_c = pd.Series(True, index=w7.index)
    for X in clean_items.values():
        keep_c &= (X.notna().sum(axis=1) >= X.shape[1] / 2.0)

    cw = pd.DataFrame({"Country": w7.loc[keep_c, "Country"].values, "W": w7.loc[keep_c, "W"].values}, index=w7.index[keep_c])
    for k, X in clean_items.items():
        sub = X.loc[keep_c]
        Z = (sub - sub.mean()) / sub.std()
        cw["NoIW_" + k] = Z.mean(axis=1)

    c_rows = []
    for ctry, g in cw.groupby("Country"):
        if len(g) < 300:
            continue
        wt = g["W"].to_numpy(float)
        r = {"Country": ctry}
        for k in clean_items:
            v = g["NoIW_" + k].to_numpy(float)
            ok = np.isfinite(v) & np.isfinite(wt)
            r["NoIW_" + k] = round(float(np.average(v[ok], weights=wt[ok])), 4)
        c_rows.append(r)

    c_noiw = pd.DataFrame(c_rows)
    c_noiw["NoIW_Order_Weight"]  = (c_noiw["NoIW_IV"] + c_noiw["NoIW_VIII"]) / 2.0
    c_noiw["NoIW_Order_Pol"]     = c_noiw["NoIW_VIII"] - c_noiw["NoIW_IV"]
    c_noiw["NoIW_Rational_Face"] = (c_noiw["NoIW_IV"] + c_noiw["NoIW_VI"] + c_noiw["NoIW_VIII"]) / 3.0
    c_noiw["NoIW_Axis_Y_Rel"]    = c_noiw["NoIW_Rational_Face"] - (c_noiw["NoIW_III"] + c_noiw["NoIW_V"] + c_noiw["NoIW_VII"]) / 3.0
    c_noiw["NoIW_X_u6"]          = (c_noiw["NoIW_VII"] + c_noiw["NoIW_VIII"]) / 2.0 - (c_noiw["NoIW_V"] + c_noiw["NoIW_VI"]) / 2.0
    c_noiw["NoIW_Z_u6"]          = (c_noiw["NoIW_VII"] + c_noiw["NoIW_VIII"]) / 2.0 - (c_noiw["NoIW_III"] + c_noiw["NoIW_IV"]) / 2.0

    m_clean = m_uz.drop(columns=[c for c in m_uz.columns if c.startswith("NoIW_")]).merge(c_noiw, on="Country", how="left")

    print("\n--- 1B. Stripped 6-Sector Cube (40 of 55 items, Zero Overlap with Inglehart–Welzel) ---")
    for k in ["III","IV","V","VI","VII","VIII"]:
        print(f"  Sector {k:4s} (full vs stripped): r = {m_clean['S_'+k].corr(m_clean['NoIW_'+k]):+.3f}")

    sub_p = m_clean.dropna(subset=["IW_Sec", "IW_Self", "NoIW_X_u6", "NoIW_Axis_Y_Rel", "NoIW_Z_u6"])
    for lbl, xc in [
        ("Zero-overlap 2D (NoIW_X_u6, NoIW_Z_u6)", ["NoIW_X_u6", "NoIW_Z_u6"]),
        ("Zero-overlap 3D (NoIW_X_u6, Y_rel, Z_u6)", ["NoIW_X_u6", "NoIW_Axis_Y_Rel", "NoIW_Z_u6"]),
    ]:
        X = (sub_p[xc].values - sub_p[xc].values.mean(0)) / sub_p[xc].values.std(0)
        Y = (sub_p[["IW_Sec","IW_Self"]].values - sub_p[["IW_Sec","IW_Self"]].values.mean(0)) / sub_p[["IW_Sec","IW_Self"]].values.std(0)
        Yh = X @ np.linalg.lstsq(X, Y, rcond=None)[0]
        _, _, disp = procrustes(Y, Yh)
        r2s = [np.corrcoef(Y[:, j], Yh[:, j])[0, 1]**2 for j in range(2)]
        print(f"  {lbl:44s} (N={len(sub_p)}): Proc r={np.sqrt(1-disp):.3f}, R2_Sec={r2s[0]:.3f}, R2_Self={r2s[1]:.3f}")

    print("\nZero-overlap Cube vs Inglehart 2D (R² and Adj. R²):")
    for col in ["NoIW_Z_u6", "NoIW_Order_Pol", "NoIW_Order_Weight", "NoIW_Rational_Face", "NoIW_Axis_Y_Rel"]:
        n, r2, adj, a1, a2 = r2_adj_ang(m_clean, col, ["IW_Sec", "IW_Self"])
        print(f"  {col:20s} (N={n}): R2={r2:.3f} ({a1:4.1f}°) | Adj_R2={adj:+.3f} ({a2:4.1f}°)")

    # ==========================================================================
    # BLOCK 2. DIRECT THREAT & INSECURITY CHECKS (ZERO-ORDER + ln(GDP) CONTROL)
    # ==========================================================================
    print("\n" + "=" * 96)
    print("BLOCK 2. DIRECT THREAT & INSECURITY CHECKS: HOFSTEDE UAI AND ESS SECURITY (RAW + ctrl ln GDP)")
    print("=" * 96)

    w_df = pd.DataFrame({"Country": w7["Country"], "W": w7["W"]})
    if "Q131" in w7.columns: w_df["WVS_Unsafe_Neighb"]  = w7["Q131"].where((w7["Q131"] >= 1) & (w7["Q131"] <= 4))
    if "Q142" in w7.columns: w_df["WVS_Worry_Job"]      = 5.0 - w7["Q142"].where((w7["Q142"] >= 1) & (w7["Q142"] <= 4))
    if "Q146" in w7.columns: w_df["WVS_Worry_War"]      = 5.0 - w7["Q146"].where((w7["Q146"] >= 1) & (w7["Q146"] <= 4))
    if "Q147" in w7.columns: w_df["WVS_Worry_Terror"]   = 5.0 - w7["Q147"].where((w7["Q147"] >= 1) & (w7["Q147"] <= 4))
    if "Q148" in w7.columns: w_df["WVS_Worry_CivilWar"] = 5.0 - w7["Q148"].where((w7["Q148"] >= 1) & (w7["Q148"] <= 4))
    if "Q46"  in w7.columns: w_df["WVS_Unhappy"]        = w7["Q46"].where((w7["Q46"] >= 1) & (w7["Q46"] <= 4))
    if "Q47"  in w7.columns: w_df["WVS_Poor_Health"]    = w7["Q47"].where((w7["Q47"] >= 1) & (w7["Q47"] <= 5))
    if "Q49"  in w7.columns: w_df["WVS_Life_Dissat"]    = 11.0 - w7["Q49"].where((w7["Q49"] >= 1) & (w7["Q49"] <= 10))
    if "Q50"  in w7.columns: w_df["WVS_Fin_Dissat"]     = 11.0 - w7["Q50"].where((w7["Q50"] >= 1) & (w7["Q50"] <= 10))

    anx_cols = [c for c in w_df.columns if c.startswith("WVS_")]
    a_rows = []
    for ctry, g in w_df.groupby("Country"):
        wt = g["W"].to_numpy(float)
        r = {"Country": ctry}
        for col in anx_cols:
            v = g[col].to_numpy(float)
            ok = np.isfinite(v) & np.isfinite(wt)
            r[col] = round(float(np.average(v[ok], weights=wt[ok])), 4) if ok.sum() >= 100 else np.nan
        a_rows.append(r)
    m_anx = m_clean.merge(pd.DataFrame(a_rows), on="Country", how="left")
    m_anx["ln_GDP"] = np.log(m_anx["GDP_W7"].where(m_anx["GDP_W7"] > 0))

    print("--- 2A. Hofstede UAI vs WVS-7 Threat & Order Items (Zero-Order & Controlling for ln GDP) ---")
    for col in ["WVS_Unsafe_Neighb", "WVS_Fin_Dissat", "Rational_Face", "Order_Weight",
                "WVS_Worry_Job", "WVS_Worry_War", "WVS_Worry_CivilWar", "WVS_Unhappy", "WVS_Life_Dissat", "WVS_Worry_Terror"]:
        if col in m_anx.columns:
            sub0 = m_anx[["uai", col]].dropna()
            r0, p0 = pearsonr(sub0["uai"], sub0[col])
            n1, r1, p1 = partial_r(m_anx, "uai", col, "ln_GDP")
            print(f"  {col:20s}: raw r={r0:+.3f} (p={p0:.4f}, N={len(sub0)}) | ctrl ln(GDP) r={r1:+.3f} (p={p1:.4f}, N={n1})")

    # --- 2B. European ESS Security vs ESS fear, strain, and distrust (Zero-Order + ln GDP) ---
    ess_hdr = set(open_csv_any(ess_path, nrows=0).columns)
    ess_cols = [c for c in ["cntry","pspwght","aesfdrk","crmvct","hincfel","stflife","happy","health","ppltrst","trstplc","trstlgl"] if c in ess_hdr]
    ef = open_csv_any(ess_path, usecols=ess_cols, low_memory=False)
    ef["Country_ISO2"] = ef["cntry"].astype(str).str.strip().str.upper()
    ef["W"] = pd.to_numeric(ef["pspwght"], errors="coerce").fillna(1.0).clip(lower=0.01)

    ef_clean = pd.DataFrame({"Country_ISO2": ef["Country_ISO2"], "W": ef["W"]})
    if "aesfdrk" in ef.columns: ef_clean["ESS_Fear_Dark"]    = pd.to_numeric(ef["aesfdrk"], errors="coerce").where(lambda s: (s >= 1) & (s <= 4))
    if "crmvct"  in ef.columns: ef_clean["ESS_Crime_Victim"] = (pd.to_numeric(ef["crmvct"], errors="coerce") == 1).astype(float).where(pd.to_numeric(ef["crmvct"], errors="coerce").isin([1, 2]))
    if "hincfel" in ef.columns: ef_clean["ESS_Fin_Strain"]   = pd.to_numeric(ef["hincfel"], errors="coerce").where(lambda s: (s >= 1) & (s <= 4))
    if "stflife" in ef.columns: ef_clean["ESS_Life_Dissat"]  = 10.0 - pd.to_numeric(ef["stflife"], errors="coerce").where(lambda s: (s >= 0) & (s <= 10))
    if "happy"   in ef.columns: ef_clean["ESS_Unhappy"]      = 10.0 - pd.to_numeric(ef["happy"],   errors="coerce").where(lambda s: (s >= 0) & (s <= 10))
    if "ppltrst" in ef.columns: ef_clean["ESS_Low_Trust"]    = 10.0 - pd.to_numeric(ef["ppltrst"], errors="coerce").where(lambda s: (s >= 0) & (s <= 10))
    if "trstplc" in ef.columns: ef_clean["ESS_Low_TrstPlc"]  = 10.0 - pd.to_numeric(ef["trstplc"], errors="coerce").where(lambda s: (s >= 0) & (s <= 10))
    if "trstlgl" in ef.columns: ef_clean["ESS_Low_TrstLgl"]  = 10.0 - pd.to_numeric(ef["trstlgl"], errors="coerce").where(lambda s: (s >= 0) & (s <= 10))

    ef_vars = [c for c in ef_clean.columns if c.startswith("ESS_")]
    ef_rows = []
    for c2, g in ef_clean.groupby("Country_ISO2"):
        wt = g["W"].to_numpy(float)
        r = {"Country_ISO2": c2}
        for col in ef_vars:
            v = g[col].to_numpy(float)
            ok = np.isfinite(v) & np.isfinite(wt)
            r[col] = round(float(np.average(v[ok], weights=wt[ok])), 4) if ok.sum() >= 100 else np.nan
        ef_rows.append(r)

    m_ess = ess_c.merge(pd.DataFrame(ef_rows), on="Country_ISO2", how="inner")

    # Attach GDP for European ESS countries (QoG preferred if present, World Bank PPP 2021 fallback)
    qog_p = find_file(["*qog*.csv", "*QoG*.csv", "*QOG*.csv"], required=False)
    if qog_p:
        qh = set(open_csv_any(qog_p, nrows=0).columns)
        gcol = next((c for c in ["wdi_gdpcapcon2015", "wdi_gdpcapcur", "gle_cgdpc", "mad_gdppc"] if c in qh), None)
        if gcol and "ccodealp" in qh:
            q = open_csv_any(qog_p, usecols=["ccodealp", gcol], low_memory=False).groupby("ccodealp", as_index=False)[gcol].mean()
            iso2_to_3 = {
                "AT":"AUT","BE":"BEL","BG":"BGR","CH":"CHE","CY":"CYP","CZ":"CZE","DE":"DEU","EE":"EST",
                "ES":"ESP","FI":"FIN","FR":"FRA","GB":"GBR","GR":"GRC","HR":"HRV","HU":"HUN","IE":"IRL",
                "IL":"ISR","IS":"ISL","IT":"ITA","LT":"LTU","LV":"LVA","ME":"MNE","MK":"MKD","NL":"NLD",
                "NO":"NOR","PL":"POL","PT":"PRT","RS":"SRB","RU":"RUS","SE":"SWE","SI":"SVN","SK":"SVK","UA":"UKR","XK":"XKX"
            }
            m_ess["ISO3"] = m_ess["Country_ISO2"].map(iso2_to_3)
            m_ess = m_ess.merge(q.rename(columns={"ccodealp": "ISO3", gcol: "GDP_EU"}), on="ISO3", how="left")

    if "GDP_EU" not in m_ess.columns or m_ess["GDP_EU"].notna().sum() < 25:
        wb_ppp_2021 = {
            "AT":64751,"BE":62065,"BG":28593,"CH":81867,"CY":47530,"CZ":46002,"DE":61855,"EE":45011,
            "ES":43922,"FI":57183,"FR":53488,"GB":52404,"GR":33529,"HR":35233,"HU":38436,"IE":112248,
            "IL":47247,"IS":61812,"IT":49830,"LT":44797,"LV":36888,"ME":24001,"MK":19200,"NL":66466,
            "NO":82832,"PL":39991,"PT":38248,"RS":22854,"RU":34837,"SE":61790,"SI":45893,"SK":37170,"UA":14220,"XK":13350
        }
        m_ess["GDP_EU"] = m_ess["Country_ISO2"].map(wb_ppp_2021)
    m_ess["ln_GDP"] = np.log(m_ess["GDP_EU"].where(m_ess["GDP_EU"] > 0))

    print("\n--- 2B. European ESS Security vs Fear/Distrust (Zero-Order & Controlling for ln GDP) ---")
    for col in ef_vars:
        sub0 = m_ess[["IPS_Security", "RAW_Security", col]].dropna()
        ri0, _ = pearsonr(sub0["IPS_Security"], sub0[col])
        rr0, _ = pearsonr(sub0["RAW_Security"], sub0[col])
        ni, ri1, pi1 = partial_r(m_ess, "IPS_Security", col, "ln_GDP")
        nr, rr1, pr1 = partial_r(m_ess, "RAW_Security", col, "ln_GDP")
        print(f"  {col:16s}: IPS {ri0:+.3f} -> ctrl GDP {ri1:+.3f} (p={pi1:.4f}, N={ni}) | RAW {rr0:+.3f} -> ctrl GDP {rr1:+.3f} (p={pr1:.4f})")

    # ==========================================================================
    # BLOCK 3. EUROPEAN S_IV RANGE RESTRICTION DIAGNOSTIC
    # ==========================================================================
    if ev_path:
        print("\n" + "=" * 96)
        print("BLOCK 3. RANGE RESTRICTION AUDIT FOR S_IV AND S_VIII IN EUROPE vs GLOBAL WVS-7")
        print("=" * 96)
        ev = pd.read_csv(ev_path)
        m_eu = ev.merge(ess_c, left_on="Country", right_on="Country_ISO2", how="inner")
        for label, df_u in [("Global WVS-7 (N=65)", master), ("Joint EVS/WVS (N=92)", ev), ("Europe ESS ∩ EVS/WVS (N=31)", m_eu)]:
            print(f"\n  [{label}]")
            for s_col in ["S_III", "S_IV", "S_V", "S_VII", "S_VIII"]:
                if s_col in df_u.columns:
                    s = df_u[s_col].dropna()
                    print(f"    {s_col:6s}: mean={s.mean():+.3f}, SD={s.std():.3f}, range=[{s.min():+.3f}, {s.max():+.3f}]")

    # ==========================================================================
    # BLOCK 4. POWER + ACHIEVEMENT (SAME-WAVE N=74 & CROSS-WAVE N=50, GDP + IW)
    # ==========================================================================
    print("\n" + "=" * 96)
    print("BLOCK 4. POWER + ACHIEVEMENT vs LEGAL ORDER (S_VIII): SAME-WAVE & CROSS-WAVE CONTROLS")
    print("=" * 96)

    pvq74["RAW_Enh"] = (pvq74["RAW_Power"] + pvq74["RAW_Achievement"]) / 2.0
    pvq74["IPS_Enh"] = (pvq74["IPS_Power"] + pvq74["IPS_Achievement"]) / 2.0
    r_r74, p_r74 = pearsonr(pvq74["RAW_Enh"], pvq74["S_VIII"])
    r_i74, p_i74 = pearsonr(pvq74["IPS_Enh"], pvq74["S_VIII"])
    print(f"  Same-wave W5–W6 (N={len(pvq74)}): RAW r={r_r74:+.3f} (p={p_r74:.4g}) | IPS r={r_i74:+.3f} (p={p_i74:.4g})")

    pvq_g = pvq74.drop(columns=[c for c in ["GDP_W7"] if c in pvq74.columns]).merge(
        master[["Country", "GDP_W7"]], on="Country", how="inner"
    )
    pvq_g["ln_GDP"] = np.log(pvq_g["GDP_W7"].where(pvq_g["GDP_W7"] > 0))
    for lbl, ctrls in [("ln(GDP)", ["ln_GDP"]), ("ln(GDP) + IW_Sec + IW_Self", ["ln_GDP", "IW_Sec", "IW_Self"])]:
        n1, r1, p1 = partial_r(pvq_g, "RAW_Enh", "S_VIII", ctrls)
        n2, r2, p2 = partial_r(pvq_g, "IPS_Enh", "S_VIII", ctrls)
        print(f"  Same-wave ctrl {lbl:28s} (N={n1}): RAW r={r1:+.3f} (p={p1:.4f}) | IPS r={r2:+.3f} (p={p2:.4f})")

    master["RAW_Enh"] = (master["RAW_Power"] + master["RAW_Achievement"]) / 2.0
    master["IPS_Enh"] = (master["IPS_Power"] + master["IPS_Achievement"]) / 2.0
    master["ln_GDP"]  = np.log(master["GDP_W7"].where(master["GDP_W7"] > 0))
    sub_cw = master[["RAW_Enh", "IPS_Enh", "S_VIII"]].dropna()
    rc_r, pc_r = pearsonr(sub_cw["RAW_Enh"], sub_cw["S_VIII"])
    rc_i, pc_i = pearsonr(sub_cw["IPS_Enh"], sub_cw["S_VIII"])
    print(f"  Cross-wave lag W5–W6 -> W7 (N={len(sub_cw)}): RAW r={rc_r:+.3f} (p={pc_r:.4f}) | IPS r={rc_i:+.3f} (p={pc_i:.4f})")
    n_cg, r_cg, p_cg = partial_r(master, "RAW_Enh", "S_VIII", ["ln_GDP"])
    print(f"  Cross-wave lag ctrl ln(GDP) (N={n_cg}): RAW r={r_cg:+.3f} (p={p_cg:.4f})")

if __name__ == "__main__":
    main()
