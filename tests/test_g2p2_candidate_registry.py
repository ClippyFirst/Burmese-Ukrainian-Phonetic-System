"""Keep the g2p2 Burmese lead evidence-gated until model lineage is verified."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "burmese"


def read_rows(name, key):
    with (DATA / name).open(encoding="utf-8", newline="") as stream:
        return {row[key]: row for row in csv.DictReader(stream)}


def test_g2p2_myanmar_is_registered_as_unverified_not_independent_gold():
    source = read_rows("sources.csv", "source_id")["G2P2_MY_2026"]
    scope = source["scope"]
    assert "g2p2 0.3.0" in scope
    assert "my extra" in scope
    assert "WikiPron/Epitran/LLM" in scope
    assert "MIT OR Apache-2.0" in scope
    assert "8482e8535e2ae2cf3f6f93fa010a8917bca78cc6" in scope
    assert "g2p2-group-sea 0.3.0 wheel has no PyPI provenance" in scope
    assert "per-language model lineage is not established" in scope
    assert "not downloaded, executed, redistributed or integrated" in scope

    claims = read_rows("source_claims.csv", "claim_id")
    documented = claims["CLM-G2P2-MY-001"]
    assert documented["source_id"] == "G2P2_MY_2026"
    assert documented["status"] == "DOCUMENTARY"
    assert "my extra" in documented["claim"]

    independence = claims["CLM-G2P2-MY-INDEPENDENCE-001"]
    assert independence["source_id"] == "G2P2_MY_2026"
    assert independence["status"] == "UNCERTAIN"
    assert "independence from Epitran" in independence["claim"]
