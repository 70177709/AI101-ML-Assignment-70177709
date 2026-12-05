# Dataset: OPUS-100 (English–Urdu) — Task C1

- **Source:** Hugging Face Datasets (`Helsinki-NLP/opus-100`, config `en-ur`)
- **Dataset URL:** https://huggingface.co/datasets/Helsinki-NLP/opus-100
- **Pretrained Model URL:** https://huggingface.co/Helsinki-NLP/opus-mt-en-ur
- **Shape:** ~750k training pairs, 2,000 validation pairs, 2,000 test pairs (use a cleaned 50k–100k training subset)

## How to Load / Download

Load directly in Python via Hugging Face `datasets`:
```python
from datasets import load_dataset

en_ur = load_dataset("Helsinki-NLP/opus-100", "en-ur")
train_ds = en_ur["train"]
val_ds = en_ur["validation"]
test_ds = en_ur["test"]
```

> **Note:** Do not commit downloaded dataset caches or model checkpoints (`> 50 MB`, `*.pt`, `*.h5`) to GitHub.
