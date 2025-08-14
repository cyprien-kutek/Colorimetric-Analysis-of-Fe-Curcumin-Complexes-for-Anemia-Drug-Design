# Colorimetric Analysis of Fe-Curcumin Complexes for Anemia Drug Design

## Overview
This project explores two complementary **colorimetric methods** for determining iron content in dietary supplements, addressing the widespread issue of **iron deficiency anemia**. Nearly 20% of the world’s population is affected, with significant impacts on health and athletic performance. Main documents are in French.

The aim is to compare:
1. **A precise laboratory method** using the Fe(II)–orthophenanthroline (ferroin) complex.
2. **A low-cost, eco-friendly method** using natural curcumin extracted from turmeric.

---

## Methodology

### 1. Ferroin-Based Quantitative Analysis
- **Principle**: Fe(II) reacts with orthophenanthroline to form the red ferroin complex.
- **Measurement**: Absorbance at 510 nm via spectrophotometry (Beer–Lambert law).
- **Validation**:
  - Monte Carlo uncertainty propagation.
  - z-score compatibility check with supplement label values.
- **Additional Work**: Job’s method to determine complex stoichiometry (Fe:o-phen ≈ 1:3).

### 2. Curcumin-Based Qualitative Analysis
- **Principle**: Curcumin forms dark-blue complexes with Fe(II) or Fe(III).
- **Extraction**: Soxhlet extraction from turmeric using acetone.
- **Characterization**:
  - Thin-layer chromatography (TLC).
  - Proton NMR spectroscopy.
- **Application**: Development of a low-cost paper test kit, analyzed by smartphone RGB decomposition for field testing.

---

## Repository Contents
- **/scripts**:
  - `monte_carlo_job.py` → Monte Carlo simulation for Job’s method uncertainty.
  - `Job_Ferroine.py` → Stoichiometry data processing.
  - `Dosage_Ferro_NEW.py` → Calibration and iron quantification.

---

## Key Results
- **Ferroin method**: High precision (±0.4 mg uncertainty) and agreement with manufacturer claims.
- **Curcumin method**: Inexpensive, scalable, and eco-friendly, suitable for low-resource contexts, but qualitative.
- **Trade-off**: Accuracy vs. accessibility.

