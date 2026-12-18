import json, re
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import build_dashboard as bd
import parse_hours as ph
import pandas as pd


def test_dashboard_builds_without_leftover_placeholders():
    html = bd.build()
    for token in ("/*DATA*/", "/*XLSX*/", "/*HRS*/"):
        assert token not in html
    assert "const D=" in html and len(html) > 100_000


def test_committed_dashboard_is_up_to_date():
    assert (ROOT / "docs/index.html").read_text() == bd.build(), "run: python src/build_dashboard.py"


def test_hours_file_matches_parser():
    v = pd.read_csv(ROOT / "data/processed/vendors.csv")
    assert json.loads((ROOT / "data/processed/vendor_hours.json").read_text()) == json.loads(json.dumps(ph.build(v)))


def test_no_phone_digits_in_page():
    html = (ROOT / "docs/index.html").read_text()
    assert not re.search(r"\+91 ?\d{5} ?\d{5}", html)
