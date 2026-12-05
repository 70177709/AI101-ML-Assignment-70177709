# Dataset: Women's E-Commerce Clothing Reviews — Task B3

- **Source:** Kaggle (`nicapotato/womens-ecommerce-clothing-reviews`)
- **URL:** https://www.kaggle.com/datasets/nicapotato/womens-ecommerce-clothing-reviews
- **Shape:** 23,486 reviews × 10 columns; target: `Rating` (1–5)

## How to Download

1. Ensure your Kaggle API token (`kaggle.json`) is configured (`~/.kaggle/kaggle.json` or `%USERPROFILE%\.kaggle\kaggle.json`).
2. Run from inside `B3_Clothing_Reviews/`:
```bash
kaggle datasets download -d nicapotato/womens-ecommerce-clothing-reviews --unzip -p data/
```
This places `Womens Clothing E-Commerce Reviews.csv` inside `B3_Clothing_Reviews/data/`.

> **Note:** Do not commit `.csv` or `.zip` dataset files to GitHub.
