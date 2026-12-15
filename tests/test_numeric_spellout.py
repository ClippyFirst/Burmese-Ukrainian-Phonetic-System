import pytest

from burmese_ukrainian import to_ipa, spellout_cardinal, expand_numeric_tokens, NumericContextRequired


def test_mixed_text_cardinal_tokens_expand_before_ipa():
    result = to_ipa("မြန်မာ ၂၀၂၆")
    assert result["numeric_expansion"]["status"] == "EXPANDED"
    assert result["numeric_expansion"]["tokens"][0]["source"] == "၂၀၂၆"
    assert result["numeric_expansion"]["tokens"][0]["spoken_form"] == "နှစ်ထောင့်နှစ်ဆယ်ခြောက်"
    assert result["input"] == "မြန်မာ ၂၀၂၆"


def test_mixed_text_date_is_not_guessed_as_a_cardinal():
    result = to_ipa("မြန်မာ ၂၀၂၆-၁၂-၁၅")
    assert result["numeric_expansion"]["status"] == "CONTEXT_REQUIRED"
    assert result["status"] == "contains_uncertainty_or_invalid_input"


def test_currency_percentage_and_malformed_groups_require_context():
    source = "price $12 and 20% and 12,34"
    expanded, records = expand_numeric_tokens(source)
    assert expanded == source
    assert [item["status"] for item in records] == ["CONTEXT_REQUIRED", "CONTEXT_REQUIRED", "INVALID"]


def test_valid_grouped_decimal_expands_as_one_number():
    expanded, records = expand_numeric_tokens("sum 1,234.56")
    assert "ထောင့်" in expanded
    assert records[0]["source"] == "1,234.56"


def test_urls_identifiers_ordinals_units_and_math_require_context():
    source = "price $12 and 20% and 12,34 #7 1st 5kg 3+4 USD 10 https://x.test/9 user123@example.com @user123"
    expanded, records = expand_numeric_tokens(source)
    assert expanded == source
    assert len(records) == 11
    assert all(item["status"] in {"CONTEXT_REQUIRED", "INVALID"} for item in records)


def test_all_ten_myanmar_digit_graphemes_have_spellout_forms():
    expected = ["သုည", "တစ်", "နှစ်", "သုံး", "လေး", "ငါး", "ခြောက်", "ခုနှစ်", "ရှစ်", "ကိုး"]
    assert [spellout_cardinal(str(i)) for i in range(10)] == expected
    native = "".join(chr(0x1040 + i) for i in range(10))
    assert [spellout_cardinal(ch) for ch in native] == expected


def test_foreign_or_mixed_digit_scripts_are_not_silently_reinterpreted():
    for token in ("١٢", "1၁", "²"):
        with pytest.raises(NumericContextRequired):
            spellout_cardinal(token)


def test_myanmar_and_ascii_digits_share_cardinal_rules():
    assert spellout_cardinal("၁၁") == "ဆယ့်တစ်"
    assert spellout_cardinal("11") == "ဆယ့်တစ်"


def test_place_value_composition():
    # CLDR's special 1001 rule inserts the linking -့ before a remainder.
    assert spellout_cardinal("၂၀၂၆") == "နှစ်ထောင့်နှစ်ဆယ်ခြောက်"
    assert spellout_cardinal("၁၀၀၁") == "တစ်ထောင့်တစ်"


def test_decimal_fraction_uses_cldr_cardinal_rule():
    assert spellout_cardinal("၁.၀၅") == "တစ်ဒသမငါး"


def test_negative_number_uses_locale_word():
    assert spellout_cardinal("-၁၂") == "အနုတ်ဆယ့်နှစ်"


def test_date_like_token_requires_context_instead_of_guessing_cardinal():
    with pytest.raises(NumericContextRequired):
        spellout_cardinal("၂၀၂၆-၁၂-၁၅")


def test_invalid_grouping_is_rejected():
    with pytest.raises(ValueError):
        spellout_cardinal("12,34")


def test_numeric_input_enters_the_normal_ipa_first_analysis_pipeline():
    result = to_ipa("၁၁")
    assert result["numeric_expansion"]["spoken_form"] == "ဆယ့်တစ်"
    assert result["input"] == "၁၁"
    assert result["syllables"]
    assert "ipa" in result


def test_date_like_input_is_not_silently_treated_as_cardinal():
    result = to_ipa("၂၀၂၆-၁၂-၁၅")
    assert result["numeric_expansion"]["status"] == "CONTEXT_REQUIRED"
    assert result["ipa"] == "?"


def test_numeric_prefix_hyphenated_identifier_is_not_spelled_out():
    source = "123-ABC and ABC-123"
    expanded, records = expand_numeric_tokens(source)
    assert expanded == source
    assert records[0]["status"] == "CONTEXT_REQUIRED"
    assert records[0]["reason"] == "hyphenated_identifier"


def test_spaced_date_and_range_are_not_spelled_as_separate_cardinals():
    source = "date 12 / 15 / 2026 and range 3 - 4"
    expanded, records = expand_numeric_tokens(source)
    assert expanded == source
    assert [item["status"] for item in records] == ["CONTEXT_REQUIRED", "CONTEXT_REQUIRED"]


def test_all_cldr_place_value_boundaries():
    cases = {
        "10": "ဆယ်",
        "11": "ဆယ့်တစ်",
        "19": "ဆယ့်ကိုး",
        "20": "နှစ်ဆယ်",
        "21": "နှစ်ဆယ်တစ်",
        "30": "သုံးဆယ်",
        "99": "ကိုးဆယ်ကိုး",
        "100": "တစ်ရာ",
        "101": "တစ်ရာ့တစ်",
        "999": "ကိုးရာ့ကိုးဆယ်ကိုး",
        "1000": "တစ်ထောင်",
        "1001": "တစ်ထောင့်တစ်",
        "10000": "တစ်သောင်း",
        "100000": "တစ်သိန်း",
        "1000000": "တစ်သန်း",
        "10000000": "တစ်ကုဋေ",
        "100000000000000": "တစ်ကောဋိ",
    }
    for source, expected in cases.items():
        assert spellout_cardinal(source) == expected
