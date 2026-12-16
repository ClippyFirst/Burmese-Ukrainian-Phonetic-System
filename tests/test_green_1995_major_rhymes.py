import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "burmese" / "green-1995-major-rhymes.json"
SCHEMA = ROOT / "schemas" / "burmese-green1995-major-rhymes.schema.json"


def test_green_1995_fifty_major_rhymes_are_complete_and_unique():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    rows = data["rhyme_records"]
    assert data["schema"] == schema["properties"]["schema"]["const"]
    assert data["source"]["source_id"] == "GREEN1995"
    assert len(rows) == 50
    assert [row["table_number"] for row in rows] == list(range(1, 51))
    assert len({row["id"] for row in rows}) == 50
    assert all(row["ipa"] is None for row in rows)
    assert all(row["status"] == "SOURCE_REPORTED" for row in rows)
    assert {row["tone_category"] for row in rows} == {"low", "high", "creaky", "checked"}


def test_green_1995_rhyme_distribution_preserves_source_constraints():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    rows = data["rhyme_records"]
    assert not any(row["source_rime_group"] == "/ɛ/" and row["coda"] == "N" for row in rows)
    open_allophones = [row for row in rows if row["source_rime_group"] in {"/ei/", "/au/", "/ou/"} and row["coda"] is None]
    assert len(open_allophones) == 9
    assert not any(row["source_rime_group"] == "/ai/" and row["coda"] is None for row in rows)
    assert all(row["underlying_status"] == "OPEN_ALLOPHONE" for row in open_allophones)
    expected_initials = {"/ei/": {"e", "è", "é"}, "/au/": {"ø"}, "/ou/": {"o", "ò", "ó"}}
    assert all(row["source_surface_form"].endswith(":") and row["source_surface_form"][0] in expected_initials[row["source_rime_group"]] for row in open_allophones)
    assert all("allophone" in row["notes"].lower() for row in open_allophones)
    ambiguous = [row for row in rows if row["source_rime_group"] == "/ɛ/" and row["coda"] is None]
    assert len(ambiguous) == 3
    assert all(row["underlying_rime_candidates"] == ["/ɛ/", "/ai/"] for row in ambiguous)
    assert all(row["underlying_status"] == "OPEN_SURFACE_NEUTRALIZATION_UNRESOLVED" for row in ambiguous)


def test_green_1995_rhyme_register_is_not_gold_or_runtime_data():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    policy = data["runtime_policy"]
    assert data["status"] == "SOURCE_REPORTED_NOT_GOLD_NOT_RUNTIME"
    assert policy["automatic_ipa_promotion"] is False
    assert policy["automatic_tone_rule_promotion"] is False
    assert policy["automatic_medial_mapping"] is False
    assert policy["ukrainian_mapping"] is False
    assert data["scope"]["phonemic_vowel_length"] is False
    assert data["scope"]["major_syllables_only"] is True
