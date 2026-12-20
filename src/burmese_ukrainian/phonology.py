"""Registry-driven Burmese phonology stage.

The CSV files under data/burmese are the canonical source for source-side
segmental correspondences. This module deliberately does not infer medial,
coda, vowel-combination, tone, phonation or quantity realizations that the
selected profile has not established.
"""
from __future__ import annotations

import csv
import sysconfig
from functools import lru_cache
from pathlib import Path
from typing import Any


_DEFAULT_DATA_DIR = Path(__file__).resolve().parents[2] / "data" / "burmese"
_PROSODIC_GAPS = ("tone", "phonation", "quantity", "profile_adjudication")


def _read_registry(path: Path, key: str, required: set[str]) -> dict[str, dict[str, Any]]:
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        fields = set(reader.fieldnames or ())
        missing = required - fields
        if missing:
            raise ValueError(f"{path.name} is missing required columns: {sorted(missing)}")
        records: dict[str, dict[str, Any]] = {}
        for line, row in enumerate(reader, start=2):
            identifier = (row.get(key) or "").strip()
            if not identifier:
                raise ValueError(f"{path.name}:{line} has an empty {key}")
            if identifier in records:
                raise ValueError(f"{path.name}:{line} duplicates {key}={identifier!r}")
            record = dict(row)
            record["evidence"] = [
                item.strip() for item in (row.get("evidence") or "").split(";") if item.strip()
            ]
            records[identifier] = record
    return records


@lru_cache(maxsize=4)
def _load_cached(data_dir: str) -> dict[str, dict[str, dict[str, Any]]]:
    root = Path(data_dir)
    return {
        "onsets": _read_registry(
            root / "ipa_onsets.csv", "character", {"character", "ipa", "status", "evidence"}
        ),
        "vowels": _read_registry(
            root / "ipa_vowels.csv", "id", {"id", "ipa", "status", "evidence"}
        ),
        "independent_vowels": _read_registry(
            root / "ipa_independent_vowels.csv", "character",
            {"character", "ipa", "ipa_tokens", "status", "evidence"}
        ),
    }


def _default_data_dir() -> Path:
    """Resolve source-tree data first, then the installed wheel's shared data."""
    installed = (
        Path(sysconfig.get_path("data"))
        / "share"
        / "burmese-ukrainian-phonetic-system"
        / "data"
        / "burmese"
    )
    if not (_DEFAULT_DATA_DIR / "ipa_onsets.csv").is_file() and (installed / "ipa_onsets.csv").is_file():
        return installed
    return _DEFAULT_DATA_DIR


def load_phonology_registry(data_dir: str | Path | None = None) -> dict[str, dict[str, dict[str, Any]]]:
    """Load canonical IPA correspondence registries, optionally from a test fixture directory."""
    root = Path(data_dir).resolve() if data_dir is not None else _default_data_dir()
    return _load_cached(str(root) )


def phonologize_syllable(
    syllable: dict[str, Any],
    registry: dict[str, dict[str, dict[str, Any]]] | None = None,
) -> dict[str, Any]:
    """Return a typed, evidence-carrying segmental analysis without guessing gaps."""
    source = registry if registry is not None else load_phonology_registry()
    independent_vowel = syllable.get("independent_vowel") or {}
    if independent_vowel:
        character = independent_vowel.get("character", "")
        row = source.get("independent_vowels", {}).get(character)
        if row and row.get("ipa") and row.get("status") == "analysis_dependent" and row.get("evidence"):
            tokens = [item.strip() for item in (row.get("ipa_tokens") or "").split(";") if item.strip()]
            provisional_segments = []
            for index, token in enumerate(tokens):
                segment = {
                    "kind": "onset" if index == 0 else "vowel",
                    "source": character,
                    "ipa": token,
                    "status": "analysis_dependent",
                    "evidence": list(row["evidence"]),
                    "rule_id": row.get("rule_id"),
                }
                if row.get("source_locator"):
                    segment["source_locator"] = row["source_locator"]
                provisional_segments.append(segment)
            unresolved = [item.strip() for item in (row.get("unresolved_features") or "").split(";") if item.strip()]
            represented = [item.strip() for item in (row.get("represented_features") or "").split(";") if item.strip()]
            return {
                "status": "NOT_ESTABLISHED",
                "ipa": None,
                "provisional_ipa": row["ipa"],
                "provisional_status": "PROVISIONAL_SEGMENTAL_ONLY",
                "segments": [],
                "provisional_segments": provisional_segments,
                "unresolved_features": unresolved,
                "represented_features": represented,
                "rule_ids": [row["rule_id"]] if row.get("rule_id") else [],
                "source_ids": list(row["evidence"]),
                "source_locator": row.get("source_locator"),
                "profile_scope": row.get("profile_scope"),
                "analysis_level": row.get("analysis_level"),
            }
        return {
            "status": "NOT_ESTABLISHED",
            "ipa": None,
            "segments": [],
            "unresolved_features": ["independent_vowel_realization", *_PROSODIC_GAPS],
            "rule_ids": [],
        }
    segments: list[dict[str, Any]] = []
    blocking: list[str] = []
    unresolved: list[str] = []

    def withhold(feature: str) -> None:
        if feature not in blocking:
            blocking.append(feature)
        if feature not in unresolved:
            unresolved.append(feature)

    if syllable.get("status", "established") != "established":
        withhold("orthographic_structure")

    if syllable.get("medials"):
        withhold("medial")
    if syllable.get("conjunct"):
        withhold("conjunct")
    if syllable.get("kinzi"):
        withhold("kinzi")
    if syllable.get("coda"):
        withhold("coda")
    if syllable.get("tone_mark"):
        withhold("prosody")

    onset = (syllable.get("onset") or {}).get("character")
    onset_row = source["onsets"].get(onset or "")
    onset_ipa = None
    provisional_onset_ipa = None
    provisional_segments: list[dict[str, Any]] = []
    if onset_row and onset_row.get("ipa") and onset_row.get("status") in {"established", "analysis_dependent"} and onset_row.get("evidence"):
        provisional_onset_ipa = onset_row["ipa"]
        onset_segment = {
            "kind": "onset", "source": onset, "ipa": provisional_onset_ipa,
            "status": onset_row["status"], "evidence": list(onset_row["evidence"]),
        }
        if onset_row.get("source_locator"):
            onset_segment["source_locator"] = onset_row["source_locator"]
        if onset_row.get("conflicting_sources"):
            onset_segment["conflicting_sources"] = [
                item.strip() for item in onset_row["conflicting_sources"].split(";") if item.strip()
            ]
        provisional_segments.append(onset_segment)
    if not onset_row or not onset_row.get("ipa") or onset_row.get("status") not in {"established", "analysis_dependent"}:
        withhold("onset_realization")
    elif onset_row.get("status") != "established":
        withhold("onset_realization")
    else:
        onset_ipa = onset_row["ipa"]
        established_onset_segment = {
            "kind": "onset", "source": onset, "ipa": onset_ipa,
            "status": onset_row["status"], "evidence": list(onset_row["evidence"]),
        }
        if onset_row.get("source_locator"):
            established_onset_segment["source_locator"] = onset_row["source_locator"]
        segments.append(established_onset_segment)

    vowel = syllable.get("vowel")
    vowel_signs = (vowel or {}).get("signs", [])
    vowel_ipa: list[str] = []
    provisional_vowel_ipa: list[str] = []
    if len(vowel_signs) > 1:
        withhold("vowel_combination")
    elif not vowel_signs:
        withhold("inherent_vowel")
    else:
        for sign in vowel_signs:
            identifier = sign.get("id")
            vowel_row = source["vowels"].get(identifier or "")
            if identifier == "anusvara":
                withhold("nasalization")
            elif not vowel_row or not vowel_row.get("ipa") or vowel_row.get("status") not in {"established", "analysis_dependent"} or not vowel_row.get("evidence"):
                withhold("vowel_realization")
            else:
                value = vowel_row["ipa"]
                candidate_segment = {
                    "kind": "vowel", "source": identifier, "ipa": value,
                    "status": vowel_row["status"], "evidence": list(vowel_row["evidence"]),
                }
                if vowel_row.get("source_locator"):
                    candidate_segment["source_locator"] = vowel_row["source_locator"]
                provisional_vowel_ipa.append(value)
                provisional_segments.append(candidate_segment)
                if vowel_row.get("status") == "established":
                    vowel_ipa.append(value)
                    segments.append(candidate_segment)
                else:
                    withhold("vowel_realization")

    unresolved.extend(feature for feature in _PROSODIC_GAPS if feature not in unresolved)
    segmental_ipa = "".join([onset_ipa] + vowel_ipa) if onset_ipa and vowel_ipa else None

    # Preserve the legacy onset-plus-placeholder diagnostic for a structurally
    # bare consonant. It is explicitly NOT_ESTABLISHED and cannot become IPA gold.
    if onset_ipa and not vowel_signs:
        segmental_ipa = onset_ipa + "?"

    complete_segmental = bool(segmental_ipa) and not blocking
    provisional_ipa = None
    rule_ids: list[str] = []
    if (provisional_onset_ipa and len(provisional_vowel_ipa) == 1
        and set(blocking).issubset({"onset_realization", "vowel_realization"})
        and any(item["status"] == "analysis_dependent" for item in provisional_segments)):
        provisional_ipa = provisional_onset_ipa + provisional_vowel_ipa[0]

    # Ishida's descriptive account gives YA/RA a default /j/ realization,
    # while explicitly conditioning palatalized outcomes after velars. Keep
    # the non-velar default as a provisional segmental candidate only; do not
    # promote it to canonical IPA or apply it to velar/WA/HA/multi-medial cases.
    medials = syllable.get("medials") or []
    medial_ids = [item.get("id") for item in medials if isinstance(item, dict)]
    ha_fusion_candidates = {
        ("ရ", ("medial_ha",)): ("ʃ", "MEDIAL_HA_SIBILANT_FUSION", "U+101B U+103E", "Consonant sounds to characters; onset ရှ /ʃ/"),
        ("ယ", ("medial_ha",)): ("ʃ", "MEDIAL_HA_SIBILANT_FUSION", "U+101A U+103E", "Consonant sounds to characters; onset ယှ /ʃ/"),
        ("သ", ("medial_ya", "medial_ha")): ("ʃ", "MEDIAL_HA_SIBILANT_FUSION", "U+101E U+103B U+103E", "Consonant sounds to characters; onset သျှ /ʃ/"),
        ("လ", ("medial_ya", "medial_ha")): ("ʃ", "MEDIAL_HA_SIBILANT_FUSION", "U+101C U+103B U+103E", "Consonant sounds to characters; onset လျှ /ʃ/; open-syllable-only candidate"),
        ("မ", ("medial_ha",)): ("m̥", "MEDIAL_HA_VOICELESS_SONORANT", "U+1019 U+103E", "Aspirated consonants; onset မှ /m̥/"),
        ("န", ("medial_ha",)): ("n̥", "MEDIAL_HA_VOICELESS_SONORANT", "U+1014 U+103E", "Aspirated consonants; onset နှ /n̥/"),
        ("ည", ("medial_ha",)): ("ɲ̥", "MEDIAL_HA_VOICELESS_SONORANT", "U+100A U+103E", "Aspirated consonants; onset ညှ /ɲ̥/"),
        ("င", ("medial_ha",)): ("ŋ̊", "MEDIAL_HA_VOICELESS_SONORANT", "U+1004 U+103E", "Aspirated consonants; onset ငှ /ŋ̊/"),
        ("ဝ", ("medial_ha",)): ("ʍ", "MEDIAL_HA_VOICELESS_APPROXIMANT", "U+101D U+103E", "Consonant sounds to characters; onset ဝှ /ʍ/"),
        ("လ", ("medial_ha",)): ("ɬ", "MEDIAL_HA_VOICELESS_LATERAL", "U+101C U+103E", "Consonant sounds to characters; onset လှ /ɬ/"),
    }
    ha_fusion = ha_fusion_candidates.get((onset or "", tuple(medial_ids)))
    velar_palatalization_candidates = {
        ("က", ("medial_ya",)): ("tɕ", "U+1000 U+103B", "Onsets > Medial YA and RA; ကျောင်း /tɕ/"),
        ("က", ("medial_ra",)): ("tɕ", "U+1000 U+103C", "Onsets > Medial YA and RA; ကြက် /tɕ/"),
        ("ခ", ("medial_ya",)): ("tɕʰ", "U+1001 U+103B", "Onsets > Medial YA and RA; ချ /tɕʰ/"),
        ("ခ", ("medial_ra",)): ("tɕʰ", "U+1001 U+103C", "Onsets > Medial YA and RA; ခြ /tɕʰ/"),
        ("ဂ", ("medial_ya",)): ("dʑ", "U+1002 U+103B", "Onsets > Medial YA and RA; ဂျပန် /dʑ/"),
        ("ဂ", ("medial_ra",)): ("dʑ", "U+1002 U+103C", "Onsets > Medial YA and RA; ဂြ /dʑ/"),
        ("င", ("medial_ra",)): ("ɲ", "U+1004 U+103C", "Onsets > Medial YA and RA; ငြ /ɲ/"),
    }
    velar_palatalization = velar_palatalization_candidates.get((onset or "", tuple(medial_ids)))
    velar_candidate = (
        velar_palatalization is not None
        and provisional_onset_ipa is not None
        and len(provisional_vowel_ipa) == 1
        and not syllable.get("conjunct")
        and not syllable.get("kinzi")
        and not syllable.get("coda")
        and set(blocking).issubset({"medial", "onset_realization", "vowel_realization", "prosody"})
    )
    fusion_candidate = (
        ha_fusion is not None
        and provisional_onset_ipa is not None
        and len(provisional_vowel_ipa) == 1
        and not syllable.get("conjunct")
        and not syllable.get("kinzi")
        and not syllable.get("coda")
        and set(blocking).issubset({"medial", "onset_realization", "vowel_realization", "prosody"})
    )
    medial_candidate = (
        len(medials) == 1
        and len(medial_ids) == 1
        and medial_ids[0] in {"medial_ya", "medial_ra"}
        and provisional_onset_ipa is not None
        and len(provisional_vowel_ipa) == 1
        and onset_row is not None
        and onset_row.get("ipa") not in {"k", "kʰ", "ɡ", "ŋ"}
        and not syllable.get("conjunct")
        and not syllable.get("kinzi")
        and not syllable.get("coda")
        and set(blocking).issubset({"medial", "onset_realization", "vowel_realization", "prosody"})
    )
    if fusion_candidate:
        vowel_segments = [item for item in provisional_segments if item["kind"] == "vowel"]
        provisional_segments[:] = [{
            "kind": "onset_fusion",
            "source": ha_fusion[2],
            "ipa": ha_fusion[0],
            "status": "analysis_dependent",
            "evidence": ["ISHIDA2026"],
            "source_locator": ha_fusion[3],
        }, *vowel_segments]
        provisional_ipa = ha_fusion[0] + provisional_vowel_ipa[0]
        rule_ids.append(ha_fusion[1])
    elif velar_candidate:
        vowel_segments = [item for item in provisional_segments if item["kind"] == "vowel"]
        provisional_segments[:] = [{
            "kind": "onset_fusion",
            "source": velar_palatalization[1],
            "ipa": velar_palatalization[0],
            "status": "analysis_dependent",
            "evidence": ["ISHIDA2026"],
            "source_locator": velar_palatalization[2],
        }, *vowel_segments]
        provisional_ipa = velar_palatalization[0] + provisional_vowel_ipa[0]
        rule_ids.append("MEDIAL_YA_RA_VELAR_PALATALIZATION")
    elif medial_candidate:
        provisional_segments.insert(1, {
            "kind": "medial",
            "source": medial_ids[0],
            "ipa": "j",
            "status": "analysis_dependent",
            "evidence": ["ISHIDA2026"],
            "source_locator": "Onsets > Medial YA and RA; default non-velar context; examples ပျော် and ပြည်",
        })
        provisional_ipa = provisional_onset_ipa + "j" + provisional_vowel_ipa[0]
        rule_ids.append("MEDIAL_YA_RA_DEFAULT_J")
    medial_wa_candidate = len(medials) == 1 and medial_ids == ["medial_wa"]
    wa_open_glide_candidate = (
        medial_wa_candidate
        and provisional_onset_ipa is not None
        and len(provisional_vowel_ipa) == 1
        and not syllable.get("coda")
        and not syllable.get("conjunct")
        and not syllable.get("kinzi")
        and not syllable.get("asat")
        and set(blocking).issubset({"medial", "onset_realization", "vowel_realization", "prosody"})
    )
    coda = syllable.get("coda") or {}
    wa_closed_inherent_candidate = (
        medial_wa_candidate
        and provisional_onset_ipa is not None
        and not vowel_signs
        and isinstance(coda, dict)
        and bool(coda.get("character"))
        and coda.get("marker") == "asat"
        and not syllable.get("conjunct")
        and not syllable.get("kinzi")
        and set(blocking).issubset({"medial", "coda", "inherent_vowel", "onset_realization", "prosody"})
    )
    if wa_open_glide_candidate:
        provisional_segments.insert(1, {
            "kind": "medial",
            "source": "medial_wa",
            "ipa": "w",
            "status": "analysis_dependent",
            "evidence": ["ISHIDA2026"],
            "source_locator": "Medial WA; w-glide realization; example သွား",
        })
        provisional_ipa = provisional_onset_ipa + "w" + provisional_vowel_ipa[0]
        rule_ids.append("MEDIAL_WA_OPEN_W_GLIDE")
    elif wa_closed_inherent_candidate:
        provisional_segments.insert(1, {
            "kind": "vowel",
            "source": "medial_wa",
            "ipa": "ʊ",
            "status": "analysis_dependent",
            "evidence": ["ISHIDA2026"],
            "source_locator": "Vowel sounds mapped to characters; closed syllable, medial WA without following vowel sign; example နွမ်း",
        })
        provisional_ipa = provisional_onset_ipa + "ʊ"
        rule_ids.append("MEDIAL_WA_CLOSED_INHERENT_U")

    # Retain the legacy onset-plus-question-mark diagnostic for adjacent bare
    # Myanmar consonant clusters. It is explicitly incomplete and is withheld
    # at isolated-token boundaries by to_ipa().
    partial_inherent = bool(onset_ipa) and not vowel_signs and blocking == ["inherent_vowel"]
    result = {
        "status": "SEGMENTAL_ONLY" if complete_segmental else "NOT_ESTABLISHED",
        "ipa": segmental_ipa if complete_segmental or partial_inherent else None,
        "segments": segments,
        "unresolved_features": unresolved,
        "rule_ids": rule_ids,
    }
    if provisional_ipa:
        result["provisional_ipa"] = provisional_ipa
        result["provisional_segments"] = provisional_segments
        result["provisional_status"] = "PROVISIONAL_SEGMENTAL_ONLY"
    return result
