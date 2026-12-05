# Dataset: Breast Cancer Wisconsin (Diagnostic) — Task A1

- **Source:** UCI Machine Learning Repository (ID: `17`) / `scikit-learn` built-in dataset
- **URL:** https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic
- **Shape:** 569 samples × 30 real-valued features; binary target (`malignant`: 212, `benign`: 357)

## How to Load / Download

Option 1 (built-in `scikit-learn`, no external download required):
```python
from sklearn.datasets import load_breast_cancer

data = load_breast_cancer(as_frame=True)
X, y = data.data, data.target
```

Option 2 (via `ucimlrepo`):
```python
from ucimlrepo import fetch_ucirepo

breast_cancer = fetch_ucirepo(id=17)
X = breast_cancer.data.features
y = breast_cancer.data.targets
```

> **Note:** Do not commit raw `.csv` or `.zip` dataset files to GitHub.
