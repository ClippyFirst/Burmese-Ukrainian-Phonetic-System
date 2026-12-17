"""Ni (2025) onset-conditioned F0 evidence stays source-scoped and withheld."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "burmese"


def rows(name):
    with (DATA / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def test_ni2025_onset_f0_evidence_is_registered_and_withheld():
    sources = {row["source_id"]: row for row in rows("sources.csv")}
    claims = {row["claim_id"]: row for row in rows("source_claims.csv")}
    evidence = {row["evidence_id"]: row for row in rows("rime_prosody_evidence.csv")}

    source = sources["NI2025"]
    claim = claims["CLM-NI2025-BIDIRECTIONAL-ONSET-F0-001"]
    row = evidence["NI25-BIDIRECTIONAL-ONSET-F0-001"]

    assert source["title"] == "Bidirectional Consonantal Effects on Vowel F0 Production in Burmese"
    assert "four native Burmese-English bilingual speakers" in source["scope"]
    assert "F0 only" in source["scope"]
    assert claim["source_id"] == "NI2025"
    assert claim["status"] == "ANALYSIS_DEPENDENT"
    assert "not a new lexical tone" in claim["claim"]
    assert row["source_id"] == "NI2025"
    assert row["claim_id"] == claim["claim_id"]
    assert row["dimension"] == "tone_phonetics"
    assert row["evidence_status"] == "experimental_observation"
    assert row["runtime_status"] == "WITHHELD"
    assert "/b–p/ β=2.46 p=.036" in row["reported_realization"]
    assert "/d–t/ β=1.88 p=.108" in row["reported_realization"]
    assert "four native Burmese–English bilinguals" in row["profile_scope"].lower()
    assert "general sandhi rule" in row["implementation_consequence"].lower()
    assert "confusion matrices" in row["notes"]
