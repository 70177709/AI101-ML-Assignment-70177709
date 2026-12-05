# Dataset: Dry Bean Dataset — Task A3

- **Source:** UCI Machine Learning Repository (ID: `602`)
- **URL:** https://archive.ics.uci.edu/dataset/602/dry+bean+dataset
- **Shape:** 13,611 samples × 16 numeric shape features; 7 imbalanced classes (`Dermason`, `Sira`, `Seker`, `Horoz`, `Cali`, `Barbunya`, `Bombay`)

## How to Load / Download

Fetch directly in Python using `ucimlrepo`:
```python
from ucimlrepo import fetch_ucirepo  # pip install ucimlrepo

dry_bean = fetch_ucirepo(id=602)
X = dry_bean.data.features
y = dry_bean.data.targets
```

Alternatively, download the dataset archive from the UCI URL above and extract it into `data/` (ignored by Git).

> **Note:** Do not commit raw `.csv` or `.zip` dataset files to GitHub.
