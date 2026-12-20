"""Deterministic, rule-based Burmese → IPA → Ukrainian research engine.

The canonical full-phonetic path remains conservative. Source-located
segmental candidates are adapted separately while tone, quantity, medials,
codas and other unresolved structure remain explicit.
"""
from __future__ import annotations

from typing import Any

from .ipa import ONSET_IPA, to_ipa
from .practical import transcribe_ipa, transcribe_ipa_candidate
from .unicode import is_myanmar


def _provisional_preview(syllables: list[dict[str, Any]]) -> dict[str, Any] | None:
    previews = []
    for item in syllables:
        phonology = item.get("phonology") or {}
        candidate_ipa = item.get("ipa") if item.get("phonetic_status") == "conservative_partial" else phonology.get("provisional_ipa")
        if candidate_ipa:
            rendered = transcribe_ipa(candidate_ipa)
            is_provisional = not bool(item.get("ipa"))
            candidate_parts = phonology.get("provisional_segments") or phonology.get("segments", [])
            has_phonological_sources = bool(candidate_parts) and all(
                part.get("source_locator")
                and any(source != "U18" for source in part.get("evidence", []))
                for part in candidate_parts
            )
            has_source_conflicts = any(part.get("conflicting_sources") for part in candidate_parts)
            previews.append({
                "source": item.get("raw", ""),
                "ipa": candidate_ipa,
                "ukrainian": rendered.get("text") or "???",
                "status": "PROVISIONAL_SEGMENTAL_ONLY",
                "position": "syllable",
                "rule_id": (phonology.get("rule_ids") or ["BURMESE-ANALYSIS-DEPENDENT-SEGMENTAL-PREVIEW-V1"])[0] if is_provisional else None,
                "source_locator": phonology.get("source_locator"),
                "profile_scope": phonology.get("profile_scope"),
                "analysis_level": phonology.get("analysis_level"),
                "unresolved_graphemes": [],
                "unresolved_features": list(dict.fromkeys(
                    (phonology.get("unresolved_features") or [])
                    + (["analysis_dependent_segmental_realization"] if is_provisional and not phonology.get("rule_ids") else [])
                )),
                "warnings": (["PROFILE_NOT_INDEPENDENTLY_ADJUDICATED"] if "profile_adjudication" in (phonology.get("unresolved_features") or []) else [])
                    + (["TONE_NOT_INFERRED"] if any(feature in (phonology.get("unresolved_features") or []) for feature in ("tone", "phonation", "quantity")) else [])
                    + (["SOURCE_REGISTRY_ANALYSIS_DEPENDENT"] if is_provisional else [])
                    + (["SOURCE_ANALYSIS_CONFLICT"] if has_source_conflicts else []),
                "confidence_tier": (
                    "B" if candidate_ipa and rendered.get("text") and has_phonological_sources
                    and not has_source_conflicts
                    and (is_provisional or item.get("phonetic_status") == "conservative_partial")
                    else "C" if candidate_ipa else "D"
                ),
                "evidence": list(dict.fromkeys(
                    source for part in (phonology.get("provisional_segments") or phonology.get("segments", []))
                    for source in part.get("evidence", [])
                )),
            })
            continue
        onset = item.get("onset", {}).get("character")
        raw = item.get("raw", "")
        # Do not strip context from a recognized syllable containing rime,
        # coda, medial, kinzi or conjunct structure. The onset-only preview is
        # limited to an isolated bare consonant token.
        hint = ONSET_IPA.get(onset) if len(raw) == 1 and raw == onset else None
        mapped = transcribe_ipa(hint) if hint else {"text": None}
        known = mapped.get("text") if mapped.get("text") is not None else ""
        unresolved = [ch for ch in raw if ch != onset] if hint else list(raw)
        previews.append({
            "source": raw,
            "ipa": hint,
            "ukrainian": known + "???",
            "status": "PROVISIONAL" if hint and known else "UNKNOWN",
            "position": "onset" if hint and known else None,
            "rule_id": "BURMESE-PREVIEW-ONSET-IPA-V1" if hint and known else None,
            "unresolved_graphemes": unresolved,
            "unresolved_features": ["inherent_vowel"] if hint and known else [],
            "warnings": ["ISOLATED_ONSET_ONLY", "INHERENT_VOWEL_NOT_INFERRED"] if hint and known else ["NO_REGISTERED_POSITIONAL_IPA_HINT"],
            "evidence": ["U18", "W16-3702"] if hint and known else [],
            "confidence_tier": "C" if hint and known else "D",
        })
    if not previews:
        return None
    has_hint = any(item.get("ipa") for item in previews)
    return {
        "status": "PROVISIONAL" if has_hint else "UNKNOWN",
        "ipa_preview": " ".join(item["ipa"] or "?" for item in previews) if has_hint else None,
        "ukrainian_preview": " ".join(item["ukrainian"] for item in previews),
        "syllables": previews,
        "warnings": ["LOW_CONFIDENCE", "TONE_NOT_INFERRED"],
    }


def _phonological_units(syllables: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Exclude mixed-script passthrough runs, matching the browser's Myanmar boundary."""
    return [
        item for item in syllables
        if any(is_myanmar(char) and not 0x1040 <= ord(char) <= 0x104F
               for char in item.get("raw", ""))
    ]


def _graphemic_layer_status(syllables: list[dict[str, Any]]) -> str:
    """Summarize orthographic analysis without borrowing phonological certainty."""
    units = _phonological_units(syllables)
    if not units:
        return "NOT_APPLICABLE"
    statuses = {item.get("status", "established") for item in units}
    if statuses & {"invalid", "unsupported_or_malformed"}:
        return "UNSUPPORTED"
    if statuses != {"established"}:
        return "PARTIAL"
    return "ESTABLISHED"


def _phonology_layer_status(syllables: list[dict[str, Any]]) -> str:
    """Report source-side phonological coverage separately from IPA/adaptation."""
    units = _phonological_units(syllables)
    if not units:
        return "NOT_APPLICABLE"
    analyses = [item.get("phonology") or {} for item in units]
    if all(item.get("status") == "SEGMENTAL_ONLY" and item.get("ipa") for item in analyses):
        return "SEGMENTAL_ONLY"
    if any(item.get("segments") or item.get("provisional_segments") for item in analyses):
        return "PARTIAL"
    return "NOT_ESTABLISHED"


def _typed_ipa_candidate(
    syllables: list[dict[str, Any]], raw_ipa: str, *, profile: str, engine_id: str,
) -> dict[str, Any]:
    """Build an inspectable segmental IPA envelope with source and prosodic gaps."""
    segments: list[dict[str, Any]] = []
    boundaries = [0]
    unresolved_features = ["tone", "phonation", "quantity", "profile_adjudication"]
    for syllable_index, syllable in enumerate(syllables):
        phonology = syllable.get("phonology") or {}
        for segment in phonology.get("segments", []):
            segments.append({**segment, "syllable_index": syllable_index})
        for feature in phonology.get("unresolved_features", []):
            if feature not in unresolved_features:
                unresolved_features.append(feature)
        boundaries.append(len(segments))
    source_ids = list(dict.fromkeys(
        source for segment in segments for source in segment.get("evidence", [])
    ))
    return {
        "kind": "IPA_CANDIDATE",
        "notation": "IPA",
        "provider": "PROJECT_RULES",
        "raw": raw_ipa,
        "status": "PARTIAL",
        "profile": profile,
        "prosody_status": "not_established",
        "phonetic_completeness": "SEGMENTAL_ONLY",
        "segments": segments,
        "syllable_boundaries": boundaries,
        "unresolved_features": unresolved_features,
        "provenance": {
            "engine": engine_id,
            "profile_id": profile,
            "source_ids": source_ids,
        },
    }


class RuleBasedBurmeseEngine:
    """Deterministic Myanmar-script phonology for the selected Yangon profile."""

    profile = "my-yangon-careful-citation-v1"
    engine_id = "burmese-deterministic-rules-v1"

    def analyze(self, text: str) -> dict[str, Any]:
        result = to_ipa(text)
        syllables = result.get("syllables", [])
        unresolved = [
            item.get("raw", "")
            for item in syllables
            if not item.get("ipa") or item.get("phonetic_status") != "conservative_partial"
        ]
        segmental_complete = bool(syllables) and not unresolved
        ipa_parts = [item["ipa"] for item in syllables] if segmental_complete else []
        ipa = " ".join(ipa_parts) if segmental_complete else None

        ipa_candidate = (
            _typed_ipa_candidate(syllables, ipa, profile=self.profile, engine_id=self.engine_id)
            if segmental_complete else None
        )
        practical_parts = (
            [
                transcribe_ipa_candidate(_typed_ipa_candidate(
                    [syllable], syllable["ipa"], profile=self.profile, engine_id=self.engine_id,
                ))
                for syllable in syllables
            ]
            if segmental_complete else []
        )
        practical_complete = bool(practical_parts) and all(
            part.get("text") is not None for part in practical_parts
        )
        practical_statuses = {part.get("status") for part in practical_parts}
        practical_status = (
            "not_established" if not practical_complete else
            "analysis_dependent" if "analysis_dependent" in practical_statuses else
            "proposed"
        )
        practical_text = (
            "".join(part["text"] for part in practical_parts)
            if practical_complete else None
        )
        preview = _provisional_preview(syllables)
        preview_tiers = [item.get("confidence_tier", "D") for item in (preview or {}).get("syllables", [])]
        confidence_tier = max(preview_tiers, key=lambda tier: {"A": 0, "B": 1, "C": 2, "D": 3}[tier]) if preview_tiers else "D"
        phonetic_statuses = {item.get("phonetic_status") for item in syllables}
        ipa_status = (
            "analysis_dependent" if segmental_complete or "analysis_dependent" in phonetic_statuses
            else "not_established"
        )
        return {
            "input": text,
            "normalized": result.get("normalized", text),
            "profile": self.profile,
            "engine": self.engine_id,
            "deterministic": True,
            "ipa": ipa,
            "ipa_status": ipa_status,
            "canonical_ipa": None,
            "ipa_candidate": ipa_candidate,
            "phonetic_completeness": "SEGMENTAL_ONLY" if segmental_complete else "INCOMPLETE",
            "prosody_status": "not_established",
            "profile_status": "PROFILE_SCOPED_NOT_INDEPENDENTLY_ADJUDICATED",
            "graphemic_status": _graphemic_layer_status(syllables),
            "phonology_status": _phonology_layer_status(syllables),
            "ukrainian": practical_text,
            "ukrainian_status": practical_status,
            "canonical_ukrainian": None,
            "ukrainian_candidate_status": "PROVISIONAL" if practical_complete else "NOT_ESTABLISHED",
            "ukrainian_syllables": [part.get("text") for part in practical_parts] if practical_complete else [],
            "ukrainian_segments": [
                segment for part in practical_parts for segment in part.get("segments", [])
            ],
            "ukrainian_prosody": [
                mark for part in practical_parts for mark in part.get("prosody", [])
            ],
            "provisional_ipa": preview["ipa_preview"] if preview and not segmental_complete else None,
            "provisional_ukrainian": preview["ukrainian_preview"] if preview and not segmental_complete else None,
            "fallback_status": preview["status"] if preview and not segmental_complete else None,
            "fallback_trace": preview["syllables"] if preview and not segmental_complete else [],
            "ipa_with_placeholders": result.get("ipa"),
            "status": "PROPOSED" if segmental_complete else (
                "NOT_ESTABLISHED" if not syllables else "PARTIAL"
            ),
            "confidence_tier": confidence_tier,
            "confidence_tier_explanation": "A = independently adjudicated profile-matched gold; B = every segment has an exact non-Unicode source locator, the Ukrainian IPA adapter succeeds, and no unresolved source conflict applies; C = experimental, conflicting or incomplete candidate; D = unsupported/no candidate. Tiers are categorical evidence labels, not probabilities or accuracy scores.",
            "syllables": syllables,
            "processing_steps": [
                "MYANMAR_UNICODE_NORMALIZATION",
                "BURMESE_ORTHOGRAPHIC_PARSER",
                "BURMESE_ONSET_MEDIAL_RIME_RULES",
                "CONSERVATIVE_IPA_WITHHOLDING",
                "PROSODY_AND_PROFILE_COMPLETENESS_GATE",
                "PROVISIONAL_SEGMENTAL_IPA_PREVIEW",
                "IPA_TO_UKRAINIAN_PRACTICAL_ADAPTER",
            ],
            "reason": (
                "The displayed IPA is a segmental-only candidate. Tone, phonation and quantity are not inferred; canonical full IPA remains withheld until the relevant prosodic dimensions are established for the selected profile."
                if segmental_complete else
                "Canonical IPA is withheld for unresolved structure. A separate segmental candidate is shown only where each segment has an exact source locator, no registered source conflict applies, and the IPA → Ukrainian adapter maps the complete candidate; tone, phonation, quantity, medial, kinzi and coda are not inferred."
            ),
            "external_backends_used": [],
        }


# Backward-compatible name: no model ensemble or provider injection remains.
HybridBurmeseEngine = RuleBasedBurmeseEngine


def create_hybrid_engine() -> RuleBasedBurmeseEngine:
    """Compatibility factory returning the deterministic rule engine only."""
    return RuleBasedBurmeseEngine()
