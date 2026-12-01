# The 3D Value Cube: Geometry of Public Values and the "Price of Order"

Reproducible code, cross-wave World Values Survey (WVS) item mapping, country-level linear scores, and figure-generation scripts accompanying the four-part empirical series on three-dimensional value geometry.

* **Part 1:** [Beyond Two Axes: The 3D Geometry of Public Values and the "Price of Order"](https://kbratanych.substack.com/p/beyond-two-axes-the-3d-geometry-of)
* **Author:** Kyrylo Bratanych (economist & data analyst)

---

## Overview

Classic two-dimensional value maps—most notably the **Inglehart–Welzel cultural map**—project societies onto a modernization plane (*Traditional vs. Secular-Rational* and *Survival vs. Self-Expression*). While effective at tracking industrialization and secularization, this 2D projection merges three distinct forms of rationality:

1. **Coercive rationality** (Sector IV: *Coercive Order*)
2. **Applied rationality** (Sector VI: *Applied Rationalism*)
3. **Procedural-legal rationality** (Sector VIII: *Legal Order*)

Unfolding value space along three orthogonal axes—**Subject Scale** (*Individual ↔ Collective*), **Mode of Action** (*Spontaneous ↔ Rational*), and **Interaction Mode** (*Closed / Coercive ↔ Harmonized / Open*)—divides it into **8 sectors** grouped into **4 vertical columns**: **Will** (`I ↔ V`), **Achievement** (`II ↔ VI`), **Community** (`III ↔ VII`), and **Order** (`IV ↔ VIII`).

![Figure 1: 3D Value Cube Architecture and 65 WVS-7 Countries](article_01_price_of_order/figures/Fig1_Article1_Cube_and_OrderSpace_v4_EN.png)

### Key Empirical Findings (Part 1: WVS-7, 65 Countries, 93,124 Respondents)

* **91–98% Orthogonal Variance (Composite) & 70–77% (Order Sectors):** Using linear arithmetic (item normalization to `[0, 1]`, individual `Z`-scores, survey-weighted country means, no Softmax), **Order Weight** (`(IV + VIII) / 2`) and the **Rational Face** (`(IV + VI + VIII) / 3`) retain **90.9%–98.4%** unique variance beyond $\ln(\text{GDP per capita})$ and both Inglehart–Welzel axes; Sectors `IV` and `VIII` retain **69.8%** and **76.9%** respectively.
* **Asymmetric "Security vs. Freedom" Trade-Off:** Against external **Quality of Government (QoG, ~2022)** benchmarks (Benjamini–Hochberg FDR across 66 tests, `df = n - 5`; positive values indicate better outcomes across all indicators), **Coercive Order (`IV`)** is associated with lower homicides (`+0.39✓`) alongside lower Voice & Accountability (`-0.41✓`) and Liberal Democracy (`-0.51✓✓`), and no anti-corruption gain (`+0.03`). **Legal Order (`VIII`)** is associated with stronger Control of Corruption (`+0.41✓`) without a negative sign on freedoms (`+0.20`, `+0.18`).
* **Robustness Checks:** In joint HC3 OLS regressions (`VIF(IV) = 1.54`, `VIF(VIII) = 1.40`), results hold after removing the 3 most influential countries per outcome and after stripping all three political-regime items (`Q235, Q237, Q245`) from Sector IV (`Voice & Accountability: β = -0.19, p = 0.032`; `Liberal Democracy: β = -0.29, p = 0.006`). Under 8-region fixed effects, coercive order's homicide association disappears within regions (`-0.12`), whereas legal order and Order Weight retain their anti-corruption signs (`+0.42`, `+0.39`).
* **5-to-15-Year Stability:** Across WVS Waves 5–7 (2004–2022), Order Weight replicates at `r = 0.51–0.71` (`n = 30–42`), while Order Polarization (`VIII − IV`) replicates at `r = 0.90–0.92`.

![Figure 2: External Test Against Quality of Government Outcomes](article_01_price_of_order/figures/Fig2_Article1_QoG_Partial_Heatmap_v4_EN.png)

---

## Quick Reproduction

```bash
pip install -r requirements.txt

## Repository Structure

```text
3d-value-cube/
├── data/
│   ├── raw/                        # Place raw WVS and QoG files here (see instructions below)
│   └── processed/
│       ├── wvs_63_item_mapping.csv # Cross-wave 63-item WVS mapping across Sectors I–VIII
│       └── wvs7_63q_country_scores.csv # Precomputed linear Z-scores for 65 WVS-7 countries
└── article_01_price_of_order/
    ├── scripts/
    │   ├── 01_verify_63q_claude_round2.py   # Novelty R², BH-FDR, regional FE, joint IV+VIII OLS
    │   ├── 02_generate_figures_v3_EN.py     # Reproduces Figure 1 and Figure 2 (300 DPI)
    │   └── 03_diagnose_sector_VI.py         # Item-level diagnostic breakdown of Sector VI
    └── figures/
        ├── Fig1_Article1_Cube_and_OrderSpace_v3_EN.png
        └── Fig2_Article1_QoG_Partial_Heatmap_v3_EN.png
