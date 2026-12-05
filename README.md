# AI-101 Machine Learning Assignment — Training ML Models on Three Data Modalities

**Course:** Introduction to Artificial Intelligence (AI-101) — Fall 2026  
**Instructor:** Dr. Muhammad Awais, Department of Intelligent Systems, The University of Lahore  

---

## Student Information

| Field | Details |
|---|---|
| **Student Name** | Ahmad Umar Waseem (GitHub Display Name: Ahmad Mughal) |
| **Roll No** | `70177709` |
| **Section** | Section A |
| **GitHub Username** | `70177709` |
| **Email** | `70177709@student.uol.edu.pk` |
| **Primary Graded Tasks** | `A2`, `B1`, `C2` |
| **Bonus Tasks** | `A1`, `A3`, `B2`, `B3`, `C1`, `C3` |

---

## Tasks Overview & Deliverables

### Primary Graded Tasks (1 per Pool)

| Pool | Task ID | Task Title | Learning Setting | Primary Metric(s) | Folder | Notebook | Report PDF |
|---|---|---|---|---|---|---|---|
| **Pool A (Numerical)** | **A2** | Predicting Concrete Compressive Strength | Supervised Regression | RMSE, MAE, $R^2$ | [A2_Concrete_Strength](A2_Concrete_Strength/) | [A2_notebook.ipynb](A2_Concrete_Strength/A2_notebook.ipynb) | [70177709_A2_Report.pdf](A2_Concrete_Strength/report/70177709_A2_Report.pdf) |
| **Pool B (Mixed: Numerical + Text)** | **B1** | Detecting Fraudulent Job Postings | Imbalanced Binary Classification | F1 (fraud), PR-AUC | [B1_Fake_Job_Postings](B1_Fake_Job_Postings/) | [B1_notebook.ipynb](B1_Fake_Job_Postings/B1_notebook.ipynb) | [70177709_B1_Report.pdf](B1_Fake_Job_Postings/report/70177709_B1_Report.pdf) |
| **Pool C (Seq2Seq)** | **C2** | Abstractive Summarisation of BBC News Articles | Seq2Seq (Text $\rightarrow$ Text) | ROUGE-1, ROUGE-2, ROUGE-L | [C2_News_Summarisation](C2_News_Summarisation/) | [C2_notebook.ipynb](C2_News_Summarisation/C2_notebook.ipynb) | [70177709_C2_Report.pdf](C2_News_Summarisation/report/70177709_C2_Report.pdf) |

### Bonus Tasks (Remaining 6 Tasks)

| Pool | Task ID | Task Title | Learning Setting | Primary Metric(s) | Folder | Notebook | Report PDF |
|---|---|---|---|---|---|---|---|
| **Pool A (Numerical)** | **A1** | Breast Cancer Diagnosis from Cell-Nucleus Measurements | Binary Classification | Recall, F1, ROC-AUC | [A1_Breast_Cancer](A1_Breast_Cancer/) | [A1_notebook.ipynb](A1_Breast_Cancer/A1_notebook.ipynb) | [70177709_A1_Report.pdf](A1_Breast_Cancer/report/70177709_A1_Report.pdf) |
| **Pool A (Numerical)** | **A3** | Dry Bean Variety Recognition from Shape Features | 7-Class Classification | Macro-F1 | [A3_Dry_Bean](A3_Dry_Bean/) | [A3_notebook.ipynb](A3_Dry_Bean/A3_notebook.ipynb) | [70177709_A3_Report.pdf](A3_Dry_Bean/report/70177709_A3_Report.pdf) |
| **Pool B (Mixed: Numerical + Text)** | **B2** | Predicting Wine Critic Scores from Tasting Notes and Metadata | Supervised Regression | MAE, RMSE, $R^2$ | [B2_Wine_Reviews](B2_Wine_Reviews/) | [B2_notebook.ipynb](B2_Wine_Reviews/B2_notebook.ipynb) | [70177709_B2_Report.pdf](B2_Wine_Reviews/report/70177709_B2_Report.pdf) |
| **Pool B (Mixed: Numerical + Text)** | **B3** | Predicting Star Ratings of E-Commerce Clothing Reviews | 5-Class Ordinal Classification | Macro-F1 | [B3_Clothing_Reviews](B3_Clothing_Reviews/) | [B3_notebook.ipynb](B3_Clothing_Reviews/B3_notebook.ipynb) | [70177709_B3_Report.pdf](B3_Clothing_Reviews/report/70177709_B3_Report.pdf) |
| **Pool C (Seq2Seq)** | **C1** | English-to-Urdu Neural Machine Translation | Seq2Seq (Text $\rightarrow$ Text) | BLEU, chrF | [C1_English_Urdu_Translation](C1_English_Urdu_Translation/) | [C1_notebook.ipynb](C1_English_Urdu_Translation/C1_notebook.ipynb) | [70177709_C1_Report.pdf](C1_English_Urdu_Translation/report/70177709_C1_Report.pdf) |
| **Pool C (Seq2Seq)** | **C3** | Image Captioning with a CNN Encoder and an LSTM Decoder | Seq2Seq (Image $\rightarrow$ Text) | BLEU-1 to BLEU-4 | [C3_Image_Captioning](C3_Image_Captioning/) | [C3_notebook.ipynb](C3_Image_Captioning/C3_notebook.ipynb) | [70177709_C3_Report.pdf](C3_Image_Captioning/report/70177709_C3_Report.pdf) |

---

## Repository Structure

```text
AI101-ML-Assignment-70177709/
|-- README.md
|-- AI_DISCLOSURE.md
|-- requirements.txt
|-- .gitignore
|-- A1_Breast_Cancer/
|-- A2_Concrete_Strength/
|-- A3_Dry_Bean/
|-- B1_Fake_Job_Postings/
|-- B2_Wine_Reviews/
|-- B3_Clothing_Reviews/
|-- C1_English_Urdu_Translation/
|-- C2_News_Summarisation/
`-- C3_Image_Captioning/
```

Each task folder follows the standard layout:
```text
<TaskID>_<TaskName>/
|-- <TaskID>_notebook.ipynb    # Executed notebook with saved outputs
|-- data/
|   `-- README.md              # Dataset source & download instructions
|-- figures/                   # Saved EDA, training, and evaluation plots
`-- report/
    |-- 70177709_<TaskID>_Report.pdf
    `-- source/                # LaTeX / Word source files for the report
```

---

## How to Run the Notebooks

### 1. Environment Setup (Python 3.11)

Create and activate a Python 3.11 virtual environment, then install all dependencies:

```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux / macOS:
# source venv/bin/activate

pip install --upgrade pip
pip install -r requirements.txt
```

### 2. Dataset Download

Raw datasets and large model checkpoints (`> 50 MB`) are excluded via `.gitignore`. Follow the instructions inside each task's `data/README.md` to download the corresponding dataset:
- **Pool A (`A1`, `A2`, `A3`)**: Fetched programmatically via `ucimlrepo` / `scikit-learn`.
- **Pool B (`B1`, `B2`, `B3`) & `C3`**: Downloaded from Kaggle using the Kaggle CLI (`kaggle datasets download ...`) into `<TaskFolder>/data/`.
- **Pool C (`C1`, `C2`)**: Loaded via Hugging Face `datasets` (`load_dataset(...)`).

### 3. Executing the Notebooks

Launch Jupyter Notebook or JupyterLab from the repository root:

```bash
jupyter notebook
```

Open any `<TaskID>_notebook.ipynb` and run all cells from top to bottom (**Kernel → Restart & Run All**). For Pool C deep-learning tasks (`C1`, `C2`, `C3`), a GPU runtime (e.g., Google Colab T4 GPU or Kaggle GPU) is recommended.

---

## Academic Integrity & AI Disclosure

See [AI_DISCLOSURE.md](AI_DISCLOSURE.md) for the mandatory AI use disclosure statement covering all nine tasks.
