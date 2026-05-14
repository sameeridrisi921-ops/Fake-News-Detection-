"""LIAR-style dataset builder (claims dataset)

This script is provided for REAL-WORLD training.
Because Kaggle requires API tokens and login, we keep this builder lightweight.

Options:
1) Put LIAR .tsv files in: data/raw/liar/
   (train.tsv, valid.tsv, test.tsv)
2) Then run:
   python -m TruthLens.ml.build_liar

Output:
   data/claim_dataset.csv

CSV format:
   text,label
Where label is 'real' or 'fake'.

NOTE:
- LIAR has multiple labels (pants-fire, false, barely-true, half-true, mostly-true, true).
- We map: true/mostly-true -> real, false/pants-fire -> fake, others ignored.
"""

import pandas as pd
from pathlib import Path

MAP = {
    "true": "real",
    "mostly-true": "real",
    "false": "fake",
    "pants-fire": "fake",
}

def build(out_path="data/claim_dataset.csv"):
    base = Path("data/raw/liar")
    files = [base/"train.tsv", base/"valid.tsv", base/"test.tsv"]
    rows = []

    for f in files:
        if not f.exists():
            continue
        df = pd.read_csv(f, sep="\t", header=None)
        # LIAR format: label is col 1, statement is col 2 (common format)
        lab = df[1].astype(str).str.lower()
        txt = df[2].astype(str)
        for t, l in zip(txt, lab):
            l2 = MAP.get(l)
            if not l2:
                continue
            t = str(t).strip()
            if len(t) < 10:
                continue
            rows.append({"text": t, "label": l2})

    out = pd.DataFrame(rows)
    out.to_csv(out_path, index=False)
    print("Saved", out_path, "rows=", len(out))

if __name__ == "__main__":
    build()
