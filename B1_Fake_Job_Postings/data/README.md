# Dataset: Real or Fake Job Posting Prediction (EMSCAD) — Task B1

- **Dataset Name:** Employment Scam Aegean Dataset (EMSCAD) / Real or Fake Job Posting Prediction
- **Source:** Kaggle (`shivamb/real-or-fake-fake-jobposting-prediction`)
- **URL:** https://www.kaggle.com/datasets/shivamb/real-or-fake-fake-jobposting-prediction
- **Original Creators:** Spyridon Vidros, Constantinos Kolias, Georgios Kambourakis, and Leman Akoglu (2017)
- **License:** CC0: Public Domain (`CC0-1.0`)
- **Shape:** 17,880 job postings × 18 columns (`job_id` + 16 input features + `fraudulent` binary target)
- **Class Distribution:** Real (`0`) = 17,014 (95.16%), Fraudulent (`1`) = 866 (4.84%)

## How to Download

1. Install the Kaggle API package in the project virtual environment:
   ```bash
   pip install kaggle
   ```
2. Ensure your Kaggle API credentials (`kaggle.json`) are placed at `~/.kaggle/kaggle.json` (Linux/macOS) or `%USERPROFILE%\.kaggle\kaggle.json` (Windows).
3. Run the Kaggle CLI from the repository root:
   ```bash
   kaggle datasets download -d shivamb/real-or-fake-fake-jobposting-prediction --unzip -p B1_Fake_Job_Postings/data/
   ```
   Or run the provided download helper script:
   ```bash
   python B1_Fake_Job_Postings/data/download_data.py
   ```
   This downloads and extracts `fake_job_postings.csv` (~50.1 MB) into `B1_Fake_Job_Postings/data/`.

## Feature Overview

- **Identifier:** `job_id` (unique integer ID; excluded from model training)
- **Free-Text Fields:** `title`, `company_profile`, `description`, `requirements`, `benefits`
- **Structured Categorical Fields:** `location`, `department`, `salary_range`, `employment_type`, `required_experience`, `required_education`, `industry`, `function`
- **Binary Indicator Flags:** `telecommuting`, `has_company_logo`, `has_questions`
- **Target:** `fraudulent` (`1` = fraudulent posting, `0` = real posting)

## Citation

> Vidros, S., Kolias, C., Kambourakis, G., & Akoglu, L. (2017). Automatic detection of online recruitment frauds: Characteristics, methods, and a public dataset. *Future Internet*, 9(1), 6. https://doi.org/10.3390/fi9010006
>
> Bansal, S. (2020). *Real or Fake Job Posting Prediction* [Dataset]. Kaggle. https://www.kaggle.com/datasets/shivamb/real-or-fake-fake-jobposting-prediction

> **Note:** Raw `.csv` and `.zip` dataset files are excluded via `.gitignore` and must NOT be committed to GitHub.
