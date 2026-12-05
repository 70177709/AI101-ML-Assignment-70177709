# Dataset: Concrete Compressive Strength — Task A2

- **Source:** UCI Machine Learning Repository (ID: `165`)
- **UCI URL:** https://archive.ics.uci.edu/dataset/165/concrete+compressive+strength
- **DOI:** `10.24432/C5PK67`
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Creator:** Prof. I-Cheng Yeh (Chung-Hua University, 1998)
- **Shape:** 1,030 samples × 8 numeric input features + 1 continuous target (0 missing values)

## Citation

> Yeh, I-Cheng (1998). *Concrete Compressive Strength*. UCI Machine Learning Repository. DOI: https://doi.org/10.24432/C5PK67.
>
> Original Paper: Yeh, I-Cheng (1998). "Modeling of strength of high-performance concrete using artificial neural networks." *Cement and Concrete Research*, Vol. 28, No. 12, pp. 1797–1808. DOI: https://doi.org/10.1016/S0008-8846(98)00165-3.

## Variables & Units

| Variable | Role | Type | Unit |
|---|---|---|---|
| `Cement` | Feature | Continuous | $\text{kg/m}^3$ |
| `Blast Furnace Slag` | Feature | Continuous | $\text{kg/m}^3$ |
| `Fly Ash` | Feature | Continuous | $\text{kg/m}^3$ |
| `Water` | Feature | Continuous | $\text{kg/m}^3$ |
| `Superplasticizer` | Feature | Continuous | $\text{kg/m}^3$ |
| `Coarse Aggregate` | Feature | Continuous | $\text{kg/m}^3$ |
| `Fine Aggregate` | Feature | Continuous | $\text{kg/m}^3$ |
| `Age` | Feature | Integer (1–365) | days |
| `Concrete compressive strength` | Target | Continuous | MPa |

## How to Load / Download

Fetch directly in Python using `ucimlrepo`:

```python
from ucimlrepo import fetch_ucirepo  # pip install ucimlrepo

concrete = fetch_ucirepo(id=165)
X = concrete.data.features
y = concrete.data.targets
```

Alternatively, download the raw data manually from the UCI URL above (`https://archive.ics.uci.edu/static/public/165/data.csv`) and place it in this `data/` folder (ignored by Git).

> **Note:** Do not commit raw `.csv`, `.xls`, or `.zip` dataset files to GitHub.
