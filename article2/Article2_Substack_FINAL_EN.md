# Inside the Blind Spot: How Five Classic Value Maps Fit One 3D Cube

Classic value frameworks describe different slices of the same three-dimensional space. Testing them across five international datasets shows why flat maps miss most of social order, and where direct surveys reach their limit.

## The Short Version

In Part 1 of this series, I tested a three-dimensional Value Cube on Wave 7 of the World Values Survey (WVS-7) and found that two metrics of social order, Order Weight and the Rational Face, sit nearly orthogonal to the Inglehart–Welzel cultural map while tracking real differences in corruption, inequality, and homicide rates beyond GDP.

Here I check how five established cross-cultural frameworks fit into that same three-dimensional geometry: the Inglehart–Welzel map, three separate Shalom Schwartz datasets, Geert Hofstede’s six dimensions, and two cultural tightness indices (Michele Gelfand and Irem Uz). Rather than replacing existing sociology, the Cube maps where these frameworks overlap, what each one captures, and what all of them leave out.

Three findings stand out. First, both the Inglehart–Welzel map and Schwartz’s value axes align along the same Harmony corridor (Axis Z) and leave Order Weight and the Rational Face (Axis Y) almost entirely unexplained (statistical angles of 71°–90°, Adjusted R²). This holds even when classic maps are combined and even after removing all shared survey items. Second, one-dimensional tightness scales cannot substitute for a measure that separates how much order a society wants from what kind: Gelfand’s index tilts toward coercive order while missing legal order, whereas Uz’s index tracks the rational face without separating coercion from law. Meanwhile, two scales often associated with rule preference point opposite to rational order: Hofstede’s Uncertainty Avoidance tracks feeling unsafe in one’s neighborhood (even after controlling for GDP), while Schwartz’s Security value in Europe tracks low interpersonal trust, financial strain, and fear. Third, across more than 326,000 Schwartz survey interviews worldwide and in Europe, self-reported Power and Achievement correlate negatively with legal order even on raw scores and after controlling for GDP and Inglehart’s axes, marking the boundary where direct self-reports become unreliable.

---

## 1. Why Map Five Frameworks Into One 3D Space?

The Value Cube organizes public values along three orthogonal coordinates:

1. **Axis X (Subjective ↔ Objective):** scale of the subject, from private individual interest to the collective.
2. **Axis Y (Spontaneous ↔ Rational):** mode of regulation, from impulse, lived experience, and custom to rules, procedures, and verifiable methods.
3. **Axis Z (Closed ↔ Harmonized):** mode of interaction, from scarcity, coercion, and zero-sum competition to cooperation and rule-based openness.

As in Part 1, all main calculations rest strictly on the **six-sector Measurable Core (Sectors III–VIII, 55 items)**. Sectors I and II are excluded from all axis computations and examined separately in Section 5.

To guard against common-method variance, I separate the external benchmarks into two groups from the start:

* **Independent survey datasets (primary evidence):**
  * **Schwartz 7 Cultural Value Orientations (CVO):** teacher and student samples collected with a completely separate instrument (`N = 41` countries matched to WVS-7).
  * **Hofstede 6D:** national cultural dimensions (`N = 37–48` countries).
  * **Gelfand Cultural Tightness (2021):** parsed programmatically from *The Lancet Planetary Health* Appendix S2 (57 countries; `N = 33` matched to WVS-7 and `N = 45` to Joint EVS/WVS).
  * **European Social Survey (ESS, Rounds 8–11, PVQ-21):** 181,633 respondents across 34 countries (`N = 31` matched to Joint EVS/WVS).
* **Within-WVS benchmarks (audited with zero-overlap controls):**
  * **Inglehart–Welzel 2D map:** WVS-7 (`N = 63` countries), paired with a stripped 40-item Cube that drops all 14 items shared with Inglehart’s indices (`N = 62`).
  * **Schwartz PVQ-10:** WVS Waves 5 and 6 (`145,145` valid respondents answering both blocks across `74` unique countries).
  * **Uz Moral Tightness (2015):** WVS-7 (`N = 65` countries), rebuilt on 8 clean moral items after removing the 4 items shared with the Cube.

### Falsifiability Criteria

In a three-dimensional space, any variable can be projected somewhere. Simply claiming that "existing maps fit the Cube" would be unfalsifiable. To anchor the audit, I apply three explicit disconfirming criteria (note: these formal threshold cutoffs were finalized during post-analysis peer-review stress-testing rather than pre-registered):

1. **Redundancy of Axis Y:** If any two-dimensional map (especially an independent one like Schwartz 7 CVO) explains more than half of cross-country variance in Harmony Z (`Adj. R² > 0.50`) while also capturing a meaningful share (`Adj. R² > 0.25`) of Order Weight or the Rational Face, then Axis Y is not an independent dimension.
2. **Breakdown of the order split:** If independent tightness or order indices correlate with Coercive Order (IV) and Legal Order (VIII) in the same direction yet fail to track Order Weight, or contradict the `IV ↔ VIII` distinction altogether.
3. **Shared-questionnaire artifact:** If removing overlapping WVS items collapses the orthogonality of Axis Y relative to Inglehart, or reverses the main patterns on independent datasets (CVO, Hofstede, Gelfand, ESS).

---

## 2. Inglehart–Welzel and Schwartz: One Corridor, One Blind Spot

In academic practice, the Inglehart–Welzel map and Shalom Schwartz’s value system rarely share the same coordinate grid. The first grew out of political sociology around modernization and secularization. The second grew out of cross-cultural psychology around personal motivations.

Projecting the six-sector Cube onto its `(X, Z)` slice with Axis Y collapsed to zero shows that both frameworks sit almost entirely within the `(X, Z)` plane; adding Axis Y explains at most 1% more Adjusted R².

**[Insert Figure 1: `Fig1_Cube_Inglehart_Schwartz_FINAL_EN.png`]**

Panel A of Figure 1 shows the schematic three-dimensional layout of the six-sector working core. Panel B reports the exact **statistical angles** in cross-country variance space, computed from Adjusted R² to penalize predictor count (`θ = arccos(√max(0, Adj. R²))`, where `90°` means no variance explained beyond chance).

Computing all axes strictly on the six working sectors (`X_u6, Y_u6, Z_u6`) yields two clear results.

First, inside the `(X_u6, Z_u6)` plane, both Inglehart axes and Schwartz’s primary axis (Openness vs. Conservation in PVQ-10; Autonomy vs. Embeddedness in 7 CVO) point in nearly the same direction, upward along the **Harmony Axis (Z)** from the closed collective corner toward the harmonized upper tier. Schwartz’s secondary axis (Self-Transcendence vs. Self-Enhancement; Egalitarianism vs. Hierarchy) diverges by roughly 25° to 40°. Schwartz did not define Harmony as a standalone axis, yet his independent teacher and student samples indirectly corroborate Axis Z as the dominant cross-country gradient.

Second, neither framework reaches into **Axis Y (Rational Order)**. Across all three datasets, statistical angles to the Rational Face and Order Weight fall between **71° and 90°** (and **70° to 77°** for Relative Axis Y). On the completely independent Schwartz 7 CVO dataset (`N = 41`), Adjusted R² for both Order Weight and the Rational Face drops below zero (`90.0°`).

This explains two recurring blind spots in flat cultural maps. On Schwartz’s circle, Tradition (III) and Coercive Order (IV) merge into a single *Conservation* wedge. On Inglehart’s map, societies with very different institutional and technical density land side by side.

Removing shared questionnaire items inside WVS-7 sharpens the point. When all 14 items shared with the Inglehart–Welzel indices (religion, obedience, abortion, homosexuality, national pride, interpersonal trust, petitions, and postmaterialism) are stripped from the Cube, the overlap with Secular-Rational values drops by roughly half (`R²` falls from `0.60` to `0.28`), while the link to Self-Expression holds (`R² = 0.55`). More importantly, **Inglehart’s Adjusted R² for zero-overlap Order Weight and Rational Face falls below zero (`90.0°`)**.

> **How It Was Tested (Six-Sector Basis, Adjusted R², and Zero-Overlap Control)**
> * **Pure 6-sector projection `(X_u6, Z_u6)` → Inglehart 2D (WVS-7, `N = 63`):** Procrustes congruence `r = 0.800` (`Adj. R² = 0.585` for Secular-Rational; `0.671` for Self-Expression). Adding `Y_u6` shifts those figures to `0.583` and `0.681` (≤ 1% gain).
> * **Zero-overlap control (40 of 55 Cube items, `N = 62`):** Every stripped sector correlates with its full version at `r = 0.90–1.00`. Procrustes congruence with Inglehart holds at `r = 0.642` (`R² = 0.276` Secular-Rational, `0.548` Self-Expression; adding `Y` adds `+0.001` and `+0.008`). Inglehart’s `Adj. R²` for zero-overlap Order Weight (`−0.006`) and Rational Face (`−0.004`) drops below zero.
> * **Independent benchmark, Schwartz 7 CVO 2D (`N = 41`):** `Adj. R² = 0.662` for Harmony (Z), `0.055` for Relative Axis Y, `−0.030` for the Rational Face, and `−0.042` for Order Weight.
> * **WVS PVQ-10 2D (`N = 74` unique countries):** `Adj. R² = 0.582` for Harmony (Z), `0.121` for Relative Axis Y, `0.071` for Order Weight, and `0.025` for the Rational Face.
> * **Principal Components Audit on the 6 working sectors (WVS-7, `N = 65`):** `PC1` (`54.4%` of variance) tracks Inglehart (`r = 0.71–0.85`). `PC2` (`22.8%`) tracks the Rational Face (`r = +0.94`) and Order Weight (`r = +0.83`). Orthogonality between `PC1` and `PC2` is mathematical by construction; the empirical finding is that the second largest independent axis of cross-country variation is specifically the Rational Face.

---

## 3. Tightness Indices and Hofstede’s Six Dimensions

Two-dimensional modernization maps are not the only tools in comparative sociology. Researchers also rely on cultural tightness indices (*Tightness–Looseness*) and Geert Hofstede’s six-dimensional model. I tested where each of these scales points relative to the Cube’s axes and diagonals.

**[Insert Figure 2: `Fig2_Cube_Other_Metrics_FINAL_EN.png`]**

Panel A of Figure 2 shows the schematic three-dimensional directions of these external scales inside the Cube. Panel B lists the exact acute statistical angles (`θ = arccos(|r|)`) and correlations in cross-country variance space.

### Cultural Tightness: Gelfand vs. Clean Uz

Two leading tightness scales illustrate what any single-axis measure of order leaves behind:

* **Michele Gelfand’s Tightness Index (2021, independent dataset)** measures perceived strictness of social norms and intolerance of deviance. Inside the Cube, it runs along the diagonal between **Coercive Order (IV)** and **Free Autonomy (V)**. It captures coercive pressure clearly, yet shows no positive link to **Legal Order (VIII)**.
  As a result, **Germany (`+0.13`)** and **Japan (`+0.19`)** receive nearly the same tightness scores as **China (`+0.19`)** and **Turkey (`+0.29`)**. On the loose pole, the **Netherlands (`−0.54`)** sits beside **Russia (`−0.47`)**, **Ukraine (`−0.44`)**, and **Mexico (`−0.35`)**.
* **Irem Uz’s Moral Tightness Index (2015, rebuilt on 8 clean WVS-7 items)** measures low dispersion in moral judgments. Removing the 4 items that overlap with the Cube leaves the index virtually unchanged (`r = +0.990` with the full 12-item version). Its vector points straight into the **Rational Face** (Applied Rationalism VI and Order Weight), touching both Coercive (IV) and Legal (VIII) sectors with the same positive sign. The trade-off is complete blindness to **Order Polarization (`r = +0.045`)**.

Neither scale contradicts the Cube. Each captures one slice of order, yet Gelfand misses legal order and Uz cannot tell law apart from coercion.

### Hofstede’s Six Dimensions and a Direct Test of Insecurity Scales

Five of Hofstede’s six independent dimensions map onto clear axes and diagonals of the Cube:

* **Individualism (`IDV`) and Power Distance (`PDI`)** run opposite each other along the vertical **Harmony Axis (Z)**, from Tradition (III) toward Universal Empathy (VII) and Legal Order (VIII). Both are orthogonal to Axis Y.
* **Long-Term Orientation (`LTO`)** aligns along the spatial diagonal from **Tradition (III)** to **Applied Rationalism (VI)**, contrasting pragmatic future planning with reliance on custom.
* **Indulgence vs. Restraint (`IVR`)** follows the diagonal from **Coercive Order (IV)** to **Free Autonomy (V)**, leaning away from the Rational Face toward personal spontaneity.
* **Uncertainty Avoidance (`UAI`)**, often taught as a preference for strict rules and structured order, points **opposite to the Rational Face and Order Weight** (`r = −0.43` and `−0.39`). In this sample, the top scores belong to **Greece (112), Guatemala (101), Uruguay (100), and Russia (95)**, while the lowest belong to **Singapore (8), Hong Kong (29), Vietnam (30), China (30), and the UK (35)**.
  A direct check against threat and well-being items in WVS-7 clarifies what `UAI` tracks (keeping in mind the five-decade gap since the 1970s IBM surveys): `UAI` shows no link to general unhappiness or life dissatisfaction, yet correlates significantly with **feeling unsafe in one’s neighborhood (`r = +0.50`)** — and that link **strengthens to `r = +0.54` (`p < 0.001`) after controlling for `ln(GDP)`**, alongside financial dissatisfaction (`r = +0.36`, `p = 0.034`). Its negative link to the Rational Face (`−0.44`) and Order Weight (`−0.40`) also holds beyond GDP.
* Schwartz’s **Security** value in the European Social Survey (`N = 34` countries) behaves in a parallel, sharper way. It correlates negatively with Legal Order (`r = −0.66`). Direct tests inside the ESS confirm that Security tracks **perceived vulnerability and low interpersonal trust** rather than rule-based order. Even after controlling for `ln(GDP)` across 33 European countries, ipsatized Security stays strongly linked to low interpersonal trust (`+0.52`), financial strain (`+0.48`), fear of walking alone in the dark (`+0.42`), and life dissatisfaction (`+0.41`), while raw Security keeps its strong link to low interpersonal trust (`+0.55`) and distrust in courts (`+0.37`). By contrast, links to police trust and reported victimization weaken past `p = 0.05` once GDP is controlled.
* One dimension sits outside the Cube’s working core: **Masculinity (`MAS`)** shows no meaningful relationship with either the six-sector Cube or Inglehart (`Adj. R² < 0`). Whether `MAS` reflects 1970s corporate survey artifacts or the excluded lower individual tier (Sectors I–II) cannot be tested with these data. It remains an open boundary of the model.

> **How It Was Tested (Independent Scales and GDP-Controlled Threat Checks)**
> * **Gelfand Tightness (Appendix S2, *Lancet Planet. Health* 2021; `N = 33` WVS-7 / `N = 45` Joint EVS/WVS):** Against Inglehart 2D, `Adj. R² = +0.016` (`N = 32`). Cube links: `S_IV` `r = +0.61` (`+0.63` across 45 EVS/WVS countries), diagonal `IV ↔ V` `−0.58`, `S_III` `+0.50`, `S_VI` `+0.50`, Rational Face `+0.45`, Order Weight `+0.38`, and `S_VIII` `−0.18` (partial `r = −0.02, p = 0.90` beyond GDP and Inglehart).
> * **Uz Clean 8Q Moral Tightness (`N = 65`, excluding `Q181, Q182, Q184, Q185`):** `r = +0.990` with the 12-item score; `r = +0.455` with Gelfand (`N = 33`). Cube links: `S_VI` `+0.48`, Rational Face `+0.47`, Relative Axis Y `+0.45`, Order Weight `+0.39`, `S_IV` `+0.18`, `S_VIII` `+0.25`, Order Polarization `+0.045`.
> * **Hofstede 6D (`N = 39–48`):** `IDV` / `PDI` with Harmony Z: `+0.72` and `−0.71` (with Axis Y: `+0.03` and `−0.06`). `LTO` with diagonal `III ↔ VI`: `+0.46`. `IVR` with diagonal `IV ↔ V`: `+0.45`. `MAS` against the 6-sector Cube: `Adj. R² = −0.048` (against Inglehart: `−0.038`).
> * **Direct threat checks with `ln(GDP)` controls for `UAI` (`N = 36–39`) and ESS `Security` (`N = 33–34`):**
>   * `UAI`: vs. Rational Face `r = −0.43` (`−0.44` ctrl GDP, `p = 0.009`), Order Weight `−0.39` (`−0.40` ctrl GDP, `p = 0.018`); vs. unsafe neighborhood (`Q131`) `+0.50` (`+0.54` ctrl GDP, `p = 0.0008`), financial dissatisfaction (`Q50`) `+0.31` (`+0.36` ctrl GDP, `p = 0.034`), life dissatisfaction (`Q49`) `+0.06`, unhappiness (`Q46`) `+0.08`.
>   * ESS `Security` (ipsatized, zero-order → ctrl `ln(GDP)`): low interpersonal trust `+0.77 → +0.52` (`p = 0.003`; raw `+0.69 → +0.55`, `p = 0.001`), financial strain `+0.75 → +0.48` (`p = 0.005`), fear of walking in the dark `+0.54 → +0.42` (`p = 0.016`), life dissatisfaction `+0.72 → +0.41` (`p = 0.021`), low trust in courts `+0.68 → +0.32` (`p = 0.071`; raw `+0.61 → +0.37`, `p = 0.036`), low trust in police `+0.64 → +0.23` (`p = 0.20`), reported victimization `−0.48 → −0.25` (`p = 0.17`).

---

## 4. Visibility Zones: What Remains Unique Beyond All Five Maps?

Putting all individual frameworks and their combinations onto a single scale of Adjusted R² statistical angles shows exactly what classic maps capture and what they leave behind.

**[Insert Figure 3: `Fig3_Projection_Angles_AdjR2_FINAL_EN.png`]**

Figure 3 divides the space into three zones using conventional cutoffs at `45°` (`Adj. R² = 0.50`) and `65°` (`Adj. R² = 0.18`):

1. **Well Captured (`0°–45°`):** Every benchmark captures the **Harmony Axis (Z)** (`25°–40°`). Six-dimensional **Hofstede 6D** also enters this zone on **Order Polarization** (`34°`). Notably, `IDV` and `PDI` alone reach only `47°` (`Adj. R² = 0.463`), suggesting that the jump to `34°` arises from combining all six predictors across 37 countries rather than from `IDV` and `PDI` alone.
2. **Partially Visible (`45°–65°`):** Across all two-dimensional maps and their pairings (`46°–57°`), **Order Polarization (`VIII − IV`)** sits in the middle band. Flat maps catch its shadow because Legal Order belongs to the upper harmonized tier (`Z+`) while Coercive Order belongs to the lower tier (`Z−`). Two multi-predictor benchmarks also edge just inside this band on the **Rational Face**: **Hofstede 6D (`62°`, `Adj. R² = 0.217`)** and **Inglehart + Gelfand (`63°`, `Adj. R² = 0.207`)**.
3. **Blind Spot (`65°–90°`):** **Order Weight** stays in the blind spot across all seven benchmarks without exception (`66°–90°`), and the **Rational Face** does too in five of seven (`80°–90°`). Once predictor count is penalized through Adjusted R², combining Inglehart with Schwartz, combining Inglehart with Gelfand, or deploying all six Hofstede dimensions still leaves Order Weight largely unexplained.

Beyond placing existing frameworks in one coordinate system, the 3D Cube adds three concrete analytical gains:

1. **Joint measurement of order density and source of rules in mass survey data.** Even combining Inglehart 2D with independent Schwartz 7 CVO 2D leaves almost all variance in Order Weight (`Adj. R² = 0.009`) and the Rational Face (`Adj. R² < 0`) unexplained. The Cube measures rule density and the source of rules (coercion vs. law) simultaneously.
2. **Separating four distinct rationalities.** Rather than conflating rationality with secularism (Inglehart) or everyday norm strictness (Gelfand), the Cube separates private calculation (II), coercive hierarchy (IV), applied technical method (VI), and procedural law (VIII) into four vertices.
3. **An a priori grid as a diagnostic tool.** Bottom-up factor models retain only whatever clusters cleanly in a given questionnaire. A fixed `2 × 2 × 2` lattice marks missing or distorted cells up front, turning measurement bias into a testable question.

> **How It Was Tested (Adjusted R² for Combined Classical Maps)**
> * **Inglehart 2D + Schwartz PVQ-10 2D (`N = 74`):** Harmony Z `Adj. R² = 0.822`, Order Polarization `0.473`, Order Weight `0.093` (relative `0.130`), Rational Face `0.028`.
> * **Inglehart 2D + Independent Schwartz 7 CVO 2D (`N = 40`):** Harmony Z `0.770`, Order Polarization `0.482`, Order Weight `0.009` (relative `0.060`), Rational Face `−0.032`.
> * **Inglehart 2D + Gelfand Tightness (`N = 32`):** Harmony Z `0.765`, Order Polarization `0.461`, Order Weight `0.124` (relative `−0.013`), Rational Face `0.207`.
> * **Hofstede 6D (`N = 37`):** Harmony Z `0.728`, Order Polarization `0.687` (`IDV + PDI` alone: `0.463`), Order Weight `0.164` (relative `−0.020`), Rational Face `0.217`.

---

## 5. The Lower Individual Tier: Why Direct Surveys Distort Power and Achievement

In Part 1, I excluded the lower subjective tier, **Sector I (Impulse)** and **Sector II (Private Gain and Ambition)**, from the working core. Cross-checking against two major Schwartz instruments, the global **WVS PVQ-10 (`N = 74` countries)** and the independent European **ESS PVQ-21 (`181,633` respondents, `31` countries matched to Joint EVS/WVS)**, shows that this distortion is not peculiar to WVS wording.

Two distinct layers affect self-reports on the lower tier.

First, **general agreement bias (`MRAT`)** shifts raw scores upward in traditional societies (`r = +0.77` between individual mean rating `MRAT` and Sector III Tradition). Ipsatization (subtracting each respondent’s personal mean) removes this shift and restores strong positive correlations between upper-tier Schwartz values (Universalism, Self-Direction, Benevolence) and Legal Order (`S_VIII`).

Because ipsatization forces all ten values to sum to zero, some negative correlations after centering could be mechanical. The decisive check is therefore the **raw, non-ipsatized scores**. Even without mean-centering, **Power** and **Achievement** (the closest psychological counterpart to Sector II) correlate strongly and negatively with Legal Order (`S_VIII`) both globally (`−0.58` and `−0.49`) and across Europe (`−0.47` and `−0.38`). Combining Power and Achievement within the same WVS Waves 5–6 sample (`N = 74`) yields `r = −0.58` raw and `−0.62` ipsatized. Crucially, this is not merely a wealth artifact: controlling for `ln(GDP)` and both Inglehart axes (`N = 46`) weakens the correlation, yet it remains statistically significant at **`r = −0.31` (`p = 0.043`)** on both raw and ipsatized scores.

| Schwartz Value | Global WVS PVQ-10 (`N=74`): Raw vs. Legal VIII | Global WVS PVQ-10 (`N=74`): Ipsat. vs. Legal VIII | Europe ESS PVQ-21 (`N=31`): Raw vs. Legal VIII | Europe ESS PVQ-21 (`N=31`): Ipsat. vs. Legal VIII | Europe ESS PVQ-21 (`N=31`): Ipsat. vs. Coercive IV\* |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Universalism** *(upper tier)* | `+0.18` | **`+0.63`** | `+0.54` | **`+0.59`** | `+0.02` |
| **Self-Direction** *(upper tier)* | `+0.05` | **`+0.48`** | `+0.54` | **`+0.63`** | `−0.21` |
| **Benevolence** *(upper tier)* | `−0.01` | **`+0.45`** | `+0.68` | **`+0.72`** | `+0.02` |
| **Hedonism** | `−0.15` | `+0.07` | `+0.44` | `+0.42` | `−0.02` |
| **Tradition** | `−0.25` | `−0.04` | `−0.30` | `−0.50` | `+0.20` |
| **Security** *(insecurity/distrust)* | `−0.31` | `−0.05` | `−0.48` | **`−0.66`** | `−0.02` |
| **Conformity** | `−0.35` | `−0.11` | `−0.14` | `−0.21` | `+0.01` |
| **Stimulation** | `−0.32` | `−0.09` | `+0.09` | `+0.05` | `+0.09` |
| **Power** *(lower tier, Sector II)* | **`−0.58`** | **`−0.51`** | **`−0.47`** | **`−0.54`** | `−0.06` |
| **Achievement** *(lower tier, Sector II)* | **`−0.49`** | **`−0.53`** | **`−0.38`** | **`−0.50`** | `+0.01` |

*\*Note on the European `vs. Coercive IV` column: Across the 31 European ESS countries, the cross-country spread of Coercive Order (`SD = 0.097`, range `−0.30` to `+0.045`) is 2.5 times narrower than in global WVS-7 (`SD = 0.246`, range `−0.52` to `+0.63`). Near-zero correlations with `S_IV` in Europe therefore reflect range restriction rather than proof of blindness inside Europe. In addition, the European `S_IV` and `S_VIII` scores come from the Joint EVS/WVS dataset, which uses a narrower cross-survey item set than the 62-item WVS-7 core.*

The country ranking in the European Social Survey illustrates the inversion concretely. The highest declared importance of personal power, wealth, and status appears in **Russia (`+0.48`), Lithuania (`+0.48`), Bulgaria (`+0.45`), Italy (`+0.43`), and Montenegro (`+0.40`)**. The lowest appears in **Finland (`−0.55`), France (`−0.52`), Spain (`−0.49`), Iceland (`−0.38`), and Sweden (`−0.32`)**.

Survey data alone cannot definitively separate three competing explanations for this pattern:

1. **Normative social-desirability filter (working hypothesis):** Stronger legal and egalitarian norms (`Z+`) discourage respondents from publicly endorsing personal dominance or status-seeking (`Z−`) in interviews, even when private ambition remains active through markets and professions.
2. **Reference-group effect (Heine et al., 2002):** Respondents rate their own ambition against local cultural baselines, systematically shifting cross-country Likert comparisons.
3. **Genuine cultural differences:** As Schwartz’s own work documents, Western and Northern European societies genuinely endorse egalitarian norms more strongly and status hierarchy less strongly.

Without an external behavioral benchmark (such as entrepreneurship rates or wealth concentration), the social-desirability filter remains a working hypothesis rather than a settled mechanism. Yet the practical implication for survey modeling is the same regardless of which share belongs to each mechanism: **direct self-reports are unreliable for the lower individual tier (Sectors I–II), which must be measured with behavioral and institutional data instead**.

> **How It Was Tested (Within-Wave Controls, Cross-Wave Lag, Europe, and Individuals)**
> * **Same-wave global sample (WVS W5–W6, `N = 74` unique countries):** Combined Power + Achievement vs. `S_VIII` gives `r = −0.579` raw (`p < 0.0001`) and `r = −0.617` ipsatized (`p < 0.0001`). Controlling for `ln(GDP)` (`N = 46`): raw `−0.445` (`p = 0.002`), ipsatized `−0.355` (`p = 0.017`). Controlling for `ln(GDP)` and both Inglehart axes (`N = 46`): raw `−0.309` (`p = 0.044`), ipsatized `−0.310` (`p = 0.043`).
> * **Cross-wave lag check (W5–W6 PVQ-10 vs. WVS-7 `S_VIII`, 8–12 year gap, `N = 50`):** Raw Power + Achievement still correlates at `r = −0.539` (`p = 0.0001`; `−0.429` beyond `ln(GDP)`), while ipsatized weakens to `−0.327` (`p = 0.021`).
> * **Independent European check (ESS 8–11 PVQ-21, `181,633` respondents, `N = 31` countries):** Combined ipsatized Power + Achievement vs. `S_VIII` (Joint EVS/WVS) gives `r = −0.556` (`p = 0.0012`); raw scores keep the same negative sign (`Power −0.47`, `Achievement −0.38`).
> * **Within-country individual level (WVS W5–W6, `N = 145,145`):** After subtracting country means, the negative direction persists (`r = −0.102`; pooled `r = −0.177`). The magnitude is small and documents only directional consistency within countries.

---

## 6. Verdict on Falsifiability, Limits, and What Comes Next

Returning to the three falsifiability criteria set in Section 1, none of the disconfirming conditions occurred:

1. **Axis Y is not redundant:** No two-dimensional map (including independent Schwartz 7 CVO) and no combination of maps crosses the `0.25` Adjusted R² threshold on either Order Weight or the Rational Face. Across all seven benchmarks, Order Weight stays at or below `Adj. R² = 0.16` (`66°–90°`), and the Rational Face stays at or below `0.22` (peaking at `0.217` for Hofstede 6D and `0.207` for Inglehart + Gelfand, while dropping below zero for Inglehart and CVO).
2. **The order split holds externally:** Gelfand’s index and Clean Uz (8Q) do not contradict the `IV ↔ VIII` structure; they bracket it from two sides, with Gelfand tracking coercive order and Uz tracking the rational face without separating coercion from law.
3. **Results survive item separation:** Stripping all overlapping WVS items from both Uz (8Q) and the Cube (40Q zero-overlap check against Inglehart) preserves the blind spot, pushing Inglehart’s Adjusted R² for Order Weight and the Rational Face below zero.

At the same time, this audit marks three clear limits of the Cube:

1. **Partial coverage of classic variance:** The 3D Cube does not replace existing maps. Classic maps explain 58–82% of the Harmony Axis (`Adj. R²`), while Hofstede’s Masculinity (`MAS`) lies completely outside the six-sector working core.
2. **Sensitivity of Axis X:** Across the six working sectors without Sectors I and II, Axis Z is nearly invariant (`r = 0.96` against the 8-sector version) and Axis Y is stable (`r = 0.83`), whereas Axis X shifts substantially (`r = 0.39`). All analyses in this series therefore remain strictly anchored to the six-sector core.
3. **Open hypothesis on the main diagonal (`I ↔ VIII`):** The theoretical trajectory from raw impulse to legal restraint, echoing Norbert Elias’s *Civilizing Process* and North, Wallis, and Weingast’s open-access orders, remains an untested hypothesis here because direct mass surveys cannot cleanly measure its lower pole.

With the 3D geometry calibrated against five established frameworks and its boundaries explicitly drawn, the next step is regional resolution. In Part 3, I apply the Cube to Europe (39 countries in the Joint EVS/WVS dataset plus 181,633 respondents in the ESS) to examine how different types of social order diverge inside Europe and how value profiles split across generations and education levels.

---

## Technical Appendix: Robustness Checks

Four checks verify that the core findings do not depend on ecological aggregation, wave duplication, shared survey items, or manual data transcription:

1. **Individual-level test (ecological fallacy check, `N = 145,145` respondents across 74 countries in WVS W5–W6).** Because respondents in Waves 5 and 6 answered both the Cube items and Schwartz PVQ-10, I tested the projection directly on individuals, both pooled and within-country demeaned (removing all cross-country differences). Individual-level R² values are naturally low due to single-item noise in PVQ-10, yet the relative gap holds: within countries, Schwartz’s two axes explain 4 to 10 times more variance in Autonomy `S_V` (`R² = 0.043`) and Harmony `Z` (`0.023`) than in the Rational Face (`0.009`) or Coercive Order `S_IV` (`0.004`).
2. **Separate wave checks (Wave 5 vs. Wave 6 vs. 74 unique countries).** Because 32 countries appear in both Waves 5 and 6, I re-estimated the PVQ-10 regressions separately by wave (`Adj. R²`):
   * **Wave 5 (`N = 46`):** Harmony Z `+0.652`, Order Weight `−0.002`, Rational Face `+0.004`.
   * **Wave 6 (`N = 60`):** Harmony Z `+0.457`, Order Weight `+0.097`, Rational Face `+0.070`.
   * **74 unique countries (main average):** Harmony Z `+0.582`, Order Weight `+0.071`, Rational Face `+0.025`.
3. **Zero-overlap item audits.** Removing all 14 items shared with Inglehart–Welzel (`Q6, Q15, Q17, Q45, Q57, Q152–Q155, Q171, Q182, Q184, Q209, Q254`) leaves 40 working items (`N = 62`) whose `Adj. R²` against Inglehart is `−0.006` for Order Weight and `−0.004` for the Rational Face. Removing all 4 Cube-overlapping items (`Q181, Q182, Q184, Q185`) from Uz’s moral index leaves 8 clean items (`r = +0.990` with the 12-item version).
4. **Programmatic reproducibility.** Gelfand’s 2021 Tightness Index (57 countries) was parsed programmatically (`pdfplumber`) from *The Lancet Planetary Health* Supplementary Appendix S2. Schwartz’s 7 CVO scores were read directly from `cultvalueorientationscores.xls`, averaging sub-national samples (Germany, Canada, Switzerland, Israel) to country level (`N = 41` matches). For ESS Rounds 8–11 (`181,633` respondents), all 21 PVQ-21 base items were merged with their `...a` self-completion counterparts introduced in Rounds 10–11, recovering `1,033,153` item responses. All Cube scores use the exact linear 6-sector Z-score arithmetic from Part 1 with no Softmax transformation.

Reproducible Python scripts, merged country datasets, and figure-reproduction code are available on GitHub: https://github.com/bratanych/3d-value-cube.

**About the author:** Kyrylo Bratanych is an economist and data analyst (MSc in International Economics) exploring how institutional economics, quantitative modeling, and value geometry intersect in cross-country data.

**Note on methodology:** Large language models were used as technical assistants for Python scripting, robustness checks, statistical peer-review stress-testing, and editing; the conceptual framework, hypotheses, data interpretation, and responsibility for all conclusions are solely the author’s.
