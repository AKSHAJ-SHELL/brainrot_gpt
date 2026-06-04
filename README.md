# brainrot_gpt

A character-level GPT trained on synthetic group-chat "brainrot" dialogue. Built from [Andrej Karpathy's nanoGPT / char-RNN tutorial](https://github.com/karpathy/char-rnn) style code: PyTorch transformer, next-character prediction, sampling-based generation.

## Project layout

| File | Purpose |
|------|---------|
| `gen.py` | Generates `input.txt` (~1.2 MB of structured chat lines) |
| `input.txt` | Training corpus (usernames, phrases, conjunctions) |
| `gpt.py` | Model, data pipeline, training loop, and CLI training |
| `note.ipynb` | Interactive training and generation (recommended) |

## Requirements

- Python 3.10+
- [PyTorch](https://pytorch.org/)

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install torch
```

For the notebook: `pip install ipykernel` (or use your existing Jupyter setup).

## Quick start

### 1. Create or refresh the dataset

```bash
python gen.py
```

Writes `input.txt` by default (~1.2 MB). Override size or path in `gen.py` (`generate_brainrot_file(filename=..., target_size_mb=...)`).

Example line format:

```text
[sigma_grind]: bro is locking in. double down on the grindset. anyway chat is this real?
```

### 2. Train

**Notebook (recommended):** open `note.ipynb`, restart the kernel, then run cells in order:

1. Setup — import `gpt`, set device, print dataset stats  
2. Train — loop on train split, log train/val loss, save `checkpoint.pt`  
3. Generate — sample text from the trained `model`  
4. (Optional) Load `checkpoint.pt` after a kernel restart  

**Script:**

```bash
cd /path/to/brainrot_gpt
python gpt.py
```

Runs training and prints a 500-character sample at the end. Hyperparameters live at the top of `gpt.py`.

> **Note:** `import gpt` currently runs the full training block in `gpt.py` (lines 198–224). Prefer the notebook for controlled runs, or wrap that block in `if __name__ == "__main__":` before relying on imports.

## Data split (90% train / 10% val)

The encoded corpus is split **in file order** (not shuffled):

- **Train:** first 90% of characters → used for `loss.backward()`  
- **Val:** last 10% → used only in `estimate_loss()` for monitoring  

Training batches always come from `get_batch('train')`. Validation never updates weights.

## Hyperparameters (default in `gpt.py`)

| Parameter | Default | Meaning |
|-----------|---------|---------|
| `batch_size` | 32 | Parallel sequences per step |
| `block_size` | 128 | Context window (characters) |
| `max_iters` | 500 | Optimization steps |
| `eval_interval` | 100 | Steps between train/val loss prints |
| `eval_iters` | 20 | Batches averaged per loss estimate |
| `learning_rate` | 3e-4 | AdamW learning rate |
| `n_embd` | 384 | Embedding size |
| `n_head` | 6 | Attention heads |
| `n_layer` | 4 | Transformer blocks |
| `dropout` | 0.2 | Dropout rate |

Rough model size: ~7M parameters (depends on `vocab_size`, usually ~47 unique characters).

## Generation tips

Unconditional generation starts from a single token and drifts easily. For outputs that match your data format, **condition on a prompt**:

```python
model.eval()
start = "[user_1]: chat is this real?"
context = torch.tensor([gpt.encode(start)], dtype=torch.long, device=device)

with torch.no_grad():
    out = model.generate(context, max_new_tokens=400)[0].tolist()

print(gpt.decode(out))
```

Use `model.eval()` and `torch.no_grad()` so dropout does not randomize inference.

## Device

- `gpt.py`: CUDA if available, else CPU  
- `note.ipynb`: CUDA → MPS (Apple Silicon) → CPU, and sets `gpt.device` after import  

## Outputs

- `checkpoint.pt` — model weights saved by the notebook train cell  
- Training logs — `step N: train loss ..., val loss ...`  

Lower loss means better next-character fit on the corpus; it does not guarantee perfect spelling or semantics.

## License

Educational / personal project. Karpathy's original char-level GPT code is widely used for learning; adapt and share as you prefer.
