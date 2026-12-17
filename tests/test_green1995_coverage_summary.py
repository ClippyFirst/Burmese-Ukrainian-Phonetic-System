import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "burmese" / "green-1995-major-rhymes.json"


def test_green_1995_fifty_rhymes_have_the_recorded_coda_tone_and_shape_distribution():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    rows = data["rhyme_records"]

    assert len(rows) == 50
    assert Counter(row["source_rime_group"] for row in rows) == {
        "/i/": 7,
        "/u/": 7,
        "/a/": 7,
        "/ɛ/": 4,
        "/ai/": 4,
        "/ei/": 7,
        "/au/": 7,
        "/ou/": 7,
    }
    assert Counter(row["tone_category"] for row in rows) == {
        "low": 14,
        "high": 14,
        "creaky": 14,
        "checked": 8,
    }
    assert Counter(row["coda"] or "OPEN" for row in rows) == {
        "OPEN": 21,
        "N": 21,
        "ʔ": 8,
    }
    assert Counter(row["rhyme_shape"] for row in rows) == {
        "CV": 21,
        "CVC": 13,
        "CVVC": 16,
    }


def test_green_1995_epsilon_nasal_absence_remains_an_accidental_gap():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    epsilon_gap = next(
        row for row in data["distribution_constraints"]
        if row["id"] == "GR95-EPSILON-N-GAP"
    )
    assert epsilon_gap["status"] == "SOURCE_REPORTED_GAP"
    assert "accidental gap" in epsilon_gap["statement"]
    assert "categorical ban" in epsilon_gap["statement"]


def test_green_1995_coverage_is_not_mistaken_for_a_lexical_or_full_cross_product():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    scope = data["scope"]
    assert scope["major_syllables_only"] is True
    assert scope["minor_syllables_included"] is False
    assert scope["speaker_sample"].startswith("This is a phonological analysis")
    assert scope["limitations"] == [
        "No lexical item list accompanies the 50-rhyme table.",
        "No onset or medial cross-product is supplied.",
        "No tone-by-prosodic-position measurements are supplied by this table.",
        "This is a four-way analysis and must not be merged with Duan & Zhu's eight-tone account.",
    ]
    assert all(row["ipa"] is None for row in data["rhyme_records"])
    assert data["runtime_policy"]["automatic_ipa_promotion"] is False
    assert data["runtime_policy"]["ukrainian_mapping"] is False
