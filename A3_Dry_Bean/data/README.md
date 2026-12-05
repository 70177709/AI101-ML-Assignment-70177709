# Dataset: Dry Bean Dataset — Task A3

- **Source:** UCI Machine Learning Repository (Dataset ID: `602`)
- **URL:** https://archive.ics.uci.edu/dataset/602/dry+bean+dataset
- **DOI:** `10.24432/C50S4B`
- **License:** Creative Commons Attribution 4.0 International (**CC BY 4.0**)
- **Shape:** 13,611 samples × 16 numeric shape features (12 dimensional + 4 shape-form features), 0 missing values, 68 exact duplicate rows
- **Target Classes (7 imbalanced varieties):**
  - `DERMASON`: 3,546 (26.05%)
  - `SIRA`: 2,636 (19.37%)
  - `SEKER`: 2,027 (14.89%)
  - `HOROZ`: 1,928 (14.17%)
  - `CALI`: 1,630 (11.98%)
  - `BARBUNYA`: 1,322 (9.71%)
  - `BOMBAY`: 522 (3.84%)

## Citations

If you use this dataset, please cite both the UCI repository entry and the original creators' paper:

- **Dataset Citation:**
  > Koklu, M., & Ozkan, I. A. (2020). *Dry Bean* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C50S4B

- **Original Paper:**
  > Koklu, M., & Ozkan, I. A. (2020). Multiclass classification of dry beans using computer vision and machine learning techniques. *Computers and Electronics in Agriculture*, 174, 105507. https://doi.org/10.1016/j.compag.2020.105507

## Exact Loading Instructions

Install `ucimlrepo` (included in the repository's `requirements.txt`):
```bash
pip install ucimlrepo
```

Load the dataset directly in Python:
```python
from ucimlrepo import fetch_ucirepo

dry_bean = fetch_ucirepo(id=602)
X = dry_bean.data.features   # (13611, 16) DataFrame
y = dry_bean.data.targets    # (13611, 1) DataFrame ('Class')
```

Alternatively, download the dataset archive from the UCI URL above and place the extracted files inside `A3_Dry_Bean/data/` (ignored by `.gitignore`).

> **Note:** Do not commit raw `.csv` or `.zip` dataset files to GitHub.
