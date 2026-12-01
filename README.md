# The 3D Value Cube: Geometry of Mass Values and the "Price of Order"

Reproducible code, 63-item cross-wave World Values Survey (WVS) mapping, country-level linear scores, and figure-generation scripts accompanying the analytical series on three-dimensional value geometry.

* **Part 1:** *Beyond Two Axes: The 3D Geometry of Mass Values and the "Price of Order"* — [Substack link to be added upon publication]
* **Author:** Kyrylo Bratanych (economist & data analyst)

---

## Overview

Classic two-dimensional value maps—most notably the **Inglehart–Welzel cultural map**—project societies onto a modernization plane (*Traditional vs. Secular-Rational* and *Survival vs. Self-Expression*). While effective at tracking industrialization and secularization, this 2D projection merges three distinct forms of rationality:

1. **Coercive rationality** (Sector IV: *State Machine / Coercion*)
2. **Applied rationality** (Sector VI: *Applied Rationalism*)
3. **Procedural-legal rationality** (Sector VIII: *Rule-of-Law State*)

Unfolding value space along three orthogonal axes—**Subject Scale** (*Individual ↔ Collective*), **Mode of Action** (*Spontaneous ↔ Rational*), and **Interaction Mode** (*Closed / Coercive ↔ Harmonized / Open*)—divides it into **8 sectors** grouped into **4 vertical columns**: **Will** (`I ↔ V`), **Achievement** (`II ↔ VI`), **Community** (`III ↔ VII`), and **Order** (`IV ↔ VIII`).

### Key Empirical Findings (Part 1: WVS-7, 65 Countries, 93,124 Respondents)

* **91–98% Orthogonal Variance:** Using pure linear arithmetic (item normalization to `[0, 1]`, individual `Z`-scores, survey-weighted country means, no Softmax), **Order Mass** (`(IV + VIII) / 2`) and the **Rational Face** (`(IV + VI + VIII) / 3`) retain **90.9% to 98.4%** unexplained variance beyond $\ln(\text{GDP per capita})$ and both Inglehart–Welzel axes.
* **Asymmetric "Security vs. Freedom" Trade-Off:** Against external **Quality of Government (QoG, ~2022)** benchmarks (Benjamini–Hochberg FDR across 66 tests, `df = n - 5`), coercive order (`IV`) is associated with lower homicide rates (`-0.39✓`) at a steep penalty to civic freedoms (`-0.41✓`) and liberal democracy (`-0.51✓✓`), with zero anti-corruption payoff (`+0.03`). Legal order (`VIII`) drives Control of Corruption (`+0.41✓`) with no freedom penalty, and exhibits a borderline homicide-reducing effect (`beta = -0.28, p = 0.053`) once entered jointly with `IV`.
* **15-Year Structural Stability:** Across WVS Waves 5–7 (2004–2022), Order Mass replicates at `r = +0.68` (5 years) and `r = +0.71` (15 years, `n = 30`), while Order Polarization (`VIII − IV`) replicates at `r = +0.90–0.92`.

---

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
