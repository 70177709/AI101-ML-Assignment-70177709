# Dataset: Flickr8k — Task C3

- **Source:** Kaggle (`adityajn105/flickr8k`)
- **URL:** https://www.kaggle.com/datasets/adityajn105/flickr8k
- **Shape:** 8,091 images × 5 captions each (40,455 captions). Split by image into 6,000 train / 1,000 validation / 1,091 test.

## How to Download

1. Ensure your Kaggle API token (`kaggle.json`) is configured (`~/.kaggle/kaggle.json` or `%USERPROFILE%\.kaggle\kaggle.json`).
2. Run from inside `C3_Image_Captioning/`:
```bash
kaggle datasets download -d adityajn105/flickr8k --unzip -p data/
```
This places `Images/` and `captions.txt` inside `C3_Image_Captioning/data/`.

> **Note:** Do not commit `.jpg`, `.png`, `.txt`, or `.zip` dataset files to GitHub.
