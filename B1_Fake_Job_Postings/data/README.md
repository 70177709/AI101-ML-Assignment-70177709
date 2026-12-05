# Dataset: Real or Fake Job Posting Prediction (EMSCAD) — Task B1

- **Source:** Kaggle (`shivamb/real-or-fake-fake-jobposting-prediction`)
- **URL:** https://www.kaggle.com/datasets/shivamb/real-or-fake-fake-jobposting-prediction
- **Shape:** 17,880 postings × 17 inputs; 866 fraudulent (~4.8%)

## How to Download

1. Ensure your Kaggle API token (`kaggle.json`) is configured (`~/.kaggle/kaggle.json` or `%USERPROFILE%\.kaggle\kaggle.json`).
2. Run from inside `B1_Fake_Job_Postings/`:
```bash
kaggle datasets download -d shivamb/real-or-fake-fake-jobposting-prediction --unzip -p data/
```
This places `fake_job_postings.csv` inside `B1_Fake_Job_Postings/data/`.

> **Note:** Do not commit `.csv` or `.zip` dataset files to GitHub.
