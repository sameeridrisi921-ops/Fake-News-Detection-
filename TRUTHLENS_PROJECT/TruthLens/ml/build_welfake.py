"""WELFake-style dataset builder (articles dataset)

Expected:
- Place WELFake CSV in: data/raw/welfake/
  Example columns:
    text, label
  where label is 0/1 or fake/real

Then run:
  python -m TruthLens.ml.build_welfake

Output:
  data/article_dataset.csv
"""

import pandas as pd
from pathlib import Path

def build(out_path="data/article_dataset.csv"):
    base = Path("data/raw/welfake")
    rows = []
    for f in base.glob("*.csv"):
        df = pd.read_csv(f)
        cols = {c.lower(): c for c in df.columns}
        text_col = cols.get("text") or cols.get("content") or cols.get("article")
        lab_col  = cols.get("label") or cols.get("class") or cols.get("target")
        if not text_col or not lab_col:
            continue
        for t, l in zip(df[text_col].astype(str), df[lab_col].astype(str)):
            lab = str(l).strip().lower()
            if lab in ["1","real","true"]:
                lab = "real"
            elif lab in ["0","fake","false"]:
                lab = "fake"
            else:
                continue
            t = str(t).strip()
            if len(t) < 30:
                continue
            rows.append({"text": t, "label": lab})

    out = pd.DataFrame(rows)
    out.to_csv(out_path, index=False)
    print("Saved", out_path, "rows=", len(out))

if __name__ == "__main__":
    build()
