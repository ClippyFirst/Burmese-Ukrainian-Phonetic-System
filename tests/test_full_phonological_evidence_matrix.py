"""Complete source-scoped Burmese phonology matrix; no inferred lexical IPA."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "burmese"


def rows(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def test_full_phonological_matrix_has_all_dimensions_and_source_linkage():
    matrix = rows(DATA / "full_phonological_evidence_matrix.csv")
    sources = {row["source_id"] for row in rows(DATA / "sources.csv")}

    assert len(matrix) >= 25
    assert len({row["matrix_id"] for row in matrix}) == len(matrix)
    assert {row["dimension"] for row in matrix} >= {
        "syllable_structure",
        "onset",
        "medial",
        "rime",
        "coda",
        "tone",
        "phonation",
        "prosody",
        "cross_dimension",
        "profile",
    }
    required = {
        "matrix_id", "dimension", "cell_or_interaction", "profile_scope",
        "evidence_status", "coverage_status", "source_ids", "source_locator",
        "established_finding", "unknown_or_not_generalizable",
        "runtime_status",
    }
    for row in matrix:
        assert set(row) == required
        assert row["matrix_id"].strip()
        assert row["cell_or_interaction"].strip()
        assert row["profile_scope"].strip()
        assert row["source_locator"].strip()
        assert row["established_finding"].strip()
        assert row["unknown_or_not_generalizable"].strip()
        assert row["coverage_status"] in {
            "SOURCE_SCOPED_ATTESTED",
            "SOURCE_SCOPED_PARTIAL",
            "ORTHOGRAPHIC_ONLY",
            "COMPETING_ANALYSIS",
            "NOT_COVERED",
            "PROFILE_LIMITED",
        }
        assert row["runtime_status"] == "WITHHELD"
        for source_id in row["source_ids"].split(";"):
            assert source_id in sources


def test_matrix_preserves_competing_tone_analyses_and_nasal_coda_constraint():
    matrix = {row["matrix_id"]: row for row in rows(DATA / "full_phonological_evidence_matrix.csv")}
    assert matrix["TONE-TRADITIONAL-FOUR"]["coverage_status"] == "SOURCE_SCOPED_ATTESTED"
    assert matrix["TONE-DOUBLE-REGISTER-EIGHT"]["coverage_status"] == "COMPETING_ANALYSIS"
    assert "not averaged" in matrix["TONE-DOUBLE-REGISTER-EIGHT"]["unknown_or_not_generalizable"]
    assert "checked" in matrix["CODA-NASAL-TONE-RESTRICTION"]["established_finding"]


def test_matrix_marks_the_full_cartesian_cross_product_as_not_covered():
    matrix = {row["matrix_id"]: row for row in rows(DATA / "full_phonological_evidence_matrix.csv")}
    row = matrix["FULL-LEXICAL-CROSS-PRODUCT"]
    assert row["coverage_status"] == "NOT_COVERED"
    assert "audio" in row["unknown_or_not_generalizable"].lower()
    assert "speaker" in row["unknown_or_not_generalizable"].lower()
    assert row["runtime_status"] == "WITHHELD"


def test_matrix_keeps_orthographic_medial_inventory_separate_from_phonological_values():
    matrix = {row["matrix_id"]: row for row in rows(DATA / "full_phonological_evidence_matrix.csv")}
    for key in ("MEDIAL-YA", "MEDIAL-RA", "MEDIAL-WA", "MEDIAL-HA", "MEDIAL-MULTIPLE"):
        assert matrix[key]["dimension"] == "medial"
        assert matrix[key]["runtime_status"] == "WITHHELD"
    assert matrix["MEDIAL-MULTIPLE"]["coverage_status"] == "ORTHOGRAPHIC_ONLY"


def test_segmental_registry_counts_match_the_consolidated_matrix():
    onsets = rows(DATA / "ipa_onsets.csv")
    vowels = rows(DATA / "ipa_vowels.csv")
    matrix = {row["matrix_id"]: row for row in rows(DATA / "full_phonological_evidence_matrix.csv")}

    assert len(onsets) == 29
    assert "29 onset correspondences" in matrix["SEGMENTAL-ONSET-REGISTER"]["established_finding"]
    assert len(vowels) == 12
    assert "12 vowel-related entries" in matrix["SEGMENTAL-VOWEL-REGISTER"]["established_finding"]

def test_documented_dimension_counts_match_the_machine_readable_matrix():
    from collections import Counter

    matrix = rows(DATA / "full_phonological_evidence_matrix.csv")
    counts = Counter(row["dimension"] for row in matrix)
    expected = {
        "syllable_structure": 2,
        "onset": 4,
        "onset × prosody": 1,
        "medial": 6,
        "rime": 3,
        "coda": 3,
        "coda × tone": 1,
        "rime × coda": 4,
        "tone": 1,
        "tone × phonation": 2,
        "tone × onset": 1,
        "phonation": 3,
        "prosody": 4,
        "profile": 2,
        "cross_dimension": 1,
    }
    assert counts == expected

    document = (
        ROOT / "docs" / "research" /
        "BURMESE-FULL-PHONOLOGICAL-EVIDENCE-MATRIX-2026-12-17.md"
    ).read_text(encoding="utf-8")
    labels = {
        "syllable_structure": "Syllable structure",
        "onset": "Onset",
        "onset × prosody": "Onset × prosody",
        "medial": "Medial",
        "rime": "Rime",
        "coda": "Coda",
        "coda × tone": "Coda × tone",
        "rime × coda": "Rime × coda",
        "tone": "Tone",
        "tone × phonation": "Tone × phonation",
        "tone × onset": "Tone × onset",
        "phonation": "Phonation",
        "prosody": "Prosody",
        "profile": "Profile",
        "cross_dimension": "Full cross-dimension",
    }
    for dimension, label in labels.items():
        assert f"| {label} | {expected[dimension]} |" in document


def test_gruber_2006_register_cue_slice_is_partial_and_not_yangon_gold():
    matrix = {row["matrix_id"]: row for row in rows(DATA / "full_phonological_evidence_matrix.csv")}
    row = matrix["TONE-VOWEL-REGISTER-ACOUSTICS-GRUBER2006"]
    assert row["dimension"] == "tone × phonation"
    assert row["coverage_status"] == "SOURCE_SCOPED_PARTIAL"
    assert row["source_ids"] == "GRUBER_FEIZOLLAHI2006"
    assert "four speakers" in row["profile_scope"]
    assert "dialect/region not specified" in row["profile_scope"]
    assert "pitch height and timing" in row["established_finding"]
    assert "not establish a Yangon profile" in row["unknown_or_not_generalizable"]
    assert row["runtime_status"] == "WITHHELD"
