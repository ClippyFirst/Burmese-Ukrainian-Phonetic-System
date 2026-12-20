"""The independent-vowel probes are structural inputs, never IPA gold."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV_FIXTURE = ROOT / "tests" / "fixtures" / "independent-vowel-probes.csv"
TEXT_FIXTURE = ROOT / "tests" / "fixtures" / "independent-vowel-probes.txt"
EXPECTED = {
    "U+1023": "ဣ",
    "U+1024": "ဤ",
    "U+1025": "ဥ",
    "U+1026": "ဦ",
    "U+1027": "ဧ",
    "U+1029": "ဩ",
    "U+102A": "ဪ",
}


def test_independent_vowel_fixture_covers_all_registry_letters_without_gold_labels():
    with CSV_FIXTURE.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert {row["codepoint"]: row["orthography"] for row in rows} == EXPECTED
    assert all(row["evidence_status"] == "STRUCTURAL_ONLY" for row in rows)
    assert all(not row["expected_ipa"].strip() for row in rows)
    assert all(row["source_id"] == "U18" for row in rows)
    assert [row["orthography"] for row in rows] == TEXT_FIXTURE.read_text(encoding="utf-8").splitlines()


def test_independent_vowel_probe_fixture_does_not_claim_pronunciation_gold():
    with CSV_FIXTURE.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 7
    assert not any(row["evidence_status"] == "GOLD_VERIFIED" for row in rows)
    assert not any(row["ipa_convention"].strip() for row in rows)
