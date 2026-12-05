# Dataset: Multi30k (English–German) — Task C1

- **Dataset Name:** Multi30k (WMT 2016 Multimodal Machine Translation Task 1: English $\rightarrow$ German)
- **Hugging Face Link:** https://huggingface.co/datasets/bentrevett/multi30k (`bentrevett/multi30k`)
- **Original Task Page:** https://www.statmt.org/wmt16/multimodal-task.html
- **License:** Research / Non-Commercial Educational Use (derived from Flickr30k image captions and WMT16 Multi30k shared task; see original dataset terms & Elliott et al., 2016)
- **Splits & Shape:**
  - `train`: **29,000** parallel English–German sentence pairs
  - `validation`: **1,014** parallel English–German sentence pairs
  - `test`: **1,000** parallel English–German sentence pairs
- **Columns:** `en` (English source sentence), `de` (German target translation)

---

## How to Load / Download

Load directly in Python via the Hugging Face `datasets` library (no manual download required):

```python
from datasets import load_dataset

dataset = load_dataset("bentrevett/multi30k")
train_ds = dataset["train"]       # 29,000 pairs
val_ds   = dataset["validation"]  #  1,014 pairs
test_ds  = dataset["test"]        #  1,000 pairs
```

> **Reproducibility & Leakage-Free Protocol:**  
> - Fix `RANDOM_SEED = 42` across Python `random`, `numpy`, and `torch`.  
> - Fit all tokenizers / vocabularies (`<pad>`, `<sos>`, `<eos>`, `<unk>`) **strictly on `train_ds`**; never inspect or fit on `validation` or `test` splits during vocabulary construction.  
> - Do **not** commit raw cached datasets or model checkpoints (`*.pt`, `*.pth`, `*.safetensors`, files `> 50 MB`) to GitHub (excluded via `.gitignore`).

---

## Citation

> Elliott, D., Frank, S., Sima'an, K., & Specia, L. (2016). Multi30K: Multilingual English-German Image Descriptions. In *Proceedings of the 5th Workshop on Vision and Language (VL'16)*, pages 70–74, Berlin, Germany. Association for Computational Linguistics. https://aclanthology.org/W16-3210/

```bibtex
@inproceedings{elliott-etal-2016-multi30k,
    title = "{M}ulti30{K}: Multilingual {E}nglish-{G}erman Image Descriptions",
    author = "Elliott, Desmond  and
      Frank, Stella  and
      Sima'an, Khalil  and
      Specia, Lucia",
    booktitle = "Proceedings of the 5th Workshop on Vision and Language",
    year = "2016",
    pages = "70--74",
    url = "https://aclanthology.org/W16-3210"
}
```
