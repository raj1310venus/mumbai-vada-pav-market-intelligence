"""Data-quality checks. These encode the rules the dashboard relies on."""
import json
from pathlib import Path
import pandas as pd
import pytest

P = Path(__file__).resolve().parents[1] / "data/processed"
V = pd.read_csv(P / "vendors.csv")
R = pd.read_csv(P / "ratings.csv")
PR = pd.read_csv(P / "price_observations.csv")
C = pd.read_csv(P / "coordinates.csv")
FLAGS = ["F_Address", "F_Rating_Count", "F_Named_Rating", "F_Price_Recent", "F_Price_Current", "F_Coords", "F_Multi_Source"]


def test_vendor_ids_unique_and_formatted():
    assert V["Vendor_ID"].is_unique
    assert V["Vendor_ID"].str.fullmatch(r"MVP-\d{4}").all()


def test_children_reference_known_vendors():
    for name, df in [("ratings", R), ("prices", PR), ("coordinates", C)]:
        orphans = set(df["Vendor_ID"].dropna()) - set(V["Vendor_ID"])
        assert not orphans, f"{name} has unknown vendors: {sorted(orphans)}"


def test_evidence_points_equal_sum_of_flags():
    assert (V[FLAGS].sum(axis=1) == V["Evidence_Points"]).all()


def test_evidence_tier_matches_points():
    tier = pd.cut(V["Evidence_Points"], [-1, 2, 4, 7], labels=["Thin", "Moderate", "Strong"]).astype(str)
    assert (tier == V["Evidence_Tier"]).all()


def test_coordinates_inside_mumbai_bounds():
    ok = V.dropna(subset=["Lat", "Lon"])
    assert ok["Lat"].between(18.85, 19.35).all()
    assert ok["Lon"].between(72.70, 73.20).all()
    assert len(ok) == V["F_Coords"].sum()


def test_ratings_are_valid():
    assert R["Rating"].dropna().between(0, 5).all()
    assert (R["Review_Count"].dropna() >= 0).all()


def test_price_grades_and_range():
    assert set(PR["Grade"]) <= {"A", "B", "C", "D"}
    assert PR["Price_INR"].between(5, 1000).all()


def test_grade_a_prices_come_from_platform_menus():
    a = PR[PR["Grade"] == "A"]
    assert (a["Context"] == "Delivery/order platform").all()


def test_prices_and_coordinates_always_have_a_source_url():
    assert PR["Source_URL"].notna().all()
    used = C[C["Role"] == "Used in dashboard"]
    assert len(used) >= 20 and used["Source_URL"].notna().all()  # one unused, conflicting row has no URL
    assert PR["Observed"].notna().all()


def test_new_rating_rows_have_source_and_date():
    new = R[R["Origin"] != "Uploaded workbook"]
    assert new["Source_URL"].notna().all()
    assert new["Observed"].notna().all()


def test_known_gap_unlinked_ratings_from_uploaded_workbook():
    """Documented limitation (docs/LIMITATIONS.md): 'listing snapshot' ratings carried over
    from the first workbook have no URL. This guards against the gap growing silently."""
    missing = R["Source_URL"].isna().sum()
    assert missing <= 51
    assert (R.loc[R["Source_URL"].isna(), "Origin"] == "Uploaded workbook").all()


def test_classic_benchmark_uses_grade_a_only():
    a = PR[(PR["Grade"] == "A") & (PR["Is_Classic"] == "Yes")]["Price_INR"]
    assert len(a) >= 5
    assert 20 <= a.median() <= 40


def test_phone_numbers_not_published():
    assert "Phone" not in V.columns


def test_hours_parse_is_sane():
    h = json.loads((P / "vendor_hours.json").read_text())
    for vid, x in h.items():
        assert vid in set(V["Vendor_ID"])
        if x["o"] is not None and x["c"] is not None:
            assert x["c"] > x["o"], vid
        assert x["o"] is None or 0 <= x["o"] < 1440
