"""Fine-tune a multilingual transformer for intent classification (optional deep-learning layer, runs on YOUR computer).

    pip install torch transformers            (sentencepiece too for xlm-roberta:  pip install sentencepiece)
    python train_transformer.py               # DistilBERT-multilingual, 4 epochs  (~10-30 min on a laptop CPU, much faster with a GPU)
    python train_transformer.py --model xlm-roberta-base --epochs 4 --lr 3e-5      # bigger and usually a little better, 2-3x slower
    python train_transformer.py --model sentence-transformers/LaBSE                 # LaBSE encoder fine-tuned end to end

Output: transformer_model/  (model + tokenizer + labels.json, a few hundred MB - keep it out of e-mails/zips).
bot.py loads it automatically and blends its probabilities with the MLP / word2vec / LaBSE ones
(weight ULK_XLMR_WEIGHT, default 0.5; switch off with ULK_NO_TRANSFORMER=1).
Measure the gain honestly with:  python report_metrics.py --compare     (uses the unseen test sets, not the training data).
Training data = the same ~10 000 distinct sentences (5 languages) the other models use (train.build_dataset()).
"""
import argparse
import json
import math
import os
import random
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="distilbert-base-multilingual-cased")
    ap.add_argument("--epochs", type=int, default=4)
    ap.add_argument("--batch", type=int, default=32)
    ap.add_argument("--lr", type=float, default=5e-5)
    ap.add_argument("--max-len", type=int, default=40)
    ap.add_argument("--out", default=os.path.join(HERE, "transformer_model"))
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    try:
        import numpy as np
        import torch
        from transformers import AutoModelForSequenceClassification, AutoTokenizer, get_linear_schedule_with_warmup
    except ImportError as e:
        raise SystemExit(f"Missing package ({e}). Install with:  pip install torch transformers sentencepiece")
    from train import build_dataset

    random.seed(a.seed)
    torch.manual_seed(a.seed)
    seen, data = set(), []
    for text, tag, lang in build_dataset():
        k = (" ".join(text.lower().split()), tag)
        if k not in seen:
            seen.add(k)
            data.append((text, tag))
    labels = sorted({t for _, t in data})
    l2i = {l: i for i, l in enumerate(labels)}
    print(f"{len(data)} training sentences, {len(labels)} intents, model {a.model}")

    tok = AutoTokenizer.from_pretrained(a.model)
    model = AutoModelForSequenceClassification.from_pretrained(a.model, num_labels=len(labels), id2label=dict(enumerate(labels)), label2id=l2i)
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    model.to(dev)
    print("device:", dev)

    counts = np.bincount([l2i[t] for _, t in data], minlength=len(labels)).astype("float32")
    w = torch.tensor((counts.mean() / counts) ** 0.5, dtype=torch.float32).to(dev)           # soften class imbalance
    loss_fn = torch.nn.CrossEntropyLoss(weight=w, label_smoothing=0.05)
    opt = torch.optim.AdamW(model.parameters(), lr=a.lr, weight_decay=0.01)
    steps = a.epochs * math.ceil(len(data) / a.batch)
    sch = get_linear_schedule_with_warmup(opt, int(0.06 * steps), steps)

    t0 = time.time()
    for ep in range(1, a.epochs + 1):
        random.shuffle(data)
        model.train()
        tot, hit, n = 0.0, 0, 0
        for i in range(0, len(data), a.batch):
            b = data[i:i + a.batch]
            enc = tok([x for x, _ in b], padding=True, truncation=True, max_length=a.max_len, return_tensors="pt").to(dev)
            y = torch.tensor([l2i[t] for _, t in b]).to(dev)
            out = model(**enc)
            loss = loss_fn(out.logits, y)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step()
            sch.step()
            opt.zero_grad()
            tot += float(loss) * len(b)
            hit += int((out.logits.argmax(-1) == y).sum())
            n += len(b)
        print(f"epoch {ep}/{a.epochs}  loss {tot / n:.4f}  train acc {hit / n:.4f}  ({time.time() - t0:.0f}s)")
    os.makedirs(a.out, exist_ok=True)
    model.save_pretrained(a.out)
    tok.save_pretrained(a.out)
    json.dump({"labels": labels, "base_model": a.model, "max_len": a.max_len}, open(os.path.join(a.out, "labels.json"), "w"), indent=1)
    print("saved to", a.out, "- now run:  python report_metrics.py --compare")


if __name__ == "__main__":
    main()
