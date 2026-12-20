"""Epitone is a raw-output comparator, never an IPA gold source."""
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "benchmark_epitone.py"
_benchmark = runpy.run_path(str(SCRIPT))
build_report = _benchmark["build_report"]
capture_outputs = _benchmark["capture_outputs"]


def _output(raw="kə˨˩"):
    import unicodedata
    return {
        "status": "OK",
        "raw_output": raw,
        "nfd": unicodedata.normalize("NFD", raw),
        "nfc": unicodedata.normalize("NFC", raw),
        "tokens": ["k", "ə", "˨˩"],
        "error_type": None,
        "unconverted_myanmar": [],
        "tokens_scope": "SYLLABLE_PHONE_TOKENS_NO_TEXT_SPANS",
    }


def test_report_preserves_raw_and_both_unicode_normalizations():
    raw = "kạ̃˧"
    report = build_report(
        ["ကံ"], [_output(raw)], engine_version="0.1.0",
        fixture_sha256="a" * 64, harness_sha256="b" * 64,
    )
    record = report["records"][0]
    assert record["raw_output"] == raw
    assert record["nfd"] == "kạ̃˧"
    assert record["nfc"] == "kạ̃˧"


def test_report_flags_residual_myanmar_letters_or_marks_without_losing_raw_output():
    partial = _output("kɔ˨˩်")
    partial["status"] = "PARTIAL"
    partial["unconverted_myanmar"] = ["U+103A"]
    report = build_report(
        ["ကော်"], [partial], engine_version="0.1.0",
        fixture_sha256="a" * 64, harness_sha256="b" * 64,
    )
    record = report["records"][0]
    assert record["raw_output"] == "kɔ˨˩်"
    assert record["status"] == "PARTIAL"
    assert record["unconverted_myanmar"] == ["U+103A"]
    assert report["partial_output_count"] == 1


def test_capture_outputs_marks_unconsumed_asat_as_partial_and_preserves_punctuation():
    class FakeEpitone:
        def transliterate(self, text):
            return "ke˨˩၊ kɔ˨˩်။"

        def transliterate_tokenized(self, text):
            return ["k", "e", "˨˩", "k", "ɔ", "˨˩"]

    record = capture_outputs(["ကေ၊ ကော်။"], FakeEpitone())[0]
    assert record["status"] == "PARTIAL"
    assert record["raw_output"] == "ke˨˩၊ kɔ˨˩်။"
    assert record["unconverted_myanmar"] == ["U+103A"]
    assert record["tokens_scope"] == "SYLLABLE_PHONE_TOKENS_NO_TEXT_SPANS"


def test_report_keeps_provider_errors_as_records():
    failed = {
        "status": "ERROR", "raw_output": None, "nfd": None, "nfc": None,
        "tokens": None, "error_type": "ValueError",
        "unconverted_myanmar": [], "tokens_scope": "SYLLABLE_PHONE_TOKENS_NO_TEXT_SPANS",
    }
    report = build_report(
        ["ကေ၊ ကော်။"], [failed], engine_version="0.1.0",
        fixture_sha256="a" * 64, harness_sha256="b" * 64,
    )
    assert report["records"][0]["status"] == "ERROR"
    assert report["records"][0]["error_type"] == "ValueError"


def test_report_never_scores_structural_probes_as_gold():
    report = build_report(
        ["ကေ", "ကော်"], [_output(), _output()], engine_version="0.1.0",
        fixture_sha256="a" * 64, harness_sha256="b" * 64,
    )
    assert report["returned_output_count"] == 2
    assert report["eligible_verified_gold_count"] == 0
    assert report["exact_match_count"] is None
    assert report["exact_match_accuracy"] is None
    assert report["accuracy_status"] == "NOT_ASSESSED_NO_INDEPENDENT_GOLD"


def test_report_binds_engine_and_inputs_to_provenance():
    report = build_report(
        ["ကေ"], [_output()], engine_version="0.1.0",
        fixture_sha256="a" * 64, harness_sha256="b" * 64,
    )
    provenance = report["provenance"]
    assert provenance["engine"] == "epitone"
    assert provenance["engine_version"] == "0.1.0"
    assert provenance["fixture_sha256"] == "a" * 64
    assert provenance["harness_sha256"] == "b" * 64
    assert provenance["wheel_sha256"] == (
        "371f5633855664173b4349cf2495318827a6883769645b25a49d1c1ea656b965"
    )


def test_report_rejects_mismatched_input_and_output_counts():
    import pytest
    with pytest.raises(ValueError, match="one output per input"):
        build_report(
            ["ကေ"], [], engine_version="0.1.0",
            fixture_sha256="a" * 64, harness_sha256="b" * 64,
        )
