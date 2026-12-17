"""Epitone is an unverified Burmese G2P candidate, not phonetic gold."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "burmese"


def rows(name):
    with (DATA / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def test_epitone_burmese_g2p_is_registered_as_unverified_candidate_only():
    sources = {row["source_id"]: row for row in rows("sources.csv")}
    claims = {row["claim_id"]: row for row in rows("source_claims.csv")}

    source = sources["EPITONE_BURMESE_G2P_2026"]
    claim = claims["CLM-EPITONE-BURMESE-G2P-001"]

    assert source["type"] == "software_candidate"
    assert "Epitone 0.1.0" in source["title"]
    assert "MIT" in source["scope"]
    assert "Alpha" in source["scope"]
    assert "four tone categories" in source["scope"]
    assert "medials and phonation" in source["scope"]
    assert "provenance attestation" in source["scope"]
    assert "neither release file" in source["scope"]
    assert "not independent IPA gold" in source["scope"]

    assert claim["source_id"] == "EPITONE_BURMESE_G2P_2026"
    assert claim["status"] == "DOCUMENTARY"
    assert "do not count it as independent adjudicated evidence" in claim["claim"]
    assert "promote its output to canonical IPA" in claim["claim"]
