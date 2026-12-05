# Dataset: CNN / DailyMail (`3.0.0`) — Task C2

- **Source:** Hugging Face Datasets (`abisee/cnn_dailymail`, configuration `3.0.0`)
- **Hugging Face URL:** https://huggingface.co/datasets/abisee/cnn_dailymail
- **License:** Apache-2.0 (dataset builder and processed distribution; original news text remains subject to CNN and DailyMail copyright for non-commercial academic research)
- **Official Split Sizes (`311,971` total articles):**
  - `train`: `287,113` articles
  - `validation`: `13,368` articles
  - `test`: `11,490` articles
- **Columns:** `article` (full news story text), `highlights` (multi-sentence human-written reference summary), `id` (unique hex hash identifier)
- **Reproducible Experiment Subset (`seed = 42`):**
  - `train`: `20,000` articles sampled via `ds["train"].shuffle(seed=42).select(range(20000))`
  - `validation`: `2,000` articles sampled via `ds["validation"].shuffle(seed=42).select(range(2000))`
  - `test`: `2,500` articles sampled via `ds["test"].shuffle(seed=42).select(range(2500))`

## Citations

> Hermann, K. M., Kocisky, T., Grefenstette, E., Espeholt, L., Kay, W., Suleyman, M., & Blunsom, P. (2015). *Teaching Machines to Read and Comprehend*. Advances in Neural Information Processing Systems (NeurIPS), 28.
>
> Nallapati, R., Zhou, B., dos Santos, C., Gulcehre, C., & Xiang, B. (2016). *Abstractive Text Summarization using Sequence-to-sequence RNNs and Beyond*. CoNLL 2016.
>
> See, A., Liu, P. J., & Manning, C. D. (2017). *Get To The Point: Summarization with Pointer-Generator Networks*. ACL 2017.

## How to Load / Download

Load directly in Python using Hugging Face `datasets`:

```python
from datasets import load_dataset

RANDOM_SEED = 42
dataset = load_dataset("abisee/cnn_dailymail", "3.0.0")

train_ds = dataset["train"].shuffle(seed=RANDOM_SEED).select(range(20000))
val_ds = dataset["validation"].shuffle(seed=RANDOM_SEED).select(range(2000))
test_ds = dataset["test"].shuffle(seed=RANDOM_SEED).select(range(2500))
```

> **Note:** Do not commit downloaded Hugging Face cache files or model checkpoints (`> 50 MB`, `*.pt`, `*.safetensors`, `*.bin`) to GitHub.
