"""Epitone is inspectable source code but remains an unvalidated Burmese G2P candidate."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "burmese"


def rows(name):
    with (DATA / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def test_epitone_burmese_g2p_is_registered_as_unvalidated_candidate_only():
    sources = {row["source_id"]: row for row in rows("sources.csv")}
    claims = {row["claim_id"]: row for row in rows("source_claims.csv")}

    source = sources["EPITONE_BURMESE_G2P_2026"]
    claim = claims["CLM-EPITONE-BURMESE-G2P-001"]

    assert source["type"] == "software_candidate"
    assert "Epitone 0.1.0" in source["title"]
    assert "MIT" in source["scope"]
    assert "Alpha" in source["scope"]
    assert "four tone categories" in source["scope"]
    assert "medials, phonation" in source["scope"]
    assert "no PyPI provenance attestation" in source["scope"]
    assert "5e424898ddebb3f59a666b7edfb593bc1060ecee" in source["scope"]
    assert "not a learned model" in source["scope"]
    assert "BREATHY" in source["scope"] and "never selected" in source["scope"]
    assert "not independent profile-matched gold" in source["scope"]

    assert claim["source_id"] == "EPITONE_BURMESE_G2P_2026"
    assert claim["status"] == "DOCUMENTARY"
    assert "do not count it as an independent consensus provider" in claim["claim"]
    assert "do not promote its outputs to canonical IPA" in claim["claim"]
