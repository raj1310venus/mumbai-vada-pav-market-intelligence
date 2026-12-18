"""Build docs/index.html (the GitHub Pages dashboard) from the processed CSVs.
Run:  python src/build_dashboard.py
"""
import base64, json
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "data/processed"


def records(df: pd.DataFrame):
    df = df.astype(object).where(df.notna(), None)
    out = []
    for rec in df.to_dict("records"):
        out.append({k: (int(v) if isinstance(v, (np.integer,)) else float(v) if isinstance(v, np.floating) else v) for k, v in rec.items()})
    return out


def load_data() -> dict:
    v = pd.read_csv(P / "vendors.csv")
    # the page only needs to know a phone number exists, never the number itself
    v["Phone"] = np.where(v["Phone_Listed"] == 1, "Listed", None)
    v = v.drop(columns=["Phone_Listed"])
    return {
        "v": records(v),
        "r": records(pd.read_csv(P / "ratings.csv")),
        "p": records(pd.read_csv(P / "price_observations.csv")),
        "c": records(pd.read_csv(P / "coordinates.csv")),
        "ch": records(pd.read_csv(P / "change_log.csv")),
        "base": json.loads((P / "baseline_counts.json").read_text()),
    }


def js(obj) -> str:
    return json.dumps(obj, separators=(",", ":"), ensure_ascii=True, default=str).replace("</", "<\\/")


def build() -> str:
    t = (ROOT / "dashboard/template.html").read_text()
    xlsx = base64.b64encode((ROOT / "data/Mumbai_Vada_Pav_Dashboard.xlsx").read_bytes()).decode()
    hours = json.loads((P / "vendor_hours.json").read_text())
    return t.replace("/*DATA*/null", js(load_data())).replace("/*XLSX*/", xlsx).replace("/*HRS*/null", js(hours))


if __name__ == "__main__":
    out = ROOT / "docs/index.html"
    out.write_text(build())
    print(f"wrote {out} ({out.stat().st_size/1024:.0f} KB)")
