# Dataset: Breast Cancer Wisconsin (Diagnostic) — Task A1

- **Source:** UCI Machine Learning Repository (ID: `17`) / `scikit-learn` built-in dataset
- **URL:** https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic
- **DOI:** https://doi.org/10.24432/C5DW2B
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Creators:** William H. Wolberg, Olvi L. Mangasarian, and W. Nick Street (1995)
- **Shape:** 569 samples × 30 real-valued cell-nucleus features; 0 missing values
- **Class Distribution:** `Malignant` = 212 (37.26%), `Benign` = 357 (62.74%)

## Target Class Encoding (Important)

In `scikit-learn`'s built-in `load_breast_cancer()`, the default target encoding is `0 = malignant` and `1 = benign`.  
For Task A1 clinical screening, **the positive class (`1`) MUST represent Malignant** and **`0` represents Benign**. Always apply the explicit remapping below immediately after loading:

```python
from sklearn.datasets import load_breast_cancer

data = load_breast_cancer(as_frame=True)
X = data.data.copy()
# Remap so that Malignant = 1 (positive class) and Benign = 0 (negative class)
# In sklearn: target_names = ['malignant', 'benign'] -> 0 = malignant, 1 = benign
y = (data.target == 0).astype(int)
y.name = "diagnosis_malignant"

assert (y == 1).sum() == 212 and (y == 0).sum() == 357
```

## How to Load / Download

### Option 1: Built-in `scikit-learn` (Offline & Reproducible — Used in `A1_notebook.ipynb`)
```python
from sklearn.datasets import load_breast_cancer

data = load_breast_cancer(as_frame=True)
X = data.data.copy()
y = (data.target == 0).astype(int)  # 1 = Malignant (212), 0 = Benign (357)
```

### Option 2: Direct from UCI ML Repository via `ucimlrepo`
```python
from ucimlrepo import fetch_ucirepo

breast_cancer = fetch_ucirepo(id=17)
X = breast_cancer.data.features.copy()
y = (breast_cancer.data.targets["Diagnosis"] == "M").astype(int)  # 1 = Malignant, 0 = Benign
```

## Feature Summary (30 Features)

Ten real-valued descriptors are computed for each cell nucleus from digitized fine-needle aspirate (FNA) images—`radius`, `texture`, `perimeter`, `area`, `smoothness`, `compactness`, `concavity`, `concave points`, `symmetry`, and `fractal dimension`—reported across three summary statistics: **mean** (10 features), **standard error** (10 features), and **worst** / largest mean of three largest values (10 features).

## Citation

> Wolberg, W. H., Mangasarian, O. L., & Street, W. N. (1995). *Breast Cancer Wisconsin (Diagnostic)* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5DW2B.

> **Note:** Do not commit raw `.csv` or `.zip` dataset files to GitHub.
