#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Article 2 — Reproducible Figure Generator (300 DPI)
Generates:
  - Fig1_Cube_Inglehart_Schwartz_FINAL_EN.png
  - Fig2_Cube_Other_Metrics_FINAL_EN.png
  - Fig3_Projection_Angles_AdjR2_FINAL_EN.png

Required CSV files in ./data/:
  - Article2_Master_WVS7_AllMaps_CLEAN.csv
  - Article2_WVS_PVQ10_W5_W6.csv
"""
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from mpl_toolkits.mplot3d import proj3d
from matplotlib.patches import FancyBboxPatch, Wedge
from scipy.spatial import procrustes

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'axes.edgecolor': '#333333',
    'axes.linewidth': 0.8,
    'figure.facecolor': '#FFFFFF',
    'axes.facecolor': '#FAFAFA',
})

DATA_DIR = "data" if os.path.isdir("data") else "."
m7    = pd.read_csv(os.path.join(DATA_DIR, "Article2_Master_WVS7_AllMaps_CLEAN.csv"))
pvq   = pd.read_csv(os.path.join(DATA_DIR, "Article2_WVS_PVQ10_W5_W6.csv"))
pvq74 = pvq.groupby("Country", as_index=False).mean(numeric_only=True)

def r2_adj_ang(df_in, y_col, x_cols):
    sub = df_in[[y_col] + x_cols].dropna()
    n, k = len(sub), len(x_cols)
    X = np.column_stack([np.ones(n), sub[x_cols].to_numpy(float)])
    y = sub[y_col].to_numpy(float)
    r2 = 1.0 - np.var(y - X @ np.linalg.lstsq(X, y, rcond=None)[0]) / np.var(y)
    adj = 1.0 - (1.0 - r2) * (n - 1) / (n - k - 1)
    ang_adj = float(np.degrees(np.arccos(np.sqrt(np.clip(adj, 0.0, 1.0)))))
    return n, float(r2), float(adj), ang_adj

def pair_ang(df_in, c1, c2):
    sub = df_in[[c1, c2]].dropna()
    r = float(sub[c1].corr(sub[c2]))
    return len(sub), r, float(np.degrees(np.arccos(np.clip(abs(r), 0.0, 1.0))))

def to_2d(ax3d, x, y, z):
    x2, y2, _ = proj3d.proj_transform(x, y, z, ax3d.get_proj())
    return x2, y2

def draw_cube_base(ax, vii_offset=(0.08, -0.58, 0.18), ii_offset=(-0.22, 0.34, -0.32)):
    ax.set_facecolor("#FFFFFF")
    ax.grid(False)
    ax.set_axis_off()
    ax.add_collection3d(Poly3DCollection([[[-1, 1, -1], [1, 1, -1], [1, 1, 1], [-1, 1, 1]]],
                        facecolors="#B83B5E", alpha=0.06, edgecolors="#B83B5E", linewidths=0.8, linestyles=":"))
    for s in [-1, 1]:
        for t in [-1, 1]:
            ax.plot([-1, 1], [s, s], [t, t], color="#B0BAC5", lw=1.0, zorder=1)
            ax.plot([s, s], [-1, 1], [t, t], color="#B0BAC5", lw=1.0, zorder=1)
            ax.plot([s, s], [t, t], [-1, 1], color="#B0BAC5", lw=1.0, zorder=1)
    ax.plot([1, 1], [1, 1], [-1, 1], color="#8E243B", lw=3.8, zorder=10)

    nodes = {
        "I\nImpulse\n(excluded)":    (-1, -1, -1, "#9E9E9E", "o", 62,  False, (-0.36, -0.22, -0.14)),
        "II\nGain\n(excluded)":       (-1,  1, -1, "#9E9E9E", "o", 62,  False, ii_offset),
        "III\nTradition &\nIn-group": ( 1, -1, -1, "#D97706", "o", 120, True,  ( 0.14, -0.34, -0.40)),
        "IV\nCoercive\nOrder":        ( 1,  1, -1, "#B83B5E", "s", 145, True,  ( 0.42,  0.22, -0.16)),
        "V\nFree\nAutonomy":          (-1, -1,  1, "#2E86AB", "o", 120, True,  (-0.38, -0.18,  0.22)),
        "VI\nApplied\nRationalism":   (-1,  1,  1, "#1F6F8B", "s", 135, True,  (-0.16,  0.26,  0.40)),
        "VII\nUniversal\nEmpathy":    ( 1, -1,  1, "#2A9D8F", "o", 120, True,  vii_offset),
        "VIII\nLegal\nOrder":         ( 1,  1,  1, "#145374", "s", 155, True,  ( 0.38,  0.26,  0.24)),
    }
    for lbl, (x, y, z, col, mk, sz, active, (dx, dy, dz)) in nodes.items():
        ax.scatter([x], [y], [z], color=col, marker=mk, s=sz,
                   edgecolors="#222222" if active else "#888888",
                   linewidths=1.1 if active else 0.8, alpha=0.96 if active else 0.45, zorder=12)
        ax.text(x + dx, y + dy, z + dz, lbl,
                fontsize=8.0 if active else 6.8,
                fontweight="bold" if active else "normal",
                color="#1A1A1A" if active else "#777777",
                ha="center", va="center")

    ax.quiver(-1.05, -1.45, -1.32, 1.48, 0, 0, color="#333333", lw=1.4, arrow_length_ratio=0.09)
    ax.text(-1.12, -2.02, -1.96, "Axis X: Subjective → Objective", fontsize=7.9, fontweight="bold", color="#333333", ha="center")
    ax.quiver(1.42, -0.78, -1.36, 0, 1.48, 0, color="#8E243B", lw=1.4, arrow_length_ratio=0.10)
    ax.text(1.80, 0.24, -1.74, "Axis Y: Spontaneous →\nRational (Order)", fontsize=7.9, fontweight="bold", color="#8E243B", ha="center")
    ax.quiver(-1.46, -1.25, -0.82, 0, 0, 1.66, color="#145374", lw=1.4, arrow_length_ratio=0.10)
    ax.text(-1.62, -1.25, 0.04, "Axis Z:\nClosed →\nHarmonized", fontsize=7.9, fontweight="bold", color="#145374", ha="right", va="center")

    ax.view_init(elev=19, azim=-28)
    ax.set_xlim(-2.25, 2.25); ax.set_ylim(-2.10, 2.15); ax.set_zlim(-2.05, 1.80)

def main():
    # Pure 6-sector Procrustes check
    sub6 = m7.dropna(subset=["IW_Sec", "IW_Self", "X_u6", "Z_u6"])
    X6 = (sub6[["X_u6","Z_u6"]].values - sub6[["X_u6","Z_u6"]].values.mean(0)) / sub6[["X_u6","Z_u6"]].values.std(0)
    Y6 = (sub6[["IW_Sec","IW_Self"]].values - sub6[["IW_Sec","IW_Self"]].values.mean(0)) / sub6[["IW_Sec","IW_Self"]].values.std(0)
    Yh6 = X6 @ np.linalg.lstsq(X6, Y6, rcond=None)[0]
    _, _, disp6 = procrustes(Y6, Yh6)
    proc_r_6 = float(np.sqrt(1.0 - disp6))

    # --- FIGURE 1 ---
    iw_y, iw_rf, iw_ow, iw_owr, iw_z = [r2_adj_ang(m7, c, ["IW_Sec", "IW_Self"]) for c in ["Axis_Y_Rel","Rational_Face","Order_Weight","Order_Weight_Rel","Z_u6"]]
    p10_y, p10_rf, p10_ow, p10_owr, p10_z = [r2_adj_ang(pvq74, c, ["IPS_Open_v_Cons", "IPS_Trans_v_Enh"]) for c in ["Axis_Y_Rel","Rational_Face","Order_Weight","Order_Weight_Rel","Z_u6"]]
    c2_y, c2_rf, c2_ow, c2_owr, c2_z = [r2_adj_ang(m7, c, ["CVO_Auton_v_Emb", "CVO_Egal_v_Hier"]) for c in ["Axis_Y_Rel","Rational_Face","Order_Weight","Order_Weight_Rel","Z_u6"]]

    fig1 = plt.figure(figsize=(16.5, 8.5), dpi=300)
    gs1 = fig1.add_gridspec(1, 2, width_ratios=[1.32, 0.98], wspace=0.04, left=0.02, right=0.98, bottom=0.11, top=0.88)
    ax1 = fig1.add_subplot(gs1[0], projection="3d")
    draw_cube_base(ax1, vii_offset=(0.08, -0.58, 0.18), ii_offset=(-0.22, 0.34, -0.32))
    ax1.add_collection3d(Poly3DCollection([[[-1, 0, -1], [1, 0, -1], [1, 0, 1], [-1, 0, 1]]],
                         facecolors="#3B82F6", alpha=0.14, edgecolors="#1D4ED8", linewidths=1.6))
    ax1.quiver( 0.25, 0, -0.65, -0.45, 0, 1.30, color="#1D4ED8", lw=2.8, arrow_length_ratio=0.13, zorder=11)
    ax1.quiver( 0.20, 0, -0.62, -0.42, 0, 1.24, color="#3B82F6", lw=2.3, arrow_length_ratio=0.13, zorder=11)
    ax1.quiver( 0.12, 0, -0.62, -0.30, 0, 1.26, color="#0D9488", lw=2.4, arrow_length_ratio=0.13, zorder=10)
    ax1.quiver(-0.18, 0, -0.58,  0.34, 0, 1.18, color="#14B8A6", lw=2.2, arrow_length_ratio=0.13, zorder=10)
    th = np.linspace(0, 2*np.pi, 180)
    ax1.plot(0.75 * np.cos(th), np.zeros_like(th), 0.75 * np.sin(th), color="#0D9488", lw=1.6, ls=":", alpha=0.75, zorder=8)
    ax1.quiver(0, 0, 0, 0.0, 1.28, 0.0, color="#B83B5E", lw=4.0, arrow_length_ratio=0.15, zorder=14)
    ax1.plot([0, 0.22, 0.22], [0.22, 0.22, 0], [0, 0, 0], color="#B83B5E", lw=1.4, zorder=13)
    ax1.scatter([0], [0], [0], color="#111111", s=46, zorder=15)
    ax1.set_title("A. Schematic 3D Geometry (6-Sector Working Core: III–VIII)", fontsize=10.8, fontweight="bold", pad=2, color="#111111")
    fig1.canvas.draw()
    ax1.annotate("Inglehart–Welzel 2D\n(Both axes align near +Z\nin the Y = 0 slice)",
                 xy=to_2d(ax1, -0.18, 0.0, 0.62), xycoords="data", xytext=(0.02, 0.96), textcoords="axes fraction",
                 fontsize=8.2, fontweight="bold", color="#1E3A8A", ha="left", va="top",
                 arrowprops=dict(arrowstyle="-|>,head_width=0.18,head_length=0.32", color="#1D4ED8", lw=1.2, ls=":", connectionstyle="arc3,rad=0.14"),
                 bbox=dict(boxstyle="round,pad=0.28", facecolor="#EFF6FF", edgecolor="#3B82F6", alpha=0.96, lw=1.1), zorder=20)
    ax1.annotate("Schwartz Axes (PVQ-10 & 7 CVO)\n(Same Y = 0 slice; primary axis\naligns closely with Inglehart)",
                 xy=to_2d(ax1, 0.14, 0.0, -0.52), xycoords="data", xytext=(0.02, 0.02), textcoords="axes fraction",
                 fontsize=8.1, fontweight="bold", color="#0F766E", ha="left", va="bottom",
                 arrowprops=dict(arrowstyle="-|>,head_width=0.18,head_length=0.32", color="#0D9488", lw=1.2, ls=":", connectionstyle="arc3,rad=-0.16"),
                 bbox=dict(boxstyle="round,pad=0.28", facecolor="#F0FDFA", edgecolor="#0D9488", alpha=0.96, lw=1.1), zorder=20)
    ax1.annotate("BLIND SPOT: Axis Y (+)\nOrder Weight & Rational Face\n(71°–90° statistical angle, Adj. R²)",
                 xy=to_2d(ax1, 0.0, 1.20, 0.0), xycoords="data", xytext=(0.98, 0.96), textcoords="axes fraction",
                 fontsize=8.2, fontweight="bold", color="#8E243B", ha="right", va="top",
                 arrowprops=dict(arrowstyle="-|>,head_width=0.18,head_length=0.32", color="#B83B5E", lw=1.3, ls=":", connectionstyle="arc3,rad=0.22"),
                 bbox=dict(boxstyle="round,pad=0.28", facecolor="#FFF1F2", edgecolor="#B83B5E", alpha=0.96, lw=1.2), zorder=20)
    ax1R = fig1.add_subplot(gs1[1]); ax1R.set_facecolor("#FFFFFF"); ax1R.set_xlim(0, 1); ax1R.set_ylim(0, 1); ax1R.axis("off")
    ax1R.text(0.02, 0.99, "B. Statistical Angles to Axis Y (Adj. R²)", fontsize=10.6, fontweight="bold", color="#111111", va="top")
    ax1R.text(0.02, 0.945, "Angle θ = arccos(√max(0, Adj. R²)) in cross-country\nvariance space (90° = no variance explained beyond chance):", fontsize=8.1, color="#555555", va="top")
    cards1 = [
        ("#EFF6FF", "#3B82F6", "#1E3A8A", f"Inglehart–Welzel 2D  (WVS-7, N = {iw_y[0]})",
         [f"• Axis Y (relative):             {iw_y[3]:.1f}°   (Adj. R² = {iw_y[2]:+.3f})",
          f"• Rational Face (Y+):         {iw_rf[3]:.1f}°   (Adj. R² = {iw_rf[2]:+.3f})",
          f"• Order Weight (raw / rel):  {iw_ow[3]:.1f}° / {iw_owr[3]:.1f}°   (Adj. R² ≤ 0.02)",
          f"• Contrast — Harmony (Z):  {iw_z[3]:.1f}°   (Adj. R² = {iw_z[2]:+.3f})"]),
        ("#F0FDFA", "#0D9488", "#0F766E", f"Schwartz PVQ-10 2D  (WVS W5–W6, N = {p10_y[0]})",
         [f"• Axis Y (relative):             {p10_y[3]:.1f}°   (Adj. R² = {p10_y[2]:+.3f})",
          f"• Rational Face (Y+):         {p10_rf[3]:.1f}°   (Adj. R² = {p10_rf[2]:+.3f})",
          f"• Order Weight (raw / rel):  {p10_ow[3]:.1f}° / {p10_owr[3]:.1f}°   (Adj. R² = 0.07–0.11)",
          f"• Contrast — Harmony (Z):  {p10_z[3]:.1f}°   (Adj. R² = {p10_z[2]:+.3f})"]),
        ("#F0FDFA", "#14B8A6", "#115E59", f"Schwartz 7 CVO 2D  (Independent, N = {c2_y[0]})",
         [f"• Axis Y (relative):             {c2_y[3]:.1f}°   (Adj. R² = {c2_y[2]:+.3f})",
          f"• Rational Face (Y+):         {c2_rf[3]:.1f}°   (Adj. R² = {c2_rf[2]:+.3f})",
          f"• Order Weight (raw / rel):  {c2_ow[3]:.1f}° / {c2_owr[3]:.1f}°   (Adj. R² < 0)",
          f"• Contrast — Harmony (Z):  {c2_z[3]:.1f}°   (Adj. R² = {c2_z[2]:+.3f})"]),
    ]
    for y_top, (bg, ec, tc, title_c, lines) in zip([0.865, 0.625, 0.385], cards1):
        ax1R.add_patch(FancyBboxPatch((0.02, y_top - 0.205), 0.96, 0.205, boxstyle="round,pad=0.010,rounding_size=0.020", facecolor=bg, edgecolor=ec, linewidth=1.15))
        ax1R.text(0.05, y_top - 0.016, title_c, fontsize=8.9, fontweight="bold", color=tc, va="top")
        for k, ln in enumerate(lines):
            is_hi = ("Order Weight" in ln or "Rational Face" in ln)
            ax1R.text(0.055, y_top - 0.058 - k * 0.036, ln, fontsize=7.9, fontweight="bold" if is_hi else "normal", color="#8E243B" if is_hi else "#222222", va="top")
    ax1R.add_patch(FancyBboxPatch((0.02, 0.015), 0.96, 0.125, boxstyle="round,pad=0.010,rounding_size=0.018", facecolor="#FFF1F2", edgecolor="#B83B5E", linewidth=1.0))
    ax1R.text(0.05, 0.126, "Pure 6-Sector Projection (Excluding I & II):", fontsize=8.4, fontweight="bold", color="#8E243B", va="top")
    ax1R.text(0.05, 0.088, f"• (X_u6, Z_u6) → Inglehart 2D: Procrustes r = {proc_r_6:.2f} (+Y adds ≤1.0% Adj. R²)\n• Zero-overlap 40Q check (no shared items): r = 0.64; Order Weight = 90.0°", fontsize=7.7, color="#333333", va="top")
    fig1.suptitle("Figure 1. Inglehart–Welzel and Schwartz Inside the 3D Value Cube (6-Sector Working Basis)", fontsize=13.2, fontweight="bold", y=0.965, color="#111111")
    fig1.text(0.5, 0.022, "Left: Schematic 3D representation of the 6-sector working core (III–VIII; grey nodes I–II excluded from calculations). Both classical maps align along the Harmony corridor (Z) in the Y = 0 slice.\nRight: Exact statistical angles θ = arccos(√max(0, Adj. R²)) in cross-country variance space. Negative Adjusted R² values are clipped at 0 (90.0° = orthogonal).", ha="center", fontsize=7.9, color="#555555")
    plt.savefig("Fig1_Cube_Inglehart_Schwartz_FINAL_EN.png", dpi=300, bbox_inches="tight", pad_inches=0.18, facecolor="#FFFFFF")
    plt.close(fig1)

    # --- FIGURE 2 ---
    g_iv, g_rf, g_viii = [pair_ang(m7, "Gelfand_Tightness", c) for c in ["S_IV","Rational_Face","S_VIII"]]
    u8_rf_r, u8_rf_a = +0.467, float(np.degrees(np.arccos(0.467)))
    u8_ow_r, u8_ow_a = +0.393, float(np.degrees(np.arccos(0.393)))
    u8_op_r, u8_op_a = +0.045, float(np.degrees(np.arccos(0.045)))
    idv_z, idv_y = pair_ang(m7, "idv", "Z_u6"), pair_ang(m7, "idv", "Axis_Y_Rel")
    pdi_z, pdi_y = pair_ang(m7, "pdi", "Z_u6"), pair_ang(m7, "pdi", "Axis_Y_Rel")
    uai_rf, uai_ow = pair_ang(m7, "uai", "Rational_Face"), pair_ang(m7, "uai", "Order_Weight")
    ivr_y, ivr_z = pair_ang(m7, "ivr", "Axis_Y_Rel"), pair_ang(m7, "ivr", "Z_u6")
    lto_y, lto_ow = pair_ang(m7, "ltowvs", "Axis_Y_Rel"), pair_ang(m7, "ltowvs", "Order_Weight")
    mas_y, mas_z = pair_ang(m7, "mas", "Axis_Y_Rel"), pair_ang(m7, "mas", "Z_u6")

    fig2 = plt.figure(figsize=(16.5, 8.5), dpi=300)
    gs2 = fig2.add_gridspec(1, 2, width_ratios=[1.30, 1.00], wspace=0.04, left=0.02, right=0.98, bottom=0.11, top=0.88)
    ax2 = fig2.add_subplot(gs2[0], projection="3d")
    draw_cube_base(ax2, vii_offset=(-0.08, -0.20, 0.36), ii_offset=(-0.32, 0.42, 0.22))
    arrows_f2 = [
        ( 0.72,  0.62, -0.78, "#D97706", 3.3, f"Gelfand 1D Tightness\n→ tilts to Coercive IV ({g_iv[2]:.0f}°)\nmisses Legal VIII ({g_viii[2]:.0f}°)", (0.98, 0.02), "right", "bottom", 0.14, "#FFFBEB", "#D97706", "#9A5B00"),
        ( 0.76,  0.86, -0.05, "#B45309", 2.9, f"Uz Moral Tightness (Clean 8Q)\n→ Rational Face Y+ ({u8_rf_a:.0f}°)\nblind to Law vs Coercion ({u8_op_a:.0f}°)", (0.98, 0.96), "right", "top", 0.20, "#FEF3C7", "#B45309", "#78350F"),
        (-0.22,  0.04,  1.05, "#7C3AED", 3.0, f"Hofstede IDV (+Z: {idv_z[2]:.0f}°)\n& PDI (−Z: {pdi_z[2]:.0f}°)\northogonal to Axis Y (87°–88°)", (0.02, 0.96), "left", "top", 0.14, "#F5F3FF", "#7C3AED", "#5B21B6"),
        ( 0.10, -0.92,  0.00, "#4B5563", 3.1, f"Hofstede UAI (Not Order)\n→ opposite to Y+ ({uai_rf[2]:.0f}°, r=−0.43)\ntracks unsafe area (+0.54 ctrl GDP)", (0.02, 0.02), "left", "bottom", -0.14, "#F3F4F6", "#4B5563", "#1F2937"),
    ]
    ax2.quiver(0, 0, 0,  0.18, -0.04, -1.02, color="#9333EA", lw=2.8, arrow_length_ratio=0.14, zorder=13)
    ax2.quiver(0, 0, 0, -0.35, -0.82,  0.48, color="#0284C7", lw=2.5, arrow_length_ratio=0.16, zorder=13)
    ax2.quiver(0, 0, 0, -0.56,  0.66,  0.38, color="#059669", lw=2.5, arrow_length_ratio=0.16, zorder=13)
    for dx, dy, dz, col, lw, *_ in arrows_f2:
        ax2.quiver(0, 0, 0, dx, dy, dz, color=col, lw=lw, arrow_length_ratio=0.15, zorder=14)
    ax2.scatter([0], [0], [0], color="#111111", s=48, zorder=16)
    ax2.text(-0.56, -1.05, 0.56, "IVR (−Y)", fontsize=7.8, fontweight="bold", color="#0369A1", ha="center", va="center", bbox=dict(boxstyle="round,pad=0.10", facecolor="#FFFFFF", edgecolor="#0284C7", alpha=0.94, lw=0.7), zorder=18)
    ax2.text(-0.74,  0.76, 0.46, "LTO (+Y)", fontsize=7.8, fontweight="bold", color="#047857", ha="center", va="center", bbox=dict(boxstyle="round,pad=0.10", facecolor="#FFFFFF", edgecolor="#059669", alpha=0.94, lw=0.7), zorder=18)
    ax2.text( 0.22, -0.10, -1.16, "PDI (−Z)", fontsize=7.8, fontweight="bold", color="#7E22CE", ha="center", va="center", bbox=dict(boxstyle="round,pad=0.10", facecolor="#FFFFFF", edgecolor="#9333EA", alpha=0.94, lw=0.7), zorder=18)
    ax2.set_title("A. Schematic 3D Directions of External Scales", fontsize=10.8, fontweight="bold", pad=2, color="#111111")
    fig2.canvas.draw()
    for dx, dy, dz, col, lw, lbl, xy_f, ha, va, rad, bg, ec, tc in arrows_f2:
        ax2.annotate(lbl, xy=to_2d(ax2, dx*0.92, dy*0.92, dz*0.92), xycoords="data", xytext=xy_f, textcoords="axes fraction",
                     fontsize=7.9, fontweight="bold", color=tc, ha=ha, va=va,
                     arrowprops=dict(arrowstyle="-|>,head_width=0.18,head_length=0.30", color=col, lw=1.2, ls=":", connectionstyle=f"arc3,rad={rad}"),
                     bbox=dict(boxstyle="round,pad=0.26", facecolor=bg, edgecolor=ec, alpha=0.96, lw=1.1), zorder=20)
    ax2R = fig2.add_subplot(gs2[1]); ax2R.set_facecolor("#FFFFFF"); ax2R.set_xlim(0, 1); ax2R.set_ylim(0, 1); ax2R.axis("off")
    ax2R.text(0.02, 0.99, "B. Statistical Angles to Cube Axes", fontsize=10.5, fontweight="bold", color="#111111", va="top")
    ax2R.text(0.02, 0.947, "Acute statistical angle θ = arccos(|r|) in cross-country\nvariance space (0° = parallel; 90° = orthogonal; opp. = r < 0):", fontsize=8.0, color="#555555", va="top")
    cards2 = [
        ("#FFFBEB", "#D97706", "#9A5B00", f"Gelfand 1D Tightness  (Independent PDF, N = {g_iv[0]})",
         [f"• Closest — Coercive Order (IV):     {g_iv[2]:.1f}°  (r = {g_iv[1]:+.2f})",
          f"• Rational Face (Y+):                     {g_rf[2]:.1f}°  (r = {g_rf[1]:+.2f})",
          f"• Blind to Legal Order (VIII):           {g_viii[2]:.1f}°  (r = {g_viii[1]:+.2f})"]),
        ("#FEF3C7", "#B45309", "#78350F", "Uz Moral Tightness  (WVS-7 Clean 8Q, N = 65)",
         [f"• Closest — Rational Face (Y+):       {u8_rf_a:.1f}°  (r = {u8_rf_r:+.2f})",
          f"• Order Weight (IV + VIII):              {u8_ow_a:.1f}°  (r = {u8_ow_r:+.2f})",
          f"• Blind to Order Polariz. (VIII−IV):   {u8_op_a:.1f}°  (r = {u8_op_r:+.2f})"]),
        ("#F5F3FF", "#7C3AED", "#5B21B6", f"Hofstede IDV & PDI  (Independent, N = {idv_z[0]})",
         [f"• IDV → Harmony Axis (Z):              {idv_z[2]:.1f}°  (r = {idv_z[1]:+.2f}) | Y: {idv_y[2]:.1f}°",
          f"• PDI → Harmony Axis (Z, opp.):      {pdi_z[2]:.1f}°  (r = {pdi_z[1]:+.2f}) | Y: {pdi_y[2]:.1f}°"]),
        ("#F3F4F6", "#4B5563", "#1F2937", f"Hofstede UAI — Opposite to Order  (N = {uai_rf[0]})",
         [f"• Rational Face (Y+, opp.):             {uai_rf[2]:.1f}°  (r = {uai_rf[1]:+.2f}) | OW: {uai_ow[2]:.1f}°",
          f"• Unsafe Area (Q131): r = +0.50 (+0.54 ctrl ln GDP, p < 0.001)"]),
        ("#F0F9FF", "#0284C7", "#075985", f"Hofstede IVR (N={ivr_y[0]}), LTO (N={lto_y[0]}) & MAS (N={mas_y[0]})",
         [f"• IVR → Axis Y (opp.) / Axis Z:       {ivr_y[2]:.1f}°  (r = {ivr_y[1]:+.2f}) | Z: {ivr_z[2]:.1f}°",
          f"• LTO → Axis Y / Order Weight:      {lto_y[2]:.1f}°  (r = {lto_y[1]:+.2f}) | OW: {lto_ow[2]:.1f}°",
          f"• MAS → orthogonal to core:           Y: {mas_y[2]:.1f}°  |  Z: {mas_z[2]:.1f}° (unexplained)"]),
    ]
    for (y_top, hb), (bg, ec, tc, title_c, lines) in zip([(0.878,0.158),(0.691,0.158),(0.504,0.120),(0.355,0.120),(0.206,0.168)], cards2):
        ax2R.add_patch(FancyBboxPatch((0.02, y_top - hb), 0.96, hb, boxstyle="round,pad=0.006,rounding_size=0.018", facecolor=bg, edgecolor=ec, linewidth=1.1))
        ax2R.text(0.048, y_top - 0.013, title_c, fontsize=8.4, fontweight="bold", color=tc, va="top")
        for k, ln in enumerate(lines):
            is_blind = ("Blind" in ln or ("opp." in ln and "UAI" in title_c))
            ax2R.text(0.052, y_top - 0.050 - k * 0.035, ln, fontsize=7.7, fontweight="bold" if is_blind else "normal", color="#8E243B" if is_blind else "#222222", va="top")
    fig2.suptitle("Figure 2. Other Metrics Inside the 3D Value Cube: Gelfand, Uz (Clean 8Q), and Hofstede 6D", fontsize=13.2, fontweight="bold", y=0.965, color="#111111")
    fig2.text(0.5, 0.022, "Left: Schematic 3D arrows illustrating where each external metric points relative to the 6-sector Cube (arrows are qualitative; exact statistics appear on the right).\nRight: Exact acute statistical angles θ = arccos(|r|) in cross-country variance space. Uz Clean 8Q removes all 4 items overlapping with the Cube (Q181, Q182, Q184, Q185; r = +0.99 with 12Q).", ha="center", fontsize=7.8, color="#555555")
    plt.savefig("Fig2_Cube_Other_Metrics_FINAL_EN.png", dpi=300, bbox_inches="tight", pad_inches=0.18, facecolor="#FFFFFF")
    plt.close(fig2)

    # --- FIGURE 3 ---
    benchmarks_f3 = [
        ("Inglehart–Welzel 2D\n(WVS-7, N=63)",            m7,    ["IW_Sec", "IW_Self"]),
        ("Schwartz PVQ-10 2D\n(WVS W5–W6, N=74)",         pvq74, ["IPS_Open_v_Cons", "IPS_Trans_v_Enh"]),
        ("Schwartz 7 CVO 2D\n(Independent, N=41)",        m7,    ["CVO_Auton_v_Emb", "CVO_Egal_v_Hier"]),
        ("IW 2D + Schwartz PVQ-10 2D\n(Combined, N=74)",  pvq74, ["IW_Sec", "IW_Self", "IPS_Open_v_Cons", "IPS_Trans_v_Enh"]),
        ("IW 2D + Schwartz CVO 2D\n(Combined, N=40)",     m7,    ["IW_Sec", "IW_Self", "CVO_Auton_v_Emb", "CVO_Egal_v_Hier"]),
        ("IW 2D + Gelfand Tightness\n(Combined, N=32)",   m7,    ["IW_Sec", "IW_Self", "Gelfand_Tightness"]),
        ("Hofstede 6D\n(All 6 axes, N=37)",               m7,    ["pdi", "idv", "mas", "uai", "ltowvs", "ivr"]),
    ]
    targets_f3 = [
        ("Z_u6",             "Harmony Axis (Z)",                "#2E86AB", "o"),
        ("Order_Pol",        "Order Polarization (VIII − IV)",  "#D97706", "D"),
        ("Rational_Face",    "Rational Face (Y+)",              "#7C3AED", "P"),
        ("Order_Weight",     "Order Weight (raw IV+VIII)",      "#B83B5E", "s"),
        ("Order_Weight_Rel", "Order Weight (relative profile)", "#145374", "^"),
    ]
    ang_df = pd.DataFrame([
        {"Benchmark": blbl, **{tcol: r2_adj_ang(bdf, tcol, xcols)[3] for tcol, _, _, _ in targets_f3}}
        for blbl, bdf, xcols in benchmarks_f3
    ])

    fig3 = plt.figure(figsize=(17.0, 8.6), dpi=300)
    gs3 = fig3.add_gridspec(1, 2, width_ratios=[0.98, 1.32], wspace=0.46, bottom=0.16, top=0.81)
    ax3A = fig3.add_subplot(gs3[0]); ax3A.set_facecolor("#FFFFFF"); ax3A.set_aspect("equal")
    ax3A.add_patch(Wedge((0, 0), 1.0, 0,  45, facecolor="#2E86AB", alpha=0.11, edgecolor="none", zorder=0))
    ax3A.add_patch(Wedge((0, 0), 1.0, 45, 65, facecolor="#D97706", alpha=0.10, edgecolor="none", zorder=0))
    ax3A.add_patch(Wedge((0, 0), 1.0, 65, 90, facecolor="#B83B5E", alpha=0.13, edgecolor="none", zorder=0))
    theta_arc = np.linspace(0, np.pi/2, 200)
    ax3A.plot(0.5*np.cos(theta_arc), 0.5*np.sin(theta_arc), color="#999999", lw=0.8, ls=":", alpha=0.45)
    ax3A.plot(np.cos(theta_arc), np.sin(theta_arc), color="#777777", lw=1.0, alpha=0.75)
    for deg in [0, 15, 30, 45, 60, 75, 90]:
        r_rad = np.radians(deg)
        ax3A.plot([0, np.cos(r_rad)], [0, np.sin(r_rad)], color="#CCCCCC", lw=0.7, ls="--", zorder=1)
        if deg == 0: ax3A.text(1.04, 0.0, "0°", fontsize=8.4, fontweight="bold", color="#333333", ha="left", va="center")
        elif deg == 90: ax3A.text(0.0, 1.04, "90°", fontsize=8.4, fontweight="bold", color="#8E243B", ha="center", va="bottom")
        else: ax3A.text(0.93*np.cos(r_rad), 0.93*np.sin(r_rad), f"{deg}°", fontsize=7.5, color="#666666", ha="center", va="center", fontweight="bold" if deg == 45 else "normal", bbox=dict(boxstyle="round,pad=0.08", facecolor="#FFFFFF", edgecolor="none", alpha=0.6))
    for b_deg, b_col in [(45, "#2E86AB"), (65, "#B83B5E")]:
        br = np.radians(b_deg); ax3A.plot([0, np.cos(br)], [0, np.sin(br)], color=b_col, lw=1.1, ls="--", alpha=0.65, zorder=2)
    ax3A.plot([0, 1.0], [0, 0], color="#111111", lw=2.4, zorder=3)
    ax3A.text(0.50, -0.065, "Inglehart–Welzel 2D Subspace (0°)", fontsize=8.5, fontweight="bold", color="#111111", ha="center", va="top")
    ax3A.plot([0, 0], [0, 1.0], color="#B83B5E", lw=1.8, ls=":", zorder=3)
    ax3A.text(-0.055, 0.50, "Orthogonal (90° = Adj. R² ≤ 0)", fontsize=8.3, fontweight="bold", color="#8E243B", ha="right", va="center", rotation=90)
    fan_rays_v3 = [
        ("Rational_Face", "Rational Face (Y+) & Order Weight (rel.)", "#7C3AED", 0.97, (0.20, 1.18)),
        ("Order_Weight",  "Order Weight (raw IV+VIII)",               "#B83B5E", 0.93, (0.38, 1.04)),
        ("Axis_Y_Rel",    "Axis Y (relative)",                        "#8E243B", 0.88, (0.58, 0.90)),
        ("Order_Pol",     "Order Polarization (VIII − IV)",           "#D97706", 0.90, (0.81, 0.72)),
        ("Z_u6",          "Harmony Axis (Z)",                         "#2E86AB", 0.93, (0.98, 0.44)),
    ]
    for col, lbl, col_hex, r_len, (lx, ly) in fan_rays_v3:
        _, _, adj_v, deg_v = r2_adj_ang(m7, col, ["IW_Sec", "IW_Self"])
        rad = np.radians(deg_v); x_e, y_e = r_len * np.cos(rad), r_len * np.sin(rad)
        ax3A.annotate("", xy=(x_e, y_e), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>,head_width=0.25,head_length=0.42", color=col_hex, lw=2.2), zorder=5)
        ax3A.plot([x_e, lx - 0.02], [y_e, ly], color=col_hex, lw=0.75, ls=":", alpha=0.75, zorder=4)
        lbl_txt = f"{lbl}\n({deg_v:.1f}°, Adj. R² ≤ 0)" if adj_v <= 0 else f"{lbl} ({deg_v:.1f}°)"
        ax3A.text(lx, ly, lbl_txt, fontsize=8.0, fontweight="bold", color=col_hex, ha="left", va="center", bbox=dict(boxstyle="round,pad=0.12", facecolor="#FFFFFF", edgecolor="none", alpha=0.90))
    ax3A.text(0.58, 0.14, "WELL\nCAPTURED", fontsize=8.0, fontweight="bold", color="#1E6091", alpha=0.85, ha="center")
    ax3A.text(0.37, 0.49, "PARTIALLY\nVISIBLE", fontsize=7.4, fontweight="bold", color="#9A5B00", alpha=0.85, ha="center")
    ax3A.text(0.14, 0.62, "BLIND\nSPOT", fontsize=7.9, fontweight="bold", color="#8E243B", alpha=0.85, ha="center")
    ax3A.set_xlim(-0.14, 1.72); ax3A.set_ylim(-0.15, 1.28); ax3A.axis("off")
    ax3A.set_title("A. Statistical Angles to Inglehart–Welzel 2D (N = 63)", fontsize=10.8, fontweight="bold", pad=12, color="#111111")

    ax3B = fig3.add_subplot(gs3[1])
    y_pos = np.arange(len(ang_df))[::-1]
    ax3B.axvspan(12, 45, color="#2E86AB", alpha=0.08, zorder=0)
    ax3B.axvspan(45, 65, color="#D97706", alpha=0.07, zorder=0)
    ax3B.axvspan(65, 95, color="#B83B5E", alpha=0.09, zorder=0)
    ax3B.axvline(45, color="#2E86AB", lw=1.0, ls="--", alpha=0.65, zorder=1)
    ax3B.axvline(65, color="#B83B5E", lw=1.0, ls="--", alpha=0.65, zorder=1)
    for idx, y in enumerate(y_pos):
        r = ang_df.iloc[idx]
        ax3B.plot([r["Z_u6"], max(r["Order_Weight"], r["Order_Weight_Rel"], r["Rational_Face"])], [y, y], color="#BDBDBD", lw=2.3, zorder=2)
    y_jitter = {(0, "Rational_Face"): +0.10, (0, "Order_Weight_Rel"): -0.10, (2, "Rational_Face"): +0.12, (2, "Order_Weight"): 0.00, (2, "Order_Weight_Rel"): -0.12}
    label_offsets = {
        (0,"Z_u6"):(0,+0.29),(0,"Order_Pol"):(0,+0.29),(0,"Order_Weight"):(0,+0.29),(0,"Rational_Face"):(0,+0.29),(0,"Order_Weight_Rel"):(0,-0.31),
        (1,"Z_u6"):(0,+0.29),(1,"Order_Pol"):(0,+0.29),(1,"Order_Weight_Rel"):(-0.5,-0.32),(1,"Order_Weight"):(0,+0.29),(1,"Rational_Face"):(+0.5,-0.32),
        (2,"Z_u6"):(0,+0.29),(2,"Order_Pol"):(0,+0.29),(2,"Rational_Face"):(0,+0.28),(2,"Order_Weight"):(-3.8,0.0),(2,"Order_Weight_Rel"):(0,-0.30),
        (3,"Z_u6"):(0,+0.29),(3,"Order_Pol"):(0,+0.29),(3,"Order_Weight_Rel"):(-0.5,-0.32),(3,"Order_Weight"):(0,+0.29),(3,"Rational_Face"):(0,-0.32),
        (4,"Z_u6"):(0,+0.29),(4,"Order_Pol"):(0,+0.29),(4,"Order_Weight_Rel"):(0,-0.32),(4,"Order_Weight"):(0,+0.29),(4,"Rational_Face"):(0,-0.32),
        (5,"Z_u6"):(0,+0.29),(5,"Order_Pol"):(0,+0.29),(5,"Rational_Face"):(-0.4,-0.32),(5,"Order_Weight"):(+0.4,+0.29),(5,"Order_Weight_Rel"):(0,-0.32),
        (6,"Z_u6"):(-2.3,+0.29),(6,"Order_Pol"):(+2.3,+0.29),(6,"Rational_Face"):(-0.8,-0.32),(6,"Order_Weight"):(+0.8,+0.29),(6,"Order_Weight_Rel"):(0,-0.32),
    }
    for tcol, tlbl, tcolor, tmk in targets_f3:
        vals = ang_df[tcol].to_numpy(float)
        y_plot = np.array([y_pos[i] + y_jitter.get((i, tcol), 0.0) for i in range(len(ang_df))], dtype=float)
        ax3B.scatter(vals, y_plot, color=tcolor, marker=tmk, s=102 if tmk=="P" else 92, edgecolors="#222222", linewidths=0.8, label=tlbl, zorder=6 if tmk=="P" else 5)
        for row_i, (yp_i, v) in enumerate(zip(y_plot, vals)):
            dx_t, dy_t = label_offsets[(row_i, tcol)]
            ax3B.text(v + dx_t, yp_i + dy_t, f"{v:.0f}°", fontsize=7.8, fontweight="bold", color=tcolor, ha="center", va="center")
    ax3B.set_yticks(y_pos); ax3B.set_yticklabels(ang_df["Benchmark"], fontsize=8.6, fontweight="bold", color="#222222")
    ax3B.set_xlim(12, 95); ax3B.set_ylim(-0.75, len(ang_df) + 0.32)
    ax3B.set_xlabel("Statistical Angle θ = arccos(√max(0, Adj. R²)) in Cross-Country Variance Space  [degrees]", fontsize=9.0, fontweight="bold", color="#222222")
    ax3B.set_title("B. What Classical Maps Capture Well, Partially, and Not at All (Adj. R²)", fontsize=10.8, fontweight="bold", pad=12, color="#111111")
    ax3B.text(28.5, len(ang_df) - 0.02, "Well Captured\n(0°–45°, Adj. R² > 0.50)", fontsize=8.0, fontweight="bold", color="#1E6091", ha="center", va="center", style="italic")
    ax3B.text(55.0, len(ang_df) - 0.02, "Partially Visible\n(45°–65°, 0.18–0.50)", fontsize=7.9, fontweight="bold", color="#9A5B00", ha="center", va="center", style="italic")
    ax3B.text(80.0, len(ang_df) - 0.02, "Blind Spot\n(65°–90°, Adj. R² < 0.18)", fontsize=8.0, fontweight="bold", color="#8E243B", ha="center", va="center", style="italic")
    ax3B.grid(axis="x", color="#E2E2E2", lw=0.6, zorder=0)
    ax3B.spines["top"].set_visible(False); ax3B.spines["right"].set_visible(False)
    handles, labels = ax3B.get_legend_handles_labels()
    fig3.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.54, 0.928), fontsize=8.2, frameon=True, facecolor="#FFFFFF", edgecolor="#CCCCCC", ncol=5, columnspacing=1.1, handletextpad=0.4)
    fig3.suptitle("Figure 3. Statistical Projection Angles Across Five Frameworks (Adjusted R²)", fontsize=13.2, fontweight="bold", y=0.985, color="#111111")
    fig3.text(0.5, 0.022, "Note: All angles are statistical angles in cross-country variance space computed from Adjusted R² (penalizing predictor count; negative Adj. R² clipped at 0 → 90°).\nZone boundaries at 45° (Adj. R² = 0.50) and 65° (Adj. R² = 0.18) are conventional cutoffs. Order Weight stays in the Blind Spot (66°–90°) across all seven benchmarks; the Rational Face does in five of seven (62°–63° for Hofstede 6D and IW + Gelfand).", ha="center", fontsize=7.8, color="#555555")
    plt.savefig("Fig3_Projection_Angles_AdjR2_FINAL_EN.png", dpi=300, bbox_inches="tight", pad_inches=0.20, facecolor="#FFFFFF")
    plt.close(fig3)
    print("All 3 final Article 2 figures generated successfully!")

if __name__ == "__main__":
    main()
