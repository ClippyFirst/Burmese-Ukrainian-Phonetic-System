from burmese_ukrainian.crosscheck import CrossCheckEngine, needs_crosscheck


class Engine:
    def __init__(self, result):
        self.result = result
        self.calls = 0

    def analyze(self, text):
        self.calls += 1
        return dict(self.result)


def test_confident_result_skips_verifier_and_preserves_canonical_fields():
    primary = Engine({"ipa": "mjəmà", "status": "ESTABLISHED", "ipa_status": "ESTABLISHED"})
    calls = []
    result = CrossCheckEngine(
        primary, lambda text: calls.append(text) or {},
        language="my", verifier_language="my", verifier_id="test-provider",
    ).analyze("မြန်မာ")
    assert calls == []
    assert result["crosscheck"]["status"] == "SKIPPED_CONFIDENT"
    assert result["ipa"] == "mjəmà"


def test_uncertain_result_runs_verifier_but_never_promotes_candidate():
    primary = Engine({"ipa": None, "ipa_status": "NOT_ESTABLISHED", "ukrainian": "???"})
    result = CrossCheckEngine(
        primary,
        lambda text: {"ipa": "mjəmà", "provenance": {"revision": "pinned-test"}},
        language="my", verifier_language="my", verifier_id="test-provider",
    ).analyze("မြန်မာ")
    assert result["crosscheck"]["status"] == "CANDIDATE_AVAILABLE"
    assert result["crosscheck"]["candidate"]["ipa_raw"] == "mjəmà"
    assert result["crosscheck"]["candidate"]["promotion"].startswith("WITHHELD")
    assert result["ipa"] is None
    assert result["ukrainian"] == "???"


def test_comparable_candidates_report_exact_agreement_without_promotion():
    primary = Engine({"ipa": "mjəmà", "ipa_status": "ESTABLISHED", "confidence_tier": "C"})
    result = CrossCheckEngine(
        primary, lambda text: {"ipa": "mjəmà", "provenance": {"revision": "pinned-test"}},
        language="my", verifier_language="my", verifier_id="test-provider",
    ).analyze("test")
    assert result["crosscheck"]["comparison"]["relation"] == "EXACT_AGREEMENT"
    assert result["ipa"] == "mjəmà"


def test_candidate_status_is_normalized_to_partial_provisional():
    primary = Engine({"ipa": None, "ipa_status": "NOT_ESTABLISHED"})
    result = CrossCheckEngine(
        primary, lambda text: {"ipa": "kʰa", "status": "candidate", "provenance": {"engine": "existing-my-provider"}},
        language="my", verifier_language="my", verifier_id="test-provider",
    ).analyze("test")
    assert result["crosscheck"]["status"] == "CANDIDATE_AVAILABLE"
    assert result["crosscheck"]["candidate"]["provider_status"] == "PARTIAL"


def test_verifier_rejects_unsupported_candidate_kind():
    primary = Engine({"ipa": None, "ipa_status": "NOT_ESTABLISHED"})
    result = CrossCheckEngine(
        primary, lambda text: {"ipa": "k", "kind": "MYANMAR_ROMANIZATION", "provenance": {"revision": "x"}},
        language="my", verifier_language="my", verifier_id="test-provider",
    ).analyze("မြန်မာ")
    assert result["crosscheck"]["status"] == "VERIFIER_FAILED"


def test_verifier_failure_does_not_erase_primary_result():
    primary = Engine({"ipa": None, "ipa_status": "NOT_ESTABLISHED"})
    result = CrossCheckEngine(
        primary, lambda text: {"ipa": "mjəmà"},
        language="my", verifier_language="my", verifier_id="test-provider",
    ).analyze("မြန်မာ")
    assert result["crosscheck"]["status"] == "VERIFIER_FAILED"
    assert result["ipa"] is None


def test_language_mismatch_is_rejected():
    import pytest
    with pytest.raises(ValueError, match="exactly match"):
        CrossCheckEngine(Engine({}), lambda _: {}, language="my", verifier_language="km", verifier_id="test-provider")


def test_explicit_uncertainty_markers_trigger_crosscheck():
    assert needs_crosscheck({"ipa": "kʰmae???"})
    assert needs_crosscheck({"ipa": "mjəmà", "confidence_tier": "C"})
    assert needs_crosscheck({"ipa": "mjəmà", "profile_status": "PROFILE_SCOPED_NOT_INDEPENDENTLY_ADJUDICATED"})
    assert not needs_crosscheck({"ipa": "mjəmà", "ipa_status": "ESTABLISHED"})


def test_evidence_tier_b_proposed_result_does_not_trigger_redundant_verifier():
    assert not needs_crosscheck({
        "ipa": "mjəmà", "status": "PROPOSED", "confidence_tier": "B"
    })


def test_evidence_tier_b_proposed_result_is_string_comparable():
    primary = Engine({
        "ipa": "mjəmà", "status": "PROPOSED", "ipa_status": "NOT_ESTABLISHED", "confidence_tier": "B"
    })
    result = CrossCheckEngine(
        primary, lambda text: {"ipa": "mjəmà", "provenance": {"revision": "pinned-test"}},
        language="my", verifier_language="my", verifier_id="test-provider",
    ).analyze("test")
    assert result["crosscheck"]["comparison"]["relation"] == "EXACT_AGREEMENT"

def test_unresolved_verifier_rejects_non_ipa_candidate_metadata():
    primary = Engine({"ipa": None, "ipa_status": "NOT_ESTABLISHED"})
    raw = {
        "status": "UNRESOLVED",
        "reason": "NO_UNIQUE_EXACT_ENGINE_CONSENSUS",
        "candidates": [{
            "provider": "romanizer",
            "ipa_raw": "kha",
            "notation": "MLCTS",
            "kind": "PHONETIC_BROAD",
            "provenance": {"revision": "pinned-test"},
        }],
        "provenance": {"engine": "test-consensus"},
    }
    result = CrossCheckEngine(
        primary, lambda _text: raw,
        language="my", verifier_language="my", verifier_id="test-consensus",
    ).analyze("test")
    assert result["crosscheck"]["status"] == "VERIFIER_FAILED"

def test_burmese_crosscheck_rejects_a_khmer_language_pair():
    import pytest
    with pytest.raises(ValueError, match="Burmese.*my"):
        CrossCheckEngine(
            Engine({}), lambda _text: {},
            language="km", verifier_language="km", verifier_id="test-provider",
        )
