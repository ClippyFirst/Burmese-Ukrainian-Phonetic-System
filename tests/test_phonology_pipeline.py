from pathlib import Path

from burmese_ukrainian.ipa import to_ipa
from burmese_ukrainian.practical import transcribe_ipa
from burmese_ukrainian.phonology import load_phonology_registry


ROOT = Path(__file__).resolve().parents[1]


def test_simple_segmental_ipa_exposes_typed_source_backed_components():
    result = to_ipa("ကာ")
    syllable = result["syllables"][0]

    assert syllable["ipa"] == "ka"
    assert syllable["phonology"] == {
        "status": "SEGMENTAL_ONLY",
        "ipa": "ka",
        "segments": [
            {
                "kind": "onset",
                "source": "က",
                "ipa": "k",
                "status": "established",
                "evidence": ["U18", "GREEN2002"],
            },
            {
                "kind": "vowel",
                "source": "aa",
                "ipa": "a",
                "status": "established",
                "evidence": ["U18", "GREEN2002"],
            },
        ],
        "unresolved_features": [
            "tone",
            "phonation",
            "quantity",
            "profile_adjudication",
        ],
        "rule_ids": [],
    }


def test_registry_override_changes_real_ipa_output_without_editing_runtime_tables(tmp_path):
    onset_rows = (ROOT / "data/burmese/ipa_onsets.csv").read_text(encoding="utf-8")
    vowel_rows = (ROOT / "data/burmese/ipa_vowels.csv").read_text(encoding="utf-8")
    (tmp_path / "ipa_onsets.csv").write_text(
        onset_rows.replace("က,k,established", "က,q,established"),
        encoding="utf-8",
    )
    (tmp_path / "ipa_vowels.csv").write_text(
        vowel_rows.replace("aa,a,established", "aa,ɑ,established"),
        encoding="utf-8",
    )
    (tmp_path / "ipa_independent_vowels.csv").write_text(
        (ROOT / "data/burmese/ipa_independent_vowels.csv").read_text(encoding="utf-8"),
        encoding="utf-8",
    )

    registry = load_phonology_registry(tmp_path)
    result = to_ipa("ကာ", registry=registry)

    assert result["syllables"][0]["ipa"] == "qɑ"
    assert result["syllables"][0]["phonology"]["segments"][0]["ipa"] == "q"
    assert result["syllables"][0]["phonology"]["segments"][1]["ipa"] == "ɑ"


def test_unresolved_medial_coda_and_prosody_remain_explicitly_withheld():
    for source, feature in (
        ("ကျာ", "medial"),
        ("ကတ်", "coda"),
        ("ကာ့", "prosody"),
    ):
        syllable = to_ipa(source)["syllables"][0]
        assert syllable["ipa"] is None, source
        assert feature in syllable["phonology"]["unresolved_features"], source
        assert syllable["phonology"]["status"] == "NOT_ESTABLISHED", source


def test_installed_registry_data_is_used_without_a_source_checkout(tmp_path, monkeypatch):
    import shutil
    import burmese_ukrainian.phonology as phonology

    installed = (
        tmp_path
        / "prefix"
        / "share"
        / "burmese-ukrainian-phonetic-system"
        / "data"
        / "burmese"
    )
    installed.mkdir(parents=True)
    for name in ("ipa_onsets.csv", "ipa_vowels.csv", "ipa_independent_vowels.csv"):
        shutil.copyfile(ROOT / "data" / "burmese" / name, installed / name)

    monkeypatch.setattr(phonology, "_DEFAULT_DATA_DIR", tmp_path / "missing-source-tree")
    monkeypatch.setattr(phonology.sysconfig, "get_path", lambda key: str(tmp_path / "prefix"))

    registry = phonology.load_phonology_registry()
    assert registry["onsets"]["က"]["ipa"] == "k"
    assert registry["vowels"]["aa"]["ipa"] == "a"


def test_python_phonology_output_matches_shared_browser_contract():
    import json

    fixture_path = ROOT / "tests" / "fixtures" / "shared_phonology_contract.json"
    contract = json.loads(fixture_path.read_text(encoding="utf-8"))
    for case in contract["cases"]:
        result = to_ipa(case["input"])
        assert len(result["syllables"]) == 1, case["id"]
        assert result["syllables"][0]["phonology"] == case["expected"], case["id"]



def test_analysis_dependent_source_rows_produce_separate_provisional_ipa_only():
    for source, expected in (("ကီ", "ki"), ("ကဲ", "kɛ"), ("ကူ", "ku"), ("စေ", "se")):
        syllable = to_ipa(source)["syllables"][0]
        assert syllable["ipa"] is None
        assert syllable["phonology"]["status"] == "NOT_ESTABLISHED"
        assert syllable["phonology"]["provisional_ipa"] == expected
        assert syllable["phonology"]["provisional_status"] == "PROVISIONAL_SEGMENTAL_ONLY"
        assert all(part["evidence"] for part in syllable["phonology"]["provisional_segments"])


def test_green2005_source_locators_are_attached_to_simple_cv_segments():
    for source, expected in (("နီ", "ni"), ("လေ", "le"), ("ပူ", "pu"), ("နေ", "ne")):
        syllable = to_ipa(source)["syllables"][0]
        candidate = syllable["ipa"] or syllable["phonology"].get("provisional_ipa")
        parts = syllable["phonology"].get("provisional_segments") or syllable["phonology"]["segments"]
        assert candidate == expected, source
        assert all(part.get("source_locator") for part in parts), source
        assert "tone" in syllable["phonology"]["unresolved_features"], source


def test_wiktionary_sa_lexical_ipa_is_adaptable_but_not_generalized_as_b():
    syllable = to_ipa("ဆာ")["syllables"][0]
    phonology = syllable["phonology"]
    assert syllable["ipa"] is None
    assert "tone" in phonology["unresolved_features"]

    rendered = transcribe_ipa("/sʰà/")
    assert rendered["text"] == "с'а"
    assert rendered["unsupported"] is None
    assert any(item["kind"] == "tone" for item in rendered["prosody"])



def test_non_velar_ya_ra_medials_expose_only_source_backed_provisional_segmental_ipa():
    for source, medial in (("ပျီ", "medial_ya"), ("ပြီ", "medial_ra")):
        syllable = to_ipa(source)["syllables"][0]
        phonology = syllable["phonology"]
        assert syllable["ipa"] is None
        assert phonology["status"] == "NOT_ESTABLISHED"
        assert phonology["provisional_ipa"] == ("pji" if medial == "medial_ya" else "pji")
        assert phonology["provisional_status"] == "PROVISIONAL_SEGMENTAL_ONLY"
        medial_segment = next(item for item in phonology["provisional_segments"] if item["kind"] == "medial")
        assert medial_segment["source"] == medial
        assert medial_segment["ipa"] == "j"
        assert medial_segment["status"] == "analysis_dependent"
        assert medial_segment["evidence"] == ["ISHIDA2026"]
        assert phonology["rule_ids"] == ["MEDIAL_YA_RA_DEFAULT_J"]
        assert "medial" in phonology["unresolved_features"]


def test_exact_ishida_velar_ya_ra_pairs_expose_only_provisional_onset_candidates():
    cases = (
        ("ကျီ", "tɕi", "U+1000 U+103B"),
        ("ကြီ", "tɕi", "U+1000 U+103C"),
        ("ချီ", "tɕʰi", "U+1001 U+103B"),
        ("ခြီ", "tɕʰi", "U+1001 U+103C"),
        ("ဂျီ", "dʑi", "U+1002 U+103B"),
        ("ဂြီ", "dʑi", "U+1002 U+103C"),
        ("ငြီ", "ɲi", "U+1004 U+103C"),
    )
    for source, expected, sequence in cases:
        phonology = to_ipa(source)["syllables"][0]["phonology"]
        assert phonology["ipa"] is None, source
        assert phonology["status"] == "NOT_ESTABLISHED", source
        assert phonology["provisional_ipa"] == expected, source
        assert phonology["provisional_status"] == "PROVISIONAL_SEGMENTAL_ONLY"
        assert phonology["rule_ids"] == ["MEDIAL_YA_RA_VELAR_PALATALIZATION"]
        fusion = phonology["provisional_segments"][0]
        assert fusion["kind"] == "onset_fusion"
        assert fusion["source"] == sequence
        assert fusion["ipa"] == expected[:-1]
        assert fusion["evidence"] == ["ISHIDA2026"]


def test_velar_ya_ra_rule_does_not_generalize_to_codas_or_unlisted_sequences():
    for source in ("ကျိတ်", "ကှီ", "ပျွီ"):
        phonology = to_ipa(source)["syllables"][0]["phonology"]
        assert phonology["ipa"] is None
        assert phonology.get("rule_ids") != ["MEDIAL_YA_RA_VELAR_PALATALIZATION"]


def test_exact_ishida_sibilant_fusions_expose_provisional_onset_candidates_only():
    cases = (
        ("ရှီ", "U+101B U+103E"),
        ("ယှီ", "U+101A U+103E"),
        ("သျှီ", "U+101E U+103B U+103E"),
        ("လျှီ", "U+101C U+103B U+103E"),
    )
    for source, source_sequence in cases:
        syllable = to_ipa(source)["syllables"][0]
        phonology = syllable["phonology"]
        assert syllable["ipa"] is None
        assert phonology["status"] == "NOT_ESTABLISHED"
        assert phonology["provisional_ipa"] == "ʃi"
        assert phonology["provisional_status"] == "PROVISIONAL_SEGMENTAL_ONLY"
        fusion = phonology["provisional_segments"][0]
        assert fusion["kind"] == "onset_fusion"
        assert fusion["source"] == source_sequence
        assert fusion["ipa"] == "ʃ"
        assert fusion["status"] == "analysis_dependent"
        assert fusion["evidence"] == ["ISHIDA2026"]
        assert phonology["rule_ids"] == ["MEDIAL_HA_SIBILANT_FUSION"]
        assert "medial" in phonology["unresolved_features"]


def test_ha_sibilant_fusion_does_not_generalize_to_other_onsets_or_sequences():
    for source in ("ပှီ", "ရျှီ", "ရှွီ", "လျှင်", "မြွှ"):
        phonology = to_ipa(source)["syllables"][0]["phonology"]
        assert phonology["ipa"] is None
        assert phonology.get("rule_ids") != ["MEDIAL_HA_SIBILANT_FUSION"]


def test_medial_wa_open_glide_and_closed_inherent_vowel_are_separate_candidates():
    open_syllable = to_ipa("သွား")["syllables"][0]["phonology"]
    velar_open = to_ipa("ကွီ")["syllables"][0]["phonology"]
    assert velar_open["ipa"] is None
    assert velar_open["provisional_ipa"] == "kwi"
    assert velar_open["rule_ids"] == ["MEDIAL_WA_OPEN_W_GLIDE"]
    assert open_syllable["ipa"] is None
    assert open_syllable["status"] == "NOT_ESTABLISHED"
    assert open_syllable["provisional_ipa"] == "θwa"
    assert open_syllable["provisional_status"] == "PROVISIONAL_SEGMENTAL_ONLY"
    assert open_syllable["rule_ids"] == ["MEDIAL_WA_OPEN_W_GLIDE"]
    glide = next(item for item in open_syllable["provisional_segments"] if item["kind"] == "medial")
    assert glide["source"] == "medial_wa"
    assert glide["ipa"] == "w"
    assert glide["status"] == "analysis_dependent"
    assert glide["evidence"] == ["ISHIDA2026"]

    closed_syllable = to_ipa("နွမ်း")["syllables"][0]["phonology"]
    assert closed_syllable["ipa"] is None
    assert closed_syllable["status"] == "NOT_ESTABLISHED"
    assert closed_syllable["provisional_ipa"] == "nʊ"
    assert closed_syllable["provisional_status"] == "PROVISIONAL_SEGMENTAL_ONLY"
    assert closed_syllable["rule_ids"] == ["MEDIAL_WA_CLOSED_INHERENT_U"]
    assert "coda" in closed_syllable["unresolved_features"]
    vowel = next(item for item in closed_syllable["provisional_segments"] if item["kind"] == "vowel")
    assert vowel["source"] == "medial_wa"
    assert vowel["ipa"] == "ʊ"
    assert vowel["status"] == "analysis_dependent"
    assert vowel["evidence"] == ["ISHIDA2026"]


def test_medial_wa_does_not_guess_open_inherent_or_explicit_vowel_coda_contexts():
    for source in ("နွ", "နွာမ်", "ပွှီ"):
        phonology = to_ipa(source)["syllables"][0]["phonology"]
        assert phonology["ipa"] is None
        assert "provisional_ipa" not in phonology


def test_ha_creates_source_attested_voiceless_sonorant_and_approximant_onsets():
    cases = (
        ("မှီ", "m̥i", "U+1019 U+103E", "MEDIAL_HA_VOICELESS_SONORANT"),
        ("နှီ", "n̥i", "U+1014 U+103E", "MEDIAL_HA_VOICELESS_SONORANT"),
        ("ညှီ", "ɲ̥i", "U+100A U+103E", "MEDIAL_HA_VOICELESS_SONORANT"),
        ("ငှီ", "ŋ̊i", "U+1004 U+103E", "MEDIAL_HA_VOICELESS_SONORANT"),
        ("ဝှီ", "ʍi", "U+101D U+103E", "MEDIAL_HA_VOICELESS_APPROXIMANT"),
        ("လှီ", "ɬi", "U+101C U+103E", "MEDIAL_HA_VOICELESS_LATERAL"),
    )
    for source, expected, sequence, rule_id in cases:
        syllable = to_ipa(source)["syllables"][0]
        phonology = syllable["phonology"]
        assert syllable["ipa"] is None
        assert phonology["status"] == "NOT_ESTABLISHED"
        assert phonology["provisional_ipa"] == expected
        assert phonology["provisional_status"] == "PROVISIONAL_SEGMENTAL_ONLY"
        assert phonology["rule_ids"] == [rule_id]
        fusion = phonology["provisional_segments"][0]
        assert fusion["kind"] == "onset_fusion"
        assert fusion["source"] == sequence
        assert fusion["ipa"] == expected[:-1]
        assert fusion["status"] == "analysis_dependent"
        assert fusion["evidence"] == ["ISHIDA2026"]


def test_lateralized_ya_ha_sequence_is_not_promoted_in_closed_syllables():
    phonology = to_ipa("လျှင်")["syllables"][0]["phonology"]
    assert phonology["ipa"] is None
    assert "coda" in phonology["unresolved_features"]
    assert phonology.get("rule_ids") != ["MEDIAL_HA_SIBILANT_FUSION"]


def test_independent_vowels_receive_google_source_candidates_but_not_canonical_ipa():
    expected = {
        "ဣ": "ʔḭ",
        "ဤ": "ʔì",
        "ဥ": "ʔṵ",
        "ဦ": "ʔù",
        "ဧ": "ʔè",
        "ဩ": "ʔɔ́",
        "ဪ": "ʔɔ̀",
    }
    for source, candidate in expected.items():
        syllable = to_ipa(source)["syllables"][0]
        assert syllable["independent_vowel"]["character"] == source
        assert syllable["ipa"] is None
        assert syllable["phonology"]["status"] == "NOT_ESTABLISHED"
        assert syllable["phonology"]["provisional_ipa"] == candidate
        assert syllable["phonology"]["provisional_status"] == "PROVISIONAL_SEGMENTAL_ONLY"
        assert syllable["phonology"]["analysis_level"] == "phonemic_candidate"
        assert "profile_adjudication" in syllable["phonology"]["unresolved_features"]
        assert "independent_vowel_gold_validation" in syllable["phonology"]["unresolved_features"]
        assert syllable["phonology"]["rule_ids"]
