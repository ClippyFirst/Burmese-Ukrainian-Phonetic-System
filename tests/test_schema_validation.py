"""Validate the declared JSON Schemas against executable contract examples."""
import csv
import json
from pathlib import Path

from jsonschema import Draft202012Validator

from burmese_ukrainian import parse_burmese
from burmese_ukrainian.rule_engine import RuleBasedBurmeseEngine


ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = ROOT / "schemas"


def _load_schema(name):
    schema = json.loads((SCHEMAS / name).read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    return schema


def test_syllable_schema_accepts_parser_records_and_malformed_statuses():
    schema = _load_schema("syllable.schema.json")
    validator = Draft202012Validator(schema)

    for text in ("ကေ", "ကြွေ", "ဣ", "က္", "𑛐"):
        parsed = parse_burmese(text)
        assert parsed["syllables"], text
        for syllable in parsed["syllables"]:
            errors = list(validator.iter_errors(syllable))
            assert not errors, (text, [error.message for error in errors])


def test_source_schema_is_valid_and_accepts_minimal_evidence_record():
    schema = _load_schema("source.schema.json")
    with (ROOT / "data" / "burmese" / "source_claims.csv").open(
        encoding="utf-8", newline=""
    ) as handle:
        claims = list(csv.DictReader(handle))

    claim = next(row for row in claims if row["status"] == "ESTABLISHED")
    record = {
        "claim_id": claim["claim_id"],
        "claim": claim["claim"],
        "source_id": claim["source_id"],
        "evidence_type": claim["evidence_type"],
        "scope": claim["scope"],
        "status": claim["status"],
    }
    Draft202012Validator(schema).validate(record)


def test_all_canonical_evidence_registries_validate_against_schemas():
    """Validate every source, claim and implemented rule, not one sample claim."""
    source_schema = _load_schema("source_record.schema.json")
    claim_schema = _load_schema("source.schema.json")
    rule_schema = _load_schema("phonological_rule.schema.json")

    def read_csv(name):
        with (ROOT / "data" / "burmese" / name).open(encoding="utf-8", newline="") as handle:
            return list(csv.DictReader(handle))

    sources = read_csv("sources.csv")
    claims = read_csv("source_claims.csv")
    rules = read_csv("phonological_rules.csv")

    assert sources and claims and rules
    for schema, rows, kind in (
        (source_schema, sources, "source"),
        (claim_schema, claims, "claim"),
        (rule_schema, rules, "rule"),
    ):
        validator = Draft202012Validator(schema)
        for index, row in enumerate(rows, start=2):
            errors = sorted(validator.iter_errors(row), key=lambda error: list(error.path))
            assert not errors, (kind, index, row, [error.message for error in errors])

    source_ids = [row["source_id"] for row in sources]
    claim_ids = [row["claim_id"] for row in claims]
    rule_ids = [row["rule_id"] for row in rules]
    assert len(source_ids) == len(set(source_ids)), "source IDs must be unique"
    assert len(claim_ids) == len(set(claim_ids)), "claim IDs must be unique"
    assert len(rule_ids) == len(set(rule_ids)), "rule IDs must be unique"

    sources_by_id = {row["source_id"]: row for row in sources}
    claims_by_id = {row["claim_id"]: row for row in claims}
    for claim in claims:
        assert claim["source_id"] in sources_by_id, claim["claim_id"]
    for rule in rules:
        assert rule["source_id"] in sources_by_id, rule["rule_id"]
        assert rule["claim_id"] in claims_by_id, rule["rule_id"]
        assert claims_by_id[rule["claim_id"]]["source_id"] == rule["source_id"], rule["rule_id"]


def test_phonology_corpus_rows_respect_evidence_and_gold_contract():
    schema = _load_schema("phonology_corpus.schema.json")
    validator = Draft202012Validator(schema)
    with (ROOT / "data" / "burmese" / "phonology_corpus.csv").open(
        encoding="utf-8", newline=""
    ) as handle:
        rows = list(csv.DictReader(handle))
    with (ROOT / "data" / "burmese" / "sources.csv").open(
        encoding="utf-8", newline=""
    ) as handle:
        source_ids = {row["source_id"] for row in csv.DictReader(handle)}

    assert rows
    seen = set()
    for index, row in enumerate(rows, start=2):
        errors = sorted(validator.iter_errors(row), key=lambda error: list(error.path))
        assert not errors, (index, row, [error.message for error in errors])
        assert row["case_id"] not in seen, row["case_id"]
        seen.add(row["case_id"])
        assert row["source_id"] in source_ids, row["case_id"]

        if row["evidence_status"] == "STRUCTURAL_ONLY":
            assert not row["expected_ipa"].strip(), row["case_id"]
            assert not row["expected_ukrainian"].strip(), row["case_id"]
            assert not row["reviewer"].strip(), row["case_id"]
        if row["evidence_status"] == "GOLD_VERIFIED":
            assert row["expected_ipa"].strip(), row["case_id"]
            assert row["ipa_convention"].strip(), row["case_id"]
            assert row["scope"].strip(), row["case_id"]
            assert row["analysis_level"].strip(), row["case_id"]
            assert row["reviewer"].strip(), row["case_id"]
            assert row["uncertainty_notes"].strip(), row["case_id"]
            assert "pending" not in row["source_locator"].lower(), row["case_id"]


def test_unicode_corpus_rows_have_exact_section_locators_without_claiming_gold():
    with (ROOT / "data" / "burmese" / "phonology_corpus.csv").open(
        encoding="utf-8", newline=""
    ) as handle:
        rows = list(csv.DictReader(handle))
    unicode_rows = [row for row in rows if row["source_id"] == "U18"]
    assert unicode_rows
    for row in unicode_rows:
        assert "pending" not in row["source_locator"].lower(), row["case_id"]
        assert "§16.3.1" in row["source_locator"], row["case_id"]
        assert row["evidence_status"] == "STRUCTURAL_ONLY", row["case_id"]
        assert not row["expected_ipa"].strip(), row["case_id"]
        assert not row["expected_ukrainian"].strip(), row["case_id"]



def test_analysis_layer_status_schema_validates_python_and_browser_contracts():
    schema = _load_schema("analysis-layer-status.schema.json")
    validator = Draft202012Validator(schema)
    engine = RuleBasedBurmeseEngine()

    for source in ("ကာ", "ကျာ", ""):
        result = engine.analyze(source)
        validator.validate({
            "runtime": "python",
            "graphemic_status": result["graphemic_status"],
            "phonology_status": result["phonology_status"],
            "ipa_status": result["ipa_status"],
            "ukrainian_status": result["ukrainian_status"],
        })

    # Browser status enums are intentionally uppercase; validate the same
    # independent dimensions without coercing them into Python's casing.
    validator.validate({
        "runtime": "browser",
        "graphemicStatus": "ESTABLISHED",
        "phonologyStatus": "SEGMENTAL_ONLY",
        "ipaStatus": "ANALYSIS_DEPENDENT",
        "ukrainianStatus": "PROVISIONAL",
    })

    # Runtime key casing is part of the contract, not an interchangeable alias.
    try:
        validator.validate({
            "runtime": "browser",
            "graphemic_status": "ESTABLISHED",
            "phonology_status": "SEGMENTAL_ONLY",
            "ipa_status": "ANALYSIS_DEPENDENT",
            "ukrainian_status": "PROVISIONAL",
        })
    except Exception as error:
        from jsonschema import ValidationError
        assert isinstance(error, ValidationError)
    else:
        raise AssertionError("browser schema must reject Python snake_case keys")
