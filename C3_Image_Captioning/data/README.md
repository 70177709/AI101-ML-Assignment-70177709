# Dataset: Flickr8k — Task C3

- **Source:** Kaggle (`adityajn105/flickr8k`)
- **URL:** https://www.kaggle.com/datasets/adityajn105/flickr8k
- **License:** CC0 1.0 Universal (`CC0-1.0`, Public Domain Dedication) / Flickr8k Research License (see Hodosh et al., 2013)
- **Shape:** 8,091 unique JPEG images × 5 human-written reference captions each = 40,455 image-caption pairs.
- **Files:**
  - `Images/` — 8,091 `.jpg` images (`<image_id>.jpg`)
  - `captions.txt` — CSV with columns `image,caption` (40,455 rows)

## Strict Image-Level Split Policy (Zero Data Leakage)

Flickr8k pairs **5 captions per image**. Splitting rows randomly puts ~4 captions of the same image in the training set and 1 in the test set, causing **severe image-level data leakage** because the CNN/LSTM memorizes exact training images and inflates test BLEU/METEOR scores artificially.

In Task C3, we **group and split strictly by unique `image` ID** (`random_state=42`):
- **Train:** 6,000 unique images (30,000 captions)
- **Validation:** 1,000 unique images (5,000 captions)
- **Test:** 1,091 unique images (5,455 captions; ~6k/1k/1k split covering all 8,091 images)

Vocabulary (`min_freq=5`) is built **exclusively from the 6,000 training images' captions**.

## Citation

> Hodosh, M., Young, P., & Hockenmaier, J. (2013). Framing Image Description as a Ranking Task: Data, Models and Evaluation Metrics. *Journal of Artificial Intelligence Research (JAIR)*, 47, 853–899.  
> Kaggle Mirror: Aditya Jain (`adityajn105`). *Flickr 8k Dataset* [Dataset]. Kaggle. https://www.kaggle.com/datasets/adityajn105/flickr8k

## How to Download

1. Ensure `kaggle` is installed (`pip install kaggle`) and your Kaggle API token (`kaggle.json`) is configured at `~/.kaggle/kaggle.json` (Linux/macOS/Colab) or `%USERPROFILE%\.kaggle\kaggle.json` (Windows).
2. Run from the repository root:
   ```bash
   kaggle datasets download -d adityajn105/flickr8k --unzip -p C3_Image_Captioning/data/
   ```
   *(If `kaggle.exe` is restricted on Windows, run via Python: `.\venv\Scripts\python.exe -m kaggle.cli datasets download -d adityajn105/flickr8k --unzip -p C3_Image_Captioning/data/`)*

This extracts `Images/` and `captions.txt` inside `C3_Image_Captioning/data/`.

> **Note:** Raw `.jpg`, `.png`, `.txt`, `.zip`, and cached feature files (`.npy`, `.pt`, `.pth`, `.memmap`) are excluded via `.gitignore` and must **not** be committed to GitHub.
