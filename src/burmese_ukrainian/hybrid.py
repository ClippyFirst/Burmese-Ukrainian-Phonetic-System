"""Research hybrid wrapper for Burmese IPA candidates.

The deterministic rule engine remains the source of project IPA candidates.
Canonical full IPA remains withheld without prosody/profile adjudication.
Google WFST, myG2P and optional external G2P outputs are preserved as candidates,
never voted or promoted.
"""
from __future__ import annotations
from typing import Any, Callable
import unicodedata
from .rule_engine import RuleBasedBurmeseEngine

Provider = Callable[[str], str | dict[str, Any]]

PROVIDER_PRIORITY = {
    "myg2p-ipa": 10,
    "myg2p": 10,
    "google-wfst": 20,
    "google_wfst": 20,
    "epitran": 40,
    "crf": 60,
    "goruut": 90,
}
DEFAULT_PROVIDER_PRIORITY = 50

# Aliases from the same underlying source are one family, not independent votes.
PROVIDER_FAMILY = {
    "myg2p-ipa": "myg2p",
    "myg2p": "myg2p",
    "crf": "myg2p",
    "google-wfst": "google-wfst",
    "google_wfst": "google-wfst",
    "epitran": "epitran",
    "goruut": "goruut",
}


def normalize_ipa_transport(value: str) -> str:
    value = value.strip()
    if value.startswith("/") and value.endswith("/") and len(value) > 1:
        value = value[1:-1]
    elif value.startswith("[") and value.endswith("]") and len(value) > 1:
        value = value[1:-1]
    return " ".join(value.split())

def _candidate(provider_id: str, raw: Any) -> dict[str, Any] | None:
    if isinstance(raw, str):
        ipa, status, provenance = raw, "candidate", {}
    elif isinstance(raw, dict):
        ipa, status, provenance = raw.get("ipa"), raw.get("status", "candidate"), raw.get("provenance", {})
    else:
        return None
    if status in {"error", "unsupported", "not_established", "analysis_dependent"}:
        return None
    if not isinstance(ipa, str) or not normalize_ipa_transport(ipa) or "?" in ipa:
        return None
    return {"provider": provider_id, "priority": PROVIDER_PRIORITY.get(provider_id, DEFAULT_PROVIDER_PRIORITY), "ipa_raw": ipa,
            "ipa_transport_normalized": normalize_ipa_transport(ipa),
            "status": status, "provenance": provenance if isinstance(provenance, dict) else {},
            "promotion": "WITHHELD_PENDING_INDEPENDENT_PROFILE_MATCHED_ADJUDICATION"}

class HybridBurmeseEngine:
    """Run conservative internal rules and optional external Burmese G2P sources."""
    def __init__(self, providers: dict[str, Provider] | None = None,
                 rule_engine: RuleBasedBurmeseEngine | None = None):
        self.providers = dict(providers or {})
        self.rule_engine = rule_engine or RuleBasedBurmeseEngine()

    def analyze(self, text: str) -> dict[str, Any]:
        result = dict(self.rule_engine.analyze(text))
        candidates, failures = [], []
        normalized = result.get("normalized", text)
        ordered_providers = sorted(self.providers.items(), key=lambda item: (PROVIDER_PRIORITY.get(item[0], DEFAULT_PROVIDER_PRIORITY), item[0]))
        for provider_id, provider in ordered_providers:
            try:
                item = _candidate(provider_id, provider(normalized))
                if item is None:
                    failures.append({"provider": provider_id, "reason": "NO_TYPED_COMPLETE_IPA"})
                else:
                    candidates.append(item)
            except Exception as exc:
                failures.append({"provider": provider_id, "reason": type(exc).__name__})
        result.update({
            "hybrid_engine": "burmese-evidence-gated-hybrid-v1",
            "external_candidates": candidates, "backend_failures": failures,
            "external_candidate_count": len(candidates),
            "external_backends_used": [provider_id for provider_id, _ in ordered_providers],
            "provider_priority_policy": "lower_number_runs_first_and_orders_candidates; priorities_are_research_triage_only_not_accuracy_or_promotion; unknown_providers_use_default_priority_50",
            "selection_policy": "internal_project_ipa_candidate_is_preserved_with_completeness_status; external_candidates_are_diagnostic_only; canonical_ipa_remains_withheld_without_profile_matched_prosody_adjudication; no_voting_or_promotion",
        })
        return result

def make_consensus_backend(
    providers: dict[str, Provider],
    *,
    min_agreement: int = 2,
    provider_families: dict[str, str] | None = None,
    rule_engine: RuleBasedBurmeseEngine | None = None,
) -> Provider:
    """Build a conservative Burmese second-opinion provider.

    A provisional IPA candidate is returned only when at least min_agreement
    distinct engine families produce the same NFC-normalized IPA string.
    Aliases backed by the same source (for example myG2P dictionary and CRF)
    count as one family. A tie, disagreement or insufficient provenance abstains.
    This is exact-string corroboration, not independent gold or accuracy evidence.
    """
    if isinstance(min_agreement, bool) or not isinstance(min_agreement, int) or min_agreement < 2:
        raise ValueError("min_agreement must be an integer of at least 2")
    family_overrides = dict(provider_families or {})
    if any(not key.strip() or not value.strip() for key, value in family_overrides.items()):
        raise ValueError("provider family names must be non-empty")
    engine = HybridBurmeseEngine(providers=providers, rule_engine=rule_engine)

    def run(text: str) -> dict[str, Any]:
        report = engine.analyze(text)
        candidates = []
        ignored = []
        for item in report["external_candidates"]:
            provenance = item.get("provenance")
            if not isinstance(provenance, dict) or not provenance:
                ignored.append({"provider": item["provider"], "reason": "MISSING_PROVENANCE"})
                continue
            normalized = unicodedata.normalize(
                "NFC", normalize_ipa_transport(item["ipa_raw"])
            )
            if not normalized:
                ignored.append({"provider": item["provider"], "reason": "EMPTY_NORMALIZED_IPA"})
                continue
            family = family_overrides.get(
                item["provider"], PROVIDER_FAMILY.get(item["provider"], item["provider"])
            )
            candidates.append({
                "provider": item["provider"],
                "family": family,
                "notation": "IPA",
                "kind": "PHONETIC_BROAD",
                "status": "PARTIAL",
                "ipa_raw": item["ipa_raw"],
                "ipa_normalized": normalized,
                "provenance": provenance,
            })

        family_ipa_values: dict[str, set[str]] = {}
        for item in candidates:
            family_ipa_values.setdefault(item["family"], set()).add(item["ipa_normalized"])
        conflicted_families = {
            family: sorted(values)
            for family, values in family_ipa_values.items()
            if len(values) > 1
        }
        eligible_candidates = [
            item for item in candidates
            if item["family"] not in conflicted_families
        ]

        groups: dict[str, dict[str, dict[str, Any]]] = {}
        for item in eligible_candidates:
            groups.setdefault(item["ipa_normalized"], {}).setdefault(item["family"], item)

        summaries = [
            {
                "ipa": ipa,
                "families": list(members),
                "members": list(members.values()),
                "agreement_count": len(members),
            }
            for ipa, members in groups.items()
        ]
        eligible = [group for group in summaries if group["agreement_count"] >= min_agreement]
        top_count = max((group["agreement_count"] for group in eligible), default=0)
        winners = [group for group in eligible if group["agreement_count"] == top_count]

        provenance = {
            "engine": "burmese-mekongphon-hybrid-v1",
            "policy": "unique_exact_NFC_IPA_consensus_across_distinct_engine_families",
            "minimum_distinct_families": min_agreement,
            "agreement_count": top_count if len(winners) == 1 else 0,
            "providers": [item["provider"] for item in winners[0]["members"]] if len(winners) == 1 else [],
            "provider_families": [item["family"] for item in winners[0]["members"]] if len(winners) == 1 else [],
            "provider_provenance": {
                item["provider"]: item["provenance"] for item in candidates
            },
            "conflicted_provider_families": conflicted_families,
            "excluded_conflicted_candidates": [
                item for item in candidates if item["family"] in conflicted_families
            ],
            "ignored_candidates": ignored,
            "backend_failures": report["backend_failures"],
            "independent_gold_count": 0,
            "accuracy": None,
        }

        if len(winners) != 1:
            return {
                "status": "UNRESOLVED",
                "reason": "NO_UNIQUE_EXACT_ENGINE_CONSENSUS",
                "candidates": candidates,
                "provenance": provenance,
            }

        winner = winners[0]
        dissent = [
            item for item in candidates
            if item["family"] in conflicted_families
            or item["ipa_normalized"] != winner["ipa"]
        ]
        provenance["dissenting_candidates"] = dissent
        return {
            "ipa": winner["ipa"],
            "kind": "PHONETIC_BROAD",
            "status": "PARTIAL",
            "profile": "UNVERIFIED",
            "profile_match": "UNVERIFIED",
            "uncertainty": [
                "not independently adjudicated",
                "profile equivalence not established",
                "exact normalized IPA string agreement only",
                "phonological completeness and Ukrainian adaptation not inferred",
            ],
            "provenance": provenance,
        }

    return run


def make_google_wfst_backend(binary: str, fst: str, phoneme_symbols: str) -> Provider:
    """Run pinned Google Thrax FST and validate its echoed input."""
    import subprocess
    from pathlib import Path
    revision = "a90601024f07ab7e96c911243324e0adeb16da96"
    def run(text: str) -> dict[str, Any]:
        paths = [Path(binary), Path(fst), Path(phoneme_symbols)]
        if not all(path.is_file() for path in paths):
            raise FileNotFoundError("Google WFST binary/FST/symbol-table artifact missing")
        command = [str(paths[0].resolve()), f"--fst={paths[1].resolve()}",
                   f"--phoneme_syms={paths[2].resolve()}"]
        completed = subprocess.run(command, input=text + "\n", text=True, capture_output=True, check=True)
        lines = completed.stdout.splitlines()
        if len(lines) != 1 or "\t" not in lines[0]:
            raise ValueError("Google WFST must return one echoed-input/IPA TSV line")
        echoed, ipa = lines[0].split("\t", 1)
        if echoed != text:
            raise ValueError("Google WFST echoed input mismatch")
        return {"ipa": ipa, "status": "candidate" if ipa.strip() else "unsupported",
                "provenance": {"engine": "google/language-resources Burmese Thrax/OpenFst",
                               "revision": revision}}
    return run

def make_myg2p_dictionary_backend(dictionary_path: str) -> Provider:
    """Exact lookup of myG2P v2.0 fifth IPA field; never reads MLCTS."""
    import csv
    from pathlib import Path
    path = Path(dictionary_path)
    dictionary: dict[str, list[str]] | None = None
    def run(text: str) -> dict[str, Any]:
        nonlocal dictionary
        if dictionary is None:
            dictionary = {}
            with path.open(encoding="utf-8", newline="") as stream:
                for row in csv.reader(stream, delimiter="\t"):
                    if len(row) >= 5 and row[1] and row[4].strip():
                        dictionary.setdefault(row[1], []).append(row[4].strip())
        values = sorted(set(dictionary.get(text, [])))
        if len(values) == 1:
            return {"ipa": values[0], "status": "candidate",
                    "provenance": {"engine": "myG2P v2.0", "lookup": "exact_orthography",
                                   "ipa_column": 5, "license": "CC BY-NC-SA 4.0"}}
        return {"ipa": "", "status": "analysis_dependent" if values else "unsupported",
                "provenance": {"engine": "myG2P v2.0", "ambiguous_values": values}}
    return run

def make_epitran_backend(*, tones: bool = True) -> Provider:
    """Optional Epitran comparator for mya-Mymr; output remains unvalidated."""
    def run(text: str) -> dict[str, Any]:
        try:
            import epitran
            from importlib.metadata import version
        except ImportError as exc:
            raise RuntimeError("Install optional Epitran to use this comparator") from exc
        ipa = epitran.Epitran("mya-Mymr", tones=tones).transliterate(text)
        return {"ipa": ipa, "status": "candidate" if ipa else "unsupported",
                "provenance": {"engine": "Epitran", "version": version("epitran"),
                               "profile_match": "NOT_ESTABLISHED", "tones_requested": tones}}
    return run

def make_command_backend(command: list[str], *, engine_id: str, revision: str) -> Provider:
    """Adapter for pinned Goruut or other command-line G2P candidates."""
    import subprocess
    def run(text: str) -> dict[str, Any]:
        completed = subprocess.run(command, input=text + "\n", text=True, capture_output=True, check=True)
        ipa = completed.stdout.strip()
        return {"ipa": ipa, "status": "candidate" if ipa else "unsupported",
                "provenance": {"engine": engine_id, "revision": revision, "stderr": completed.stderr}}
    return run


def create_hybrid_engine(providers: dict[str, Provider] | None = None) -> HybridBurmeseEngine:
    return HybridBurmeseEngine(providers=providers)
