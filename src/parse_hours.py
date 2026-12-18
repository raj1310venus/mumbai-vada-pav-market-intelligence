"""Turn the free-text `Hours` column into opening/closing minutes since midnight.

Rules: first stated opening time is used; the last stated closing time is used;
times past midnight are stored as 1440+ minutes. Where listing text is ambiguous
a manual override (with the reason) is applied and logged below.
Run:  python src/parse_hours.py
"""
import json, re
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
tm = lambda h, m: int(h) * 60 + int(m)

# vendor_id -> segments [[open, close], ...]; reason in comment
OVERRIDES = {
    "MVP-0014": [[570, 1170]],   # two listings disagree; first one (09:30-19:30) used
    "MVP-0029": [[360, 1320]],   # 06:00-21:30/22:00 -> later close used
    "MVP-0041": [[900, 1320]],   # 15:00/17:00 -> earliest open used
    "MVP-0020": [[540, 870]],    # listing shows only a 09:00-14:30 window; may be incomplete
    "MVP-0047": [[600, 1440]],   # closes at midnight
    "MVP-0021": [[450, 1305]],   # 07:30/08:30 -> earliest open used
    "MVP-0031": [[540, 1245]],   # 20:45/21:00 -> first close used
    "MVP-0051": [[420, 1290]],
    "MVP-0043": [], "MVP-0046": [],   # open time only, no close time stated
}
RANGE = re.compile(r"(\d{1,2}):(\d{2})(?:/\d{1,2}:\d{2})?\s*[–-]\s*(\d{1,2}):(\d{2})")


def parse(text: str):
    clean = re.sub(r"\(.*?\)", "", text)
    segs = []
    for a, b, c, d in RANGE.findall(clean):
        s, e = tm(a, b), tm(c, d)
        segs.append([s, e + (1440 if e <= s else 0)])
    first = segs[0][0] if segs else None
    if first is None:
        m = re.search(r"around (\d{1,2}):(\d{2})", text) or re.search(r"(\d{1,2}):(\d{2})", text)
        first = tm(*m.groups()) if m else None
    split = len(segs) > 1 and " and " in clean
    differ = bool(re.search(r"another|differ|varies|depending|may be incomplete|recheck", text))
    return segs, first, split, differ


def build(vendors: pd.DataFrame) -> dict:
    out = {}
    for _, r in vendors[vendors["Hours"].notna()].iterrows():
        segs, first, split, differ = parse(r.Hours)
        if r.Vendor_ID in OVERRIDES:
            segs = OVERRIDES[r.Vendor_ID]
            first = segs[0][0] if segs else first
        last = segs[-1][1] if segs else None
        out[r.Vendor_ID] = {"o": first, "c": last, "s": segs, "sp": split, "d": differ}
    return out


if __name__ == "__main__":
    v = pd.read_csv(ROOT / "data/processed/vendors.csv")
    hours = build(v)
    (ROOT / "data/processed/vendor_hours.json").write_text(json.dumps(hours, separators=(",", ":")))
    rows = [{"Vendor_ID": k, "Open_Min": h["o"], "Close_Min": h["c"], "Split": h["sp"], "Listings_Differ": h["d"]} for k, h in hours.items()]
    pd.DataFrame(rows).to_csv(ROOT / "data/processed/vendor_hours.csv", index=False)
    opens = [h["o"] for h in hours.values() if h["o"] is not None]
    print(f"{len(opens)} vendors with an opening time; mean {sum(opens)/len(opens)/60:.2f} h")
