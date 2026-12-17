"""Burmese MekongPhon-style cross-engine consensus tests."""
from burmese_ukrainian.crosscheck import CrossCheckEngine
import burmese_ukrainian.hybrid as hybrid


class PrimaryEngine:
    def analyze(self, text):
        return {
            "input": text,
            "normalized": text,
            "ipa": None,
            "canonical_ipa": None,
            "ipa_status": "NOT_ESTABLISHED",
            "phonology_status": "NOT_ESTABLISHED",
            "prosody_status": "NOT_ESTABLISHED",
            "profile_status": "PROFILE_SCOPED_NOT_INDEPENDENTLY_ADJUDICATED",
            "ukrainian": "???",
            "confidence_tier": "D",
        }


def provider(ipa, engine):
    return lambda _text: {
        "ipa": ipa,
        "status": "candidate",
        "provenance": {"engine": engine, "revision": "pinned-test"},
    }


def test_two_distinct_engine_families_produce_a_provisional_consensus():
    verify = hybrid.make_consensus_backend({
        "google-wfst": provider(" /kʰa/ ", "google-wfst"),
        "epitran": provider("kʰa", "epitran"),
    })
    result = verify("ခ")

    assert result["status"] == "PARTIAL"
    assert result["ipa"] == "kʰa"
    assert result["kind"] == "PHONETIC_BROAD"
    assert result["provenance"]["engine"] == "burmese-mekongphon-hybrid-v1"
    assert result["provenance"]["agreement_count"] == 2
    assert set(result["provenance"]["providers"]) == {"google-wfst", "epitran"}
    assert "not independently adjudicated" in result["uncertainty"]


def test_myg2p_dictionary_and_crf_aliases_do_not_count_as_distinct_families():
    verify = hybrid.make_consensus_backend({
        "myg2p": provider("kʰa", "myG2P dictionary"),
        "crf": provider("kʰa", "myG2P CRF"),
    })
    result = verify("ခ")

    assert result["status"] == "UNRESOLVED"
    assert result["reason"] == "NO_UNIQUE_EXACT_ENGINE_CONSENSUS"
    assert len(result["candidates"]) == 2


def test_disagreement_abstains_and_preserves_all_candidates():
    verify = hybrid.make_consensus_backend({
        "google-wfst": provider("kʰa", "google-wfst"),
        "epitran": provider("kʰɑ", "epitran"),
    })
    result = verify("ခ")

    assert result["status"] == "UNRESOLVED"
    assert result["reason"] == "NO_UNIQUE_EXACT_ENGINE_CONSENSUS"
    assert {item["ipa_raw"] for item in result["candidates"]} == {"kʰa", "kʰɑ"}


def test_crosscheck_engine_surfaces_hybrid_abstention_without_erasing_primary():
    raw = {
        "status": "UNRESOLVED",
        "reason": "NO_UNIQUE_EXACT_ENGINE_CONSENSUS",
        "candidates": [{
            "provider": "google-wfst",
            "notation": "IPA",
            "kind": "PHONETIC_BROAD",
            "status": "PARTIAL",
            "ipa_raw": "kʰa",
            "provenance": {"revision": "pinned-test"},
        }],
        "provenance": {"engine": "burmese-mekongphon-hybrid-v1"},
    }
    result = CrossCheckEngine(
        PrimaryEngine(), lambda _text: raw,
        language="my", verifier_language="my",
        verifier_id="mekongphon-burmese-hybrid-v1",
    ).analyze("ခ")

    assert result["crosscheck"]["status"] == "UNRESOLVED"
    assert result["crosscheck"]["candidates"] == raw["candidates"]
    assert result["crosscheck"]["canonical_unchanged"] is True
    assert result["ipa"] is None
    assert result["ukrainian"] == "???"

def test_conflicting_aliases_within_one_family_cannot_create_consensus():
    verify = hybrid.make_consensus_backend({
        "myg2p": provider("kʰa", "myG2P dictionary"),
        "crf": provider("kʰɑ", "myG2P CRF"),
        "google-wfst": provider("kʰa", "google-wfst"),
    })
    result = verify("ခ")

    assert result["status"] == "UNRESOLVED"
    assert result["reason"] == "NO_UNIQUE_EXACT_ENGINE_CONSENSUS"
    assert result["provenance"]["conflicted_provider_families"] == {
        "myg2p": ["kʰa", "kʰɑ"]
    }

def test_unresolved_candidates_retain_typed_ipa_metadata():
    verify = hybrid.make_consensus_backend({
        "google-wfst": provider("kʰa", "google-wfst"),
        "epitran": provider("kʰɑ", "epitran"),
    })
    result = verify("ခ")

    assert result["status"] == "UNRESOLVED"
    assert all(item["notation"] == "IPA" for item in result["candidates"])
    assert all(item["kind"] == "PHONETIC_BROAD" for item in result["candidates"])
    assert all(item["status"] == "PARTIAL" for item in result["candidates"])
