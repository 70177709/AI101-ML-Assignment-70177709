"""Download script for Task B1 EMSCAD dataset via Kaggle CLI."""

from pathlib import Path
import subprocess
import sys

DATASET_SLUG = "shivamb/real-or-fake-fake-jobposting-prediction"
DATA_DIR = Path(__file__).resolve().parent
CSV_PATH = DATA_DIR / "fake_job_postings.csv"


def main() -> None:
    if CSV_PATH.exists():
        print(f"Dataset already present at {CSV_PATH}")
        return

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    cmd = [
        sys.executable,
        "-m",
        "kaggle.cli",
        "datasets",
        "download",
        "-d",
        DATASET_SLUG,
        "--unzip",
        "-p",
        str(DATA_DIR),
    ]
    print("Running:", " ".join(cmd))
    subprocess.run(cmd, check=True)
    print(f"Downloaded dataset to {CSV_PATH}")


if __name__ == "__main__":
    main()
