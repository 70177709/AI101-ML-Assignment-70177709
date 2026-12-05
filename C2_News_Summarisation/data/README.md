# Dataset: XSum (Extreme Summarisation) — Task C2

- **Source:** Hugging Face Datasets (`EdinburghNLP/xsum`)
- **URL:** https://huggingface.co/datasets/EdinburghNLP/xsum
- **Shape:** 226,711 BBC articles with one-sentence summaries (204k / 11k / 11k); use 20,000 train, 1,000 validation, and 1,000 test articles

## How to Load / Download

Load directly in Python via Hugging Face `datasets`:
```python
from datasets import load_dataset

xsum = load_dataset("EdinburghNLP/xsum")
train_ds = xsum["train"].shuffle(seed=42).select(range(20000))
val_ds = xsum["validation"].shuffle(seed=42).select(range(1000))
test_ds = xsum["test"].shuffle(seed=42).select(range(1000))
```

> **Note:** Do not commit downloaded dataset caches or model checkpoints (`> 50 MB`, `*.pt`, `*.h5`) to GitHub.
