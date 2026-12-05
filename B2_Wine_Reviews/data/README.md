# Dataset: Wine Reviews (Wine Enthusiast) — Task B2

- **Source:** Kaggle (`zynicide/wine-reviews`, file `winemag-data-130k-v2.csv`)
- **URL:** https://www.kaggle.com/datasets/zynicide/wine-reviews
- **License:** Creative Commons Attribution-NonCommercial-ShareAlike 4.0 (`CC-BY-NC-SA-4.0`)
- **Raw Shape:** `129,971` reviews × `13` columns (plus CSV index column `Unnamed: 0`, loaded via `index_col=0`)
- **Deduplicated Shape (before splitting):** `119,955` unique reviews (`9,983` exact full-row duplicates removed, followed by `33` additional duplicate `description` rows; `10,016` duplicate rows removed in total)
- **Target Variable:** `points` (integer critic score on a `80`–`100` scale; raw mean `88.45`, std `3.04`)

## Citation

> Zack Thoutt (`zynicide`) (2017). *Wine Reviews — 130k wine reviews with variety, location, winery, price, and description* [Dataset]. Scraped from Wine Enthusiast. Kaggle. https://www.kaggle.com/datasets/zynicide/wine-reviews (License: CC-BY-NC-SA-4.0).

## How to Download

1. Ensure `kaggle` is installed in the project virtual environment (`pip install kaggle`) and your Kaggle API token (`kaggle.json`) is configured at `~/.kaggle/kaggle.json` (Linux/macOS) or `%USERPROFILE%\.kaggle\kaggle.json` (Windows).
2. Run from the repository root:
   ```bash
   kaggle datasets download -d zynicide/wine-reviews --unzip -p B2_Wine_Reviews/data/
   ```
   *(If `kaggle.exe` is restricted on Windows, run via Python: `.\venv\Scripts\python.exe -m kaggle.cli datasets download -d zynicide/wine-reviews --unzip -p B2_Wine_Reviews/data/`)*

This extracts `winemag-data-130k-v2.csv` inside `B2_Wine_Reviews/data/`.

> **Note:** Raw `.csv`, `.json`, and `.zip` dataset files are excluded via `.gitignore` (and large unused extracts should not be committed) so datasets are **never** pushed to GitHub.
