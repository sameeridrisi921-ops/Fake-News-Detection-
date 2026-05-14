import pandas as pd
from pathlib import Path

def build_combined(out_path="data/article_dataset.csv"):
    """Build one combined dataset from multiple CSVs in data/raw.

If you place multiple real-world datasets in:
    TruthLens/data/raw/*.csv
This script tries to detect columns and builds:
    data/article_dataset.csv

Supported column names (case-insensitive):
- label / class / target
- text / content / article / statement
- title (optional; can be merged with content)
"""

    raw = Path("data/raw")
    raw.mkdir(parents=True, exist_ok=True)
    rows = []

    for csv in raw.glob("*.csv"):
        try:
            df = pd.read_csv(csv)
        except Exception:
            continue

        cols = {c.lower(): c for c in df.columns}
        label_col = cols.get("label") or cols.get("class") or cols.get("target")
        text_col  = cols.get("text") or cols.get("content") or cols.get("article") or cols.get("statement")

        if text_col is None:
            title_col = cols.get("title")
            body_col  = cols.get("text") or cols.get("content")
            if title_col and body_col:
                df["__text__"] = df[title_col].astype(str) + ". " + df[body_col].astype(str)
                text_col = "__text__"

        if label_col is None or text_col is None:
            continue

        for _, r in df[[text_col, label_col]].dropna().iterrows():
            text = str(r[text_col]).strip()
            lab  = str(r[label_col]).strip().lower()

            if lab in ["1","true","real","genuine","legit"]:
                lab = "real"
            elif lab in ["0","false","fake","misleading","hoax"]:
                lab = "fake"
            else:
                continue

            if len(text) < 20:
                continue
            rows.append({"text": text, "label": lab})

    out = pd.DataFrame(rows)
    out.to_csv(out_path, index=False)
    print("Saved", out_path, "rows=", len(out))

if __name__ == "__main__":
    build_combined()
