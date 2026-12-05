# Dataset: Wine Reviews (WineEnthusiast) — Task B2

- **Source:** Kaggle (`zynicide/wine-reviews`, file `winemag-data-130k-v2.csv`)
- **URL:** https://www.kaggle.com/datasets/zynicide/wine-reviews
- **Shape:** ~130,000 reviews × 13 columns; target: `points` (80–100)

## How to Download

1. Ensure your Kaggle API token (`kaggle.json`) is configured (`~/.kaggle/kaggle.json` or `%USERPROFILE%\.kaggle\kaggle.json`).
2. Run from inside `B2_Wine_Reviews/`:
```bash
kaggle datasets download -d zynicide/wine-reviews --unzip -p data/
```
This places `winemag-data-130k-v2.csv` inside `B2_Wine_Reviews/data/`.

> **Note:** Do not commit `.csv` or `.zip` dataset files to GitHub.
