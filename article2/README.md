# Article 2 — Inside the Blind Spot: How Five Classic Value Maps Fit One 3D Cube

Replication package for Part 2 of the **3D Value Cube** research series by Kyrylo Bratanych.

## Repository Contents

```text
.
├── README.md
├── Article2_Substack_FINAL_EN.md                 # Final English manuscript (Substack version)
├── 02_microdata_robustness_checks.py             # Full microdata audit (zero-overlap, UAI/ESS threat + GDP controls, range restriction)
├── 03_generate_article2_figures.py               # Reproduces all 3 publication figures (300 DPI) from country aggregates
├── data/
│   ├── Article2_Master_WVS7_AllMaps_CLEAN.csv    # WVS-7 country-level 6-sector Cube + Inglehart, CVO, Hofstede, Gelfand, Uz
│   ├── Article2_WVS_PVQ10_W5_W6.csv              # WVS Waves 5–6 country-level Cube + Schwartz PVQ-10 (raw & ipsatized)
│   └── Article2_ESS_PVQ21_Countries.csv          # ESS Rounds 8–11 country-level Schwartz PVQ-21 (34 countries, 181,633 interviews)
├── figures/
│   ├── Fig1_Cube_Inglehart_Schwartz_FINAL_EN.png
│   ├── Fig2_Cube_Other_Metrics_FINAL_EN.png
│   └── Fig3_Projection_Angles_AdjR2_FINAL_EN.png
└── logs/
    └── 01_Colab_Microdata_Verification_Log.txt   # Full verified execution output from the raw WVS-7 & ESS microdata runs
```

## Quick Start: Reproducing the Figures (No Raw Microdata Required)

All three figures in Article 2 (`Fig1`, `Fig2`, `Fig3`) and all country-level regression/angle tables can be reproduced directly from the derived country-level aggregates committed in `data/`:

```bash
pip install numpy pandas scipy matplotlib
python 03_generate_article2_figures.py
```

## Reproducing the Microdata Checks (Zero-Overlap & Threat Controls)

Under the licensing and redistribution terms of the **World Values Survey (WVS)**, **European Values Study (EVS)**, and **European Social Survey (ESS)**, raw respondent-level microdata files cannot be redistributed in this repository. Only derived country-level aggregates are included in `data/`, alongside the complete execution log in `logs/01_Colab_Microdata_Verification_Log.txt`.

To re-run `02_microdata_robustness_checks.py` from scratch (which reproduces the **Uz Clean 8Q** index, the **40-item zero-overlap Cube** without shared Inglehart–Welzel items, the **GDP-controlled threat/insecurity tests** for Hofstede `UAI` and ESS `Security`, and the **European `S_IV` range-restriction diagnostic**), download the free public-use files directly from their official archives and place them in a `./raw_data/` folder:

1. **World Values Survey Wave 7 (2017–2022, v6.0 CSV/ZIP):**
   - Official archive: https://www.worldvaluessurvey.org/WVSDocumentationWV7.jsp
   - Expected file: `F00011356-WVS_Cross-National_Wave_7_csv_v6_0.zip` (or the extracted CSV).
2. **European Social Survey (ESS Rounds 8–11, integrated CSV/ZIP with PVQ-21 and trust/fear items):**
   - Official portal: https://ess.sikt.no/ (European Social Survey Data Portal; free academic/public registration required).
   - Select Rounds 8, 9, 10, and 11 including the Human Values scale (`ipcrtiv`–`impfun` and Round 10–11 `...a` self-completion variables), `pspwght`, `aesfdrk`, `crmvct`, `hincfel`, `stflife`, `happy`, `health`, `ppltrst`, `trstplc`, and `trstlgl`.
   - Expected file: `ESS8*.zip` (or extracted CSV).
3. **Optional — Joint EVS/WVS 2017–2022 Dataset (for European `S_IV`/`S_VIII` range-restriction check):**
   - Official archive: https://www.worldvaluessurvey.org/WVSEVSjoint2017.jsp (also available via GESIS).
   - If you already generated `Cube_EVS_WVS_Joint_92.csv` from the Part 1/Part 3 pipeline, place it in `./data/` or `./raw_data/`.
4. **Optional — External Benchmarks (already merged at country level in `data/Article2_Master_WVS7_AllMaps_CLEAN.csv`):**
   - **Gelfand Cultural Tightness (2021):** Supplementary Appendix S2 of Gelfand et al. (2021), *The Lancet Planetary Health*, 5(3), e135–e144.
   - **Schwartz 7 Cultural Value Orientations (CVO):** Official country score table (`cultvalueorientationscores.xls`), ResearchGate / Israel Social Sciences Data Center.
   - **Hofstede 6D:** Publicly distributed Hofstede national culture dimension matrix (`6-dimensions-for-website`).
   - **Quality of Government (QoG) Standard Cross-Section:** https://www.gu.se/en/quality-government/qog-data (if placed in `./raw_data/`, the script uses QoG GDP automatically; otherwise it falls back to World Bank PPP per capita figures for the 34 ESS countries).

Once the files are in `./raw_data/`, run:

```bash
python 02_microdata_robustness_checks.py
```

## Notes on Methodology & Reproducibility

- All Cube scores use the exact linear six-sector Z-score arithmetic from Part 1 (`Sectors III–VIII`, no Softmax transformation).
- Statistical angles reported on Figures 1 and 3 are computed from **Adjusted $R^2$** (`θ = arccos(√max(0, Adj. R²))`) in cross-country variance space.
- Full verification output from the original Colab run on raw WVS-7 and ESS 8–11 microdata is archived verbatim in `logs/01_Colab_Microdata_Verification_Log.txt`.

## License & Citation

Code and derived country-level tables in `data/` are shared for open scientific verification and replication. Please cite the original survey programs (WVS, EVS, ESS, Schwartz, Hofstede, Gelfand, Uz, QoG) when using the underlying benchmarks.
