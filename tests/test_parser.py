from burmese_ukrainian import parse_burmese


def test_medials_and_vowel():
    s = parse_burmese("ကြွေ")["syllables"][0]
    assert [m["id"] for m in s["medials"]] == ["medial_ra", "medial_wa"]
    assert s["vowel"]["signs"][0]["id"] == "e"


def test_malformed_virama_not_phonologized():
    s = parse_burmese("က္")["syllables"][0]
    assert s["analysis"]["status"] in {
        "invalid",
        "unsupported_or_malformed",
        "partially_unparsed",
    }


def test_empty_and_whitespace_only_input_are_not_successful_analysis():
    for text in ("", " ", "\t\n"):
        result = parse_burmese(text)
        assert result["status"] == "empty_input"
        assert result["normalized"] == text
        assert result["graphemes"] == []
        assert result["syllables"] == []


def test_non_burmese_myanmar_extension_letter_is_not_accepted_as_burmese():
    # U+AA60 is a Khamti letter in Myanmar Extended-A, not a Standard Burmese
    # onset. Block recognition must not be confused with Burmese inventory support.
    text = "\uAA60"
    result = parse_burmese(text)

    assert result["graphemes"] == [text]
    assert result["status"] == "contains_uncertainty_or_invalid_input"
    assert len(result["syllables"]) == 1
    syllable = result["syllables"][0]
    assert syllable["raw"] == text
    assert syllable["onset"] == {}
    assert syllable["analysis"]["status"] == "unsupported_or_malformed"


def test_adjacent_unknown_myanmar_extension_is_preserved_after_valid_syllable():
    source = "ကာ\uAA60"
    result = parse_burmese(source)

    assert result["normalized"] == source
    assert "".join(result["graphemes"]) == source
    assert len(result["syllables"]) == 1
    syllable = result["syllables"][0]
    assert syllable["raw"] == source
    assert syllable["analysis"]["status"] == "partially_unparsed"


def test_python_parser_reconstructs_mixed_sentence_source_units():
    source = "ကာ\tABC-42\r\n၁၂၃၊။\u200b𑛐 😀 العربية ဂီ"
    result = parse_burmese(source)

    assert result["normalized"] == source
    assert "".join(result["graphemes"]) == source
    assert "".join(syllable["raw"] for syllable in result["syllables"]) == source


def test_python_parser_preserves_multiline_mixed_script_adversarial_input():
    # Structural/source-integrity probe only: the unsupported Khamti code point
    # must remain visible between valid Burmese units. This is not IPA gold.
    source = "ကာ\\tABC-42\\r\\n၁၂၃၊။\\u200b𑛐 😀 العربية ဂီ"
    result = parse_burmese(source)

    assert result["normalized"] == source
    assert "".join(result["graphemes"]) == source
    assert "".join(syllable["raw"] for syllable in result["syllables"]) == source

    by_raw = {syllable["raw"]: syllable for syllable in result["syllables"]}
    assert by_raw["ကာ"]["analysis"]["status"] == "established"
    assert by_raw["𑛐"]["analysis"]["status"] == "unsupported_or_malformed"
    assert by_raw["ဂီ"]["analysis"]["status"] == "established"


def test_every_assigned_myanmar_letter_and_mark_is_losslessly_accounted_for():
    import csv
    from pathlib import Path

    coverage_path = Path(__file__).resolve().parents[1] / "data" / "burmese" / "grapheme_coverage.csv"
    with coverage_path.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    expected = [
        row for row in rows
        if row["assigned"] == "true" and row["general_category"][:1] in {"L", "M"}
    ]
    tested = 0
    for row in expected:
        char = row["character"]
        result = parse_burmese(char)
        assert "".join(item["raw"] for item in result["syllables"]) == char, (
            f"source lost for {row['codepoint']}"
        )
        assert len(result["syllables"]) == 1, row["codepoint"]
        syllable = result["syllables"][0]
        expected_codepoints = [f"U+{ord(item):04X}" for item in syllable["raw"]]
        assert syllable["codepoints"] == expected_codepoints, row["codepoint"]
        if syllable["analysis"]["status"] != "established":
            assert syllable["onset"] == {}
        tested += 1
    assert tested == len(expected)
    assert tested > 0
def test_unmodelled_myanmar_extension_letter_never_receives_synthetic_ipa():
    from burmese_ukrainian.ipa import to_ipa

    # Khamti U+AA60 is in a Myanmar block but outside the selected Burmese
    # phonological inventory; block membership must not create a sound value.
    result = to_ipa(chr(0xAA60))
    assert result["syllables"][0]["ipa"] is None
    assert result["syllables"][0]["phonetic_status"] == "analysis_dependent"
    assert result["syllables"][0]["raw"] == chr(0xAA60)


def test_asat_marked_final_consonant_is_attached_to_preceding_syllable():
    parsed = parse_burmese("မြန်")
    assert parsed["graphemes"] == ["မြန်"]
    assert len(parsed["syllables"]) == 1
    syllable = parsed["syllables"][0]
    assert syllable["medials"][0]["id"] == "medial_ra"
    assert syllable["coda"]["character"] == "န"
    assert syllable["coda"]["codepoint"] == "U+1014"
    assert syllable["coda"]["asat_codepoint"] == "U+103A"
    assert syllable["analysis"]["status"] == "established"


def test_asat_marked_coda_does_not_become_a_new_syllable_in_compound():
    parsed = parse_burmese("မြန်မာ")
    assert parsed["graphemes"] == ["မြန်", "မာ"]
    assert len(parsed["syllables"]) == 2
    assert parsed["syllables"][0]["coda"]["character"] == "န"
    assert parsed["syllables"][1]["onset"]["character"] == "မ"


def test_regular_checked_syllable_final_is_structurally_attached():
    parsed = parse_burmese("ကတ်")
    assert parsed["graphemes"] == ["ကတ်"]
    assert parsed["syllables"][0]["coda"]["character"] == "တ"

def test_mlc_medial_inventory_is_parsed_structurally_without_phonetic_guessing():
    # N2827 lists four basic medials plus five pairs and two triples.
    # These are orthographic parser fixtures, not IPA training/gold examples.
    fixtures = [
        ("ျ", ["medial_ya"]),
        ("ြ", ["medial_ra"]),
        ("ွ", ["medial_wa"]),
        ("ှ", ["medial_ha"]),
        ("ျွ", ["medial_ya", "medial_wa"]),
        ("ြွ", ["medial_ra", "medial_wa"]),
        ("ျှ", ["medial_ya", "medial_ha"]),
        ("ြှ", ["medial_ra", "medial_ha"]),
        ("ွှ", ["medial_wa", "medial_ha"]),
        ("ျွှ", ["medial_ya", "medial_wa", "medial_ha"]),
        ("ြွှ", ["medial_ra", "medial_wa", "medial_ha"]),
    ]
    for sequence, expected_medials in fixtures:
        source = "က" + sequence
        result = parse_burmese(source)
        assert result["status"] == "ok", source
        assert result["graphemes"] == [source]
        assert len(result["syllables"]) == 1
        syllable = result["syllables"][0]
        assert syllable["onset"]["character"] == "က"
        assert [medial["id"] for medial in syllable["medials"]] == expected_medials
        assert syllable["analysis"]["status"] == "established"
        assert syllable["ipa"] is None
        assert syllable["phonology"] == {}


def test_kinzi_is_attached_as_final_nasal_to_preceding_syllable():
    parsed = parse_burmese("မင်္ဂလာ")

    assert parsed["graphemes"] == ["မင်္", "ဂ", "လာ"]
    assert len(parsed["syllables"]) == 3
    first = parsed["syllables"][0]
    assert first["onset"]["character"] == "မ"
    assert first["kinzi"]["position"] == "coda"
    assert first["kinzi"]["phonological_role"] == "final_nasal"
    assert first["coda"]["character"] == "င"
    assert first["coda"]["orthographic_function"] == "kinzi_final_nasal"
    assert first["analysis"]["status"] == "established"


def test_independent_vowels_are_structural_vowels_not_consonant_onsets():
    from burmese_ukrainian.unicode import BASE_CONSONANTS, INDEPENDENT_VOWELS

    for codepoint in (0x1023, 0x1024, 0x1025, 0x1026, 0x1027, 0x1029, 0x102A):
        character = chr(codepoint)
        assert character in INDEPENDENT_VOWELS
        assert character not in BASE_CONSONANTS
        result = parse_burmese(character)
        assert result["graphemes"] == [character]
        syllable = result["syllables"][0]
        assert syllable["onset"] == {}
        assert syllable["independent_vowel"]["character"] == character
        assert syllable["independent_vowel"]["codepoint"] == f"U+{codepoint:04X}"
        assert syllable["analysis"]["status"] == "established"


def test_myanmar_aforementioned_symbol_is_not_a_consonant_or_syllable_onset():
    from burmese_ukrainian import segment_graphemes

    symbol = "\u104e"
    source = "က" + symbol + "က"
    assert segment_graphemes(source) == ["က", symbol, "က"]
    result = parse_burmese(source)
    assert result["graphemes"] == ["က", symbol, "က"]
    middle = result["syllables"][1]
    assert middle["raw"] == symbol
    assert middle["onset"] == {}
    assert middle["status"] == "unsupported_or_malformed"


def test_source_attested_shared_coda_onset_examples_are_linked_without_duplicating_text():
    import json
    from pathlib import Path

    fixture_path = Path(__file__).resolve().parent / "fixtures" / "shared_coda_onset_cases.json"
    fixture = json.loads(fixture_path.read_text(encoding="utf-8"))

    for case in fixture["cases"]:
        parsed = parse_burmese(case["input"])
        assert parsed["status"] == "ok", case["id"]
        assert parsed["graphemes"] == case["expected_syllable_raw"], case["id"]
        assert "".join(parsed["graphemes"]) == case["input"], case["id"]
        assert len(parsed["syllables"]) == len(case["expected_syllable_raw"]), case["id"]
        left = parsed["syllables"][case["left_syllable_index"]]
        right = parsed["syllables"][case["right_syllable_index"]]
        assert left["coda"]["character"] == case["shared_character"], case["id"]
        assert left["coda"]["orthographic_function"] == "shared_coda_onset", case["id"]
        assert left["coda"]["shared_with_next_onset"] is True, case["id"]
        assert right["onset"]["character"] == case["shared_character"], case["id"]
        assert right["onset"]["shared_from_previous_coda"] is True, case["id"]
        assert parsed["shared_coda_onset_boundaries"][0]["canonical_ipa"] is None, case["id"]
        assert parsed["shared_coda_onset_boundaries"][0]["source_id"] == fixture["source_id"], case["id"]
        if case.get("next_medials"):
            assert [item["id"] for item in right["medials"]] == case["next_medials"], case["id"]
        if case.get("next_vowel_signs"):
            assert [item["id"] for item in right["vowel"]["signs"]] == case["next_vowel_signs"], case["id"]
        if case.get("next_coda"):
            assert right["coda"]["character"] == case["next_coda"], case["id"]


def test_shared_coda_onset_is_not_inferred_across_whitespace_or_at_word_start():
    for source in ("ယော က်ျား", "က်ျား"):
        parsed = parse_burmese(source)
        assert parsed["shared_coda_onset_boundaries"] == [], source


def test_ordinary_coda_followed_by_a_new_consonant_keeps_existing_segmentation():
    parsed = parse_burmese("မြန်မာ")
    assert parsed["graphemes"] == ["မြန်", "မာ"]
    assert parsed["shared_coda_onset_boundaries"] == []
    assert parsed["syllables"][0]["coda"]["character"] == "န"
    assert parsed["syllables"][1]["onset"]["character"] == "မ"
