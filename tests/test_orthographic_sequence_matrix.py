from __future__ import annotations

import csv
from pathlib import Path

from burmese_ukrainian.parser import parse_burmese

ROOT = Path(__file__).resolve().parents[1]
MATRIX = ROOT / "tests" / "fixtures" / "burmese-orthographic-sequence-matrix.csv"


def load_cases():
    with MATRIX.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def decode_codepoints(value: str) -> str:
    return "".join(chr(int(item.removeprefix("U+"), 16)) for item in value.split())


def test_unicode18_sequence_matrix_preserves_source_and_expected_structure():
    cases = load_cases()
    assert len(cases) >= 10

    for case in cases:
        source = decode_codepoints(case["input_codepoints"])
        assert source == case["input"], case["case_id"]
        result = parse_burmese(source)
        assert result["normalized"] == "".join(result["graphemes"]), case["case_id"]
        shared_examples = {"UNICODE_CONTRACTION_YEOKYAW": "က", "UNICODE_CONTRACTION_KYUNOP": "န"}
        expected_count = 2 if case["case_id"] in shared_examples else 1
        assert len(result["syllables"]) == expected_count, case["case_id"]
        assert all(item["status"] == case["expected_parser_status"] for item in result["syllables"]), case["case_id"]
        assert "".join(item["raw"] for item in result["syllables"]) == result["normalized"], case["case_id"]
        if case["case_id"] in shared_examples:
            assert len(result["shared_coda_onset_boundaries"]) == 1
            assert result["shared_coda_onset_boundaries"][0]["character"] == shared_examples[case["case_id"]]
        else:
            assert result["shared_coda_onset_boundaries"] == [], case["case_id"]


def test_canonically_equivalent_dot_below_asat_orders_normalize_identically():
    cases = {case["case_id"]: case for case in load_cases()}
    first = parse_burmese(decode_codepoints(cases["DOT_ASAT_A"]["input_codepoints"]))
    second = parse_burmese(decode_codepoints(cases["DOT_ASAT_B"]["input_codepoints"]))

    assert first["normalized"] == second["normalized"]
    assert first["syllables"][0]["status"] == "established"
    assert second["syllables"][0]["status"] == "established"


def test_matrix_does_not_confuse_parser_structure_with_pronunciation_gold():
    cases = load_cases()
    assert all("expected_ipa" not in case for case in cases)
    assert {case["classification"] for case in cases} == {
        "TABLE_SEQUENCE",
        "CANONICAL_EQUIVALENCE",
        "ORDER_CONTRARY",
        "UNICODE_WORKED_EXAMPLE",
    }
