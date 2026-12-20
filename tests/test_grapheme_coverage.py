from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

from burmese_ukrainian.unicode import is_myanmar
from scripts.generate_grapheme_coverage import classify_codepoint

ROOT = Path(__file__).resolve().parents[1]
COVERAGE = ROOT / "data" / "burmese" / "grapheme_coverage.csv"
MANIFEST = ROOT / "data" / "burmese" / "grapheme_coverage_manifest.json"


def load_rows():
    with COVERAGE.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def test_unicode_18_inventory_covers_all_four_myanmar_blocks():
    rows = load_rows()
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    expected = set()
    for start, end in ((0x1000, 0x109F), (0xA9E0, 0xA9FF), (0xAA60, 0xAA7F), (0x116D0, 0x116FF)):
        expected.update(range(start, end + 1))
    actual = {int(row["codepoint"][2:], 16) for row in rows}
    assert actual == expected
    assert len(rows) == 272
    assert manifest["unicode_version"] == "18.0.0"
    assert manifest["row_count"] == 272
    assert manifest["assigned_count"] == 243
    assert manifest["independent_vowel_candidate_count"] == 7
    assert manifest["myanmar_script_range_count"] == 51
    assert manifest["myanmar_script_codepoint_count"] == 243
    assert manifest["script_myanmar_outside_coverage_blocks"] == []
    assert Counter(row["coverage_class"] for row in rows) == Counter(manifest["class_counts"])
    assert all(is_myanmar(chr(codepoint)) for codepoint in expected)


def test_core_symbols_extensions_and_reserved_codepoints_are_distinguished():
    by_cp = {int(row["codepoint"][2:], 16): row for row in load_rows()}
    for codepoint in range(0x1040, 0x1050):
        row = by_cp[codepoint]
        assert row["coverage_class"] == "NON_PHONOLOGICAL_TEXT"
        assert row["parser_status"] == "PASSTHROUGH_NONPHONOLOGICAL"
        assert row["ipa_status"] == "NOT_APPLICABLE"
    for codepoint in (0xA9E0, 0xAA60, 0x116D0):
        row = by_cp[codepoint]
        assert row["coverage_class"] == "RECOGNIZED_UNSUPPORTED_MYANMAR"
        assert row["parser_status"] == "RECOGNIZED_UNSUPPORTED"
        assert is_myanmar(chr(codepoint))
    assert by_cp[0xA9FF]["assigned"] == "false"
    assert by_cp[0xA9FF]["parser_status"] == "RECOGNIZED_UNASSIGNED_RESERVED"


def test_independent_vowels_are_marked_as_provisional_phonemic_candidates():
    by_cp = {int(row["codepoint"][2:], 16): row for row in load_rows()}
    for codepoint in (0x1023, 0x1024, 0x1025, 0x1026, 0x1027, 0x1029, 0x102A):
        row = by_cp[codepoint]
        assert row["coverage_class"] == "INDEPENDENT_VOWEL"
        assert row["ipa_status"] == "PROVISIONAL_PHONEMIC_CANDIDATE"
        assert row["rule_id"] == f"GOOGLE2020-INDEPENDENT-VOWEL-{codepoint:04X}"


def test_generator_classifier_does_not_infer_sounds_from_block_membership():
    assert classify_codepoint(0x1023, True, "Myanmar")[0] == "INDEPENDENT_VOWEL"
    assert classify_codepoint(0x1040, True, "Common")[0] == "NON_PHONOLOGICAL_TEXT"
    assert classify_codepoint(0xA9E0, True, "Myanmar")[0] == "RECOGNIZED_UNSUPPORTED_MYANMAR"
    assert classify_codepoint(0xA9FF, False, "Unknown")[1] == "RECOGNIZED_UNASSIGNED_RESERVED"
