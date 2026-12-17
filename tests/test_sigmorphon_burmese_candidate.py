"""Pin the SIGMORPHON Burmese G2P candidate's scope and rights boundary."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "burmese"


def rows(name):
    with (DATA / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def test_sigmorphon_burmese_dataset_is_a_candidate_not_independent_gold():
    sources = {row["source_id"]: row for row in rows("sources.csv")}
    claims = {row["claim_id"]: row for row in rows("source_claims.csv")}

    source = sources["SIGMORPHON2022_BURMESE"]
    assert "eb5c6f4772950cf8adf9e803910ea01d9f97dd3f" in source["scope"]
    assert "800 Burmese training pairs" in source["scope"]
    assert "100 development pairs" in source["scope"]
    assert "100 test inputs without reference IPA" in source["scope"]
    assert "841 Shan transfer pairs" in source["scope"]
    assert "CC BY-SA 3.0" in source["scope"]
    assert "organizer approval" in source["scope"]
    assert "not independent adjudicated IPA gold" in source["scope"]

    dataset_claim = claims["CLM-SIGMORPHON2022-BURMESE-001"]
    assert dataset_claim["source_id"] == "SIGMORPHON2022_BURMESE"
    assert dataset_claim["status"] == "DOCUMENTARY"
    assert "800" in dataset_claim["claim"] and "100" in dataset_claim["claim"]
    assert "zero overlap across train/dev/test" in dataset_claim["claim"]

    baseline_claim = claims["CLM-SIGMORPHON2022-BURMESE-BASELINE-001"]
    assert baseline_claim["source_id"] == "SIGMORPHON2022_BURMESE"
    assert baseline_claim["status"] == "DOCUMENTARY"
    assert "29.00" in baseline_claim["claim"]
    assert "official high-data baseline" in baseline_claim["claim"]
