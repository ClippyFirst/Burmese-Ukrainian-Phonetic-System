"""Source-scoped rime/prosody evidence; not a pronunciation generator or IPA gold."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "burmese"


def rows(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def test_rime_prosody_evidence_is_schema_shaped_linked_and_withheld():
    import jsonschema

    sources = {row["source_id"] for row in rows(DATA / "sources.csv")}
    claims = {row["claim_id"] for row in rows(DATA / "source_claims.csv")}
    evidence = rows(DATA / "rime_prosody_evidence.csv")
    schema = json.loads((ROOT / "schemas" / "rime_prosody_evidence.schema.json").read_text(encoding="utf-8"))

    assert len(evidence) == 24
    assert len({row["evidence_id"] for row in evidence}) == len(evidence)
    for row in evidence:
        jsonschema.validate(row, schema)
        assert row["source_id"] in sources
        assert row["claim_id"] in claims
        assert row["source_locator"].strip()
        assert row["profile_scope"].strip()
        assert row["implementation_consequence"].strip()
        assert row["runtime_status"] == "WITHHELD"


def test_green_rime_constraints_remain_source_scoped():
    evidence = {row["evidence_id"]: row for row in rows(DATA / "rime_prosody_evidence.csv")}
    diphthongs = evidence["GREEN-DIPHTHONG-CODA-001"]
    mid = evidence["GREEN-MID-VOWEL-OPEN-001"]
    epsilon = evidence["GREEN-EPSILON-OPEN-CHECKED-001"]
    nasal_tone = evidence["GREEN-NASAL-TONE-001"]

    assert "/ei ai ou au/" in diphthongs["vowel_class"]
    assert "/ʔ/ or /N/" in diphthongs["coda_class"]
    assert mid["syllable_type"] == "open"
    assert "/e o ɔ/" in mid["vowel_class"]
    assert epsilon["syllable_type"] == "open or checked"
    assert "never /N/" in epsilon["coda_class"]
    assert "checked absent" in nasal_tone["tone_class"]
    assert all(row["runtime_status"] == "WITHHELD" for row in (diphthongs, mid, epsilon, nasal_tone))


def test_mooney_vowel_alternation_is_not_encoded_as_tone_to_vowel_rule():
    evidence = {row["evidence_id"]: row for row in rows(DATA / "rime_prosody_evidence.csv")}
    alternation = evidence["MOONEY-CLOSED-VOWEL-ALTERNATION-001"]
    assert "tone-independent" in alternation["reported_realization"]
    assert "Do not implement a direct tone-to-vowel rule" in alternation["implementation_consequence"]
    assert alternation["runtime_status"] == "WITHHELD"


def test_mooney_citation_and_sentential_tone_cues_are_not_collapsed():
    evidence = {row["evidence_id"]: row for row in rows(DATA / "rime_prosody_evidence.csv")}
    isolated = evidence["MOONEY-ISOLATED-TONE-CUES-001"]
    sentential = evidence["MOONEY-SENTENTIAL-TONE-CUES-001"]
    assert "F0 did not distinguish all four" in isolated["reported_realization"]
    assert "duration distinctions are largely neutralized" in sentential["reported_realization"]
    assert isolated["source_locator"] != sentential["source_locator"]
    assert isolated["runtime_status"] == sentential["runtime_status"] == "WITHHELD"


def test_experimental_scope_and_phonation_observation_are_explicit():
    evidence = {row["evidence_id"]: row for row in rows(DATA / "rime_prosody_evidence.csv")}
    scope = evidence["MOONEY-EXPERIMENT-SCOPE-001"]
    phonation = evidence["MOONEY-NASAL-ORAL-PHONATION-001"]
    assert "One speaker" in scope["profile_scope"]
    assert "nasalized" in phonation["reported_realization"]
    assert "experimental sample only" in phonation["profile_scope"]
    assert scope["evidence_status"] == "methodological_scope"


def test_tufs_crosswalk_keeps_open_nasal_and_checked_notation_distinct():
    evidence = {row["evidence_id"]: row for row in rows(DATA / "rime_prosody_evidence.csv")}
    open_rime = evidence["TUFS-OPEN-RIME-CROSSWALK-001"]
    nasal = evidence["TUFS-NASAL-RIME-CROSSWALK-001"]
    checked = evidence["TUFS-CHECKED-RIME-CROSSWALK-001"]

    assert open_rime["evidence_status"] == "documentary_crosswalk"
    assert "MED 2019" in open_rime["reported_realization"]
    assert "/ɴ/" in nasal["coda_class"]
    assert "universal segmental [n]" in nasal["implementation_consequence"]
    assert "/ʔ/" in checked["coda_class"]
    assert "three-tone open/nasal system" in checked["reported_realization"]
    assert all(row["runtime_status"] == "WITHHELD" for row in (open_rime, nasal, checked))


def test_tone_cue_and_contextual_tone_evidence_stays_profile_scoped():
    evidence = {row["evidence_id"]: row for row in rows(DATA / "rime_prosody_evidence.csv")}
    gruber = evidence["GRUBER-FOUR-TONE-CUES-001"]
    tian = evidence["TIAN-INDUCED-CREAKY-TONE-001"]
    dellwo = evidence["DELLWO-STANDARD-SOUTHERN-TONE-CUES-001"]

    assert "no single cue" in gruber["reported_realization"]
    assert "one 40-year-old female speaker" in gruber["profile_scope"]
    assert "syntax" in tian["reported_realization"]
    assert "prosodic-word" in tian["reported_realization"]
    assert "standard Burmese" in dellwo["reported_realization"]
    assert "southern Burmese" in dellwo["reported_realization"]
    assert "10 standard and 10 southern" in dellwo["profile_scope"]
    assert all(row["runtime_status"] == "WITHHELD" for row in (gruber, tian, dellwo))



def test_mooney2021_yangon_rhyme_tone_and_phrase_context_is_source_scoped():
    sources = {row["source_id"] for row in rows(DATA / "sources.csv")}
    claims = {row["claim_id"] for row in rows(DATA / "source_claims.csv")}
    evidence = {row["evidence_id"]: row for row in rows(DATA / "rime_prosody_evidence.csv")}
    mooney = evidence["MOONEY21-YANGON-RHYME-PROSODY-001"]

    assert "MOONEY2021" in sources
    assert mooney["source_id"] == "MOONEY2021"
    assert mooney["claim_id"] in claims
    assert mooney["dimension"] == "tone_phonetics"
    assert "one female native speaker" in mooney["profile_scope"].lower()
    assert "Yangon" in mooney["profile_scope"]
    assert "CV" in mooney["environment"] and "CVN" in mooney["environment"] and "CVʔ" in mooney["environment"]
    assert all(term in mooney["environment"].replace("-", " ") for term in ("declarative", "contrastive focus", "polar question"))
    assert "around 102.3 ms" in mooney["reported_realization"]
    assert "F0 was not significant" in mooney["reported_realization"]
    assert "Pitch was significant in all three sentential contexts" in mooney["reported_realization"]
    assert mooney["runtime_status"] == "WITHHELD"
    assert "do not infer" in mooney["implementation_consequence"].lower()


def test_mdc_burmese_corpus_is_a_blocked_candidate_not_phonological_coverage():
    sources = {row["source_id"] for row in rows(DATA / "sources.csv")}
    claims = {row["claim_id"] for row in rows(DATA / "source_claims.csv")}
    evidence = {row["evidence_id"]: row for row in rows(DATA / "rime_prosody_evidence.csv")}
    candidate = evidence["MDC-BURMESE-SPEECH-COLLECTION-2026-001"]

    assert "MDC_BURMESE_2026" in sources
    assert candidate["source_id"] == "MDC_BURMESE_2026"
    assert candidate["claim_id"] in claims
    assert candidate["dimension"] == "dataset_candidate"
    assert candidate["evidence_status"] == "dataset_metadata"
    assert candidate["runtime_status"] == "WITHHELD"
    assert "not annotated" in candidate["vowel_class"]
    assert "not annotated" in candidate["coda_class"]
    assert "Do not populate" in candidate["implementation_consequence"]


def test_duan2025_eight_tone_analysis_remains_separate_and_mixed_regional():
    sources = {row["source_id"] for row in rows(DATA / "sources.csv")}
    claims = {row["claim_id"] for row in rows(DATA / "source_claims.csv")}
    evidence = {row["evidence_id"]: row for row in rows(DATA / "rime_prosody_evidence.csv")}
    row = evidence["DUAN2025-DOUBLE-REGISTER-001"]

    assert "DUAN2025" in sources
    assert row["source_id"] == "DUAN2025"
    assert row["claim_id"] in claims
    assert "four modal-voiced" in row["reported_realization"]
    assert "four breathy-voiced" in row["reported_realization"]
    assert "two Yangon, two Taunggyi, one Mandalay" in row["profile_scope"]
    assert "694 valid word tokens" in row["profile_scope"]
    assert row["runtime_status"] == "WITHHELD"
    assert "not project consensus" in row["notes"]


def test_mdc_burmese_candidate_records_dla_restrictions_without_claiming_access():
    claims = {row["claim_id"] for row in rows(DATA / "source_claims.csv")}
    evidence = {row["evidence_id"]: row for row in rows(DATA / "rime_prosody_evidence.csv")}
    candidate = evidence["MDC-BURMESE-SPEECH-COLLECTION-2026-001"]
    assert "CLM-MDC-BURMESE-LICENSE-001" in claims
    assert "MDC DLA-1.0" in candidate["notes"]
    assert "do not disclose or redistribute licensed data" in candidate["notes"]
    assert "re-hosting" in candidate["notes"]
    assert candidate["runtime_status"] == "WITHHELD"


def test_mdc_burmese_candidate_has_corpus_scale_but_no_phonetic_factor_labels():
    evidence = {row["evidence_id"]: row for row in rows(DATA / "rime_prosody_evidence.csv")}
    candidate = evidence["MDC-BURMESE-SPEECH-COLLECTION-2026-001"]
    assert "41 hours" in candidate["reported_realization"]
    assert "7.21 GB" in candidate["reported_realization"]
    assert "manually verified transcripts" in candidate["reported_realization"]
    assert "speaker count" in candidate["profile_scope"]
    assert candidate["tone_class"] == "not annotated"
    assert candidate["runtime_status"] == "WITHHELD"


def test_gruber_feizollahi_2006_vowel_register_acoustics_remains_abstract_scoped():
    sources = {row["source_id"] for row in rows(DATA / "sources.csv")}
    claims = {row["claim_id"] for row in rows(DATA / "source_claims.csv")}
    evidence = {row["evidence_id"]: row for row in rows(DATA / "rime_prosody_evidence.csv")}
    row = evidence["GRUBER-FEIZOLLAHI2006-VOWEL-REGISTER-CUES-001"]

    assert "GRUBER_FEIZOLLAHI2006" in sources
    assert row["source_id"] == "GRUBER_FEIZOLLAHI2006"
    assert row["claim_id"] in claims
    assert row["dimension"] == "tone_phonetics"
    assert "five vowel qualities" in row["environment"]
    assert "source-described registers" in row["environment"]
    assert "Four speakers" in row["reported_realization"]
    assert "did not differ significantly" in row["reported_realization"]
    assert "abstract only" in row["source_locator"]
    assert "dialect/region" in row["profile_scope"]
    assert row["runtime_status"] == "WITHHELD"
    assert "Do not derive a register classifier" in row["implementation_consequence"]
