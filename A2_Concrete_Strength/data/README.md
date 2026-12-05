# Dataset: Concrete Compressive Strength — Task A2

- **Source:** UCI Machine Learning Repository (ID: `165`)
- **URL:** https://archive.ics.uci.edu/dataset/165/concrete+compressive+strength
- **Shape:** 1,030 samples × 8 numeric inputs; target: compressive strength in MPa (approx. 2–83)

## How to Load / Download

Fetch directly in Python using `ucimlrepo`:
```python
from ucimlrepo import fetch_ucirepo  # pip install ucimlrepo

concrete = fetch_ucirepo(id=165)
X = concrete.data.features
y = concrete.data.targets
```

Alternatively, download the raw data manually from the UCI URL above and place it in this `data/` folder (ignored by Git).

> **Note:** Do not commit raw `.csv`, `.xls`, or `.zip` dataset files to GitHub.
