# Dataset: Women's E-Commerce Clothing Reviews — Task B3

- **Source:** Kaggle (`nicapotato/womens-ecommerce-clothing-reviews`)
- **URL:** https://www.kaggle.com/datasets/nicapotato/womens-ecommerce-clothing-reviews
- **License:** CC0 1.0 Universal (`CC0-1.0`, Public Domain Dedication)
- **Raw Shape:** 23,486 reviews × 10 columns (plus CSV index column `Unnamed: 0`, loaded via `index_col=0`)
- **Cleaned Shape (after dropping 845 rows with empty `Review Text`):** 22,641 reviews × 10 columns
- **Target Variable:** `Rating` (integer star rating `1` to `5`, heavily skewed toward `5`)
  - `Rating = 1`: 821 (3.63%)
  - `Rating = 2`: 1,549 (6.84%)
  - `Rating = 3`: 2,823 (12.47%)
  - `Rating = 4`: 4,908 (21.68%)
  - `Rating = 5`: 12,540 (55.39%)

## Strict Leakage Exclusion (`Recommended IND`)

The column `Recommended IND` (binary `0`/`1`) is submitted by the customer **simultaneously** with the star rating (`Rating`) at review submission time. Using `Recommended IND` as an input feature introduces severe **target leakage** and is strictly prohibited in Task B3. It is dropped prior to feature engineering and modeling.

## Citation

> nicapotato (2018). *Women's E-Commerce Clothing Reviews* [Dataset]. Kaggle. https://www.kaggle.com/datasets/nicapotato/womens-ecommerce-clothing-reviews (License: CC0-1.0).

## How to Download

1. Ensure `kaggle` is installed in the project virtual environment (`pip install kaggle`) and your Kaggle API token (`kaggle.json`) is configured at `~/.kaggle/kaggle.json` (Linux/macOS) or `%USERPROFILE%\.kaggle\kaggle.json` (Windows).
2. Run from the repository root:
   ```bash
   kaggle datasets download -d nicapotato/womens-ecommerce-clothing-reviews --unzip -p B3_Clothing_Reviews/data/
   ```
   *(If `kaggle.exe` is restricted by policy on Windows, run via Python: `.\venv\Scripts\python.exe -m kaggle datasets download -d nicapotato/womens-ecommerce-clothing-reviews --unzip -p B3_Clothing_Reviews/data/`)*

This extracts `Womens Clothing E-Commerce Reviews.csv` inside `B3_Clothing_Reviews/data/`.

> **Note:** Raw `.csv` and `.zip` dataset files are excluded via `.gitignore` and must **not** be committed to GitHub.
