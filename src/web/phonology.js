import { ONSETS, VOWELS, SIGNS, IPA_INDEPENDENT_VOWELS } from "./generated/data.js";

const VOWEL_IDS_BY_NAME = {
  "MYANMAR VOWEL SIGN E": "e",
  "MYANMAR VOWEL SIGN I": "i",
  "MYANMAR VOWEL SIGN II": "ii",
  "MYANMAR VOWEL SIGN AI": "ai",
  "MYANMAR VOWEL SIGN U": "u",
  "MYANMAR VOWEL SIGN UU": "uu",
  "MYANMAR VOWEL SIGN TALL AA": "tall_aa",
  "MYANMAR VOWEL SIGN AA": "aa",
  "MYANMAR SIGN ANUSVARA": "anusvara",
};
const PROSODIC_GAPS = ["tone", "phonation", "quantity", "profile_adjudication"];

function evidence(row) {
  return String(row?.evidence || "").split(";").map(value => value.trim()).filter(Boolean);
}

/**
 * Source-preserving Burmese phonology stage.
 *
 * It consumes the browser parser's orthographic structure and the canonical
 * CSV-derived IPA registries. It emits only the established segmental subset;
 * unresolved medials, codas, nasalization and prosody remain explicit.
 */
export function phonologizeSyllable(syllable) {
  const segments = [];
  const blocking = [];
  const unresolved = [];
  const withhold = feature => {
    if (!blocking.includes(feature)) blocking.push(feature);
    if (!unresolved.includes(feature)) unresolved.push(feature);
  };

  if (syllable.independentVowel) {
    const row = IPA_INDEPENDENT_VOWELS[syllable.independentVowel];
    if (row?.ipa && row.status === "analysis_dependent" && evidence(row).length) {
      const tokens = String(row.ipa_tokens || "").split(";").map(value => value.trim()).filter(Boolean);
      const provisionalSegments = tokens.map((token, index) => ({
        kind: index === 0 ? "onset" : "vowel",
        source: syllable.independentVowel,
        ipa: token,
        status: "analysis_dependent",
        evidence: evidence(row),
        source_locator: row.source_locator || null,
        rule_id: row.rule_id || null,
      }));
      return {
        status: "NOT_ESTABLISHED",
        ipa: null,
        provisional_ipa: row.ipa,
        provisional_status: "PROVISIONAL_SEGMENTAL_ONLY",
        segments: [],
        provisional_segments: provisionalSegments,
        unresolved_features: String(row.unresolved_features || "").split(";").map(value => value.trim()).filter(Boolean),
        represented_features: String(row.represented_features || "").split(";").map(value => value.trim()).filter(Boolean),
        rule_ids: row.rule_id ? [row.rule_id] : [],
        source_ids: evidence(row),
        source_locator: row.source_locator || null,
        profile_scope: row.profile_scope || null,
        analysis_level: row.analysis_level || null,
      };
    }
    return {
      status: "NOT_ESTABLISHED",
      ipa: null,
      segments: [],
      unresolved_features: ["independent_vowel_realization", ...PROSODIC_GAPS],
      rule_ids: [],
    };
  }

  if (syllable.structureStatus && syllable.structureStatus !== "established") {
    withhold("orthographic_structure");
  }
  if (syllable.medials?.length) withhold("medial");
  if (syllable.conjunct?.length) withhold("conjunct");
  if (syllable.kinzi || syllable.kinziCoda) withhold("kinzi");
  if (syllable.coda || syllable.asat) withhold("coda");
  if (syllable.prosodyMarks?.length) withhold("prosody");

  const onsetRow = ONSETS[syllable.onset || ""];
  let onsetIpa = null;
  let provisionalOnsetIpa = null;
  const provisionalSegments = [];
  if (onsetRow?.ipa && ["established", "analysis_dependent"].includes(onsetRow.status) && evidence(onsetRow).length) {
    provisionalOnsetIpa = onsetRow.ipa;
    provisionalSegments.push({
      kind: "onset", source: syllable.onset, ipa: provisionalOnsetIpa,
      status: onsetRow.status, evidence: evidence(onsetRow),
      ...(onsetRow.source_locator ? { source_locator: onsetRow.source_locator } : {}),
      ...(onsetRow.conflicting_sources ? { conflicting_sources: String(onsetRow.conflicting_sources).split(";").filter(Boolean) } : {}),
    });
  }
  if (!onsetRow?.ipa || !["established", "analysis_dependent"].includes(onsetRow.status)) {
    withhold("onset_realization");
  } else if (onsetRow.status !== "established") {
    withhold("onset_realization");
  } else {
    onsetIpa = onsetRow.ipa;
    segments.push({
      kind: "onset", source: syllable.onset, ipa: onsetIpa, status: onsetRow.status, evidence: evidence(onsetRow),
      ...(onsetRow.source_locator ? { source_locator: onsetRow.source_locator } : {}),
    });
  }

  const vowelSigns = syllable.vowels || [];
  const vowelIpa = [];
  const provisionalVowelIpa = [];
  if (vowelSigns.length > 1) {
    // Multiple established signs do not imply an established vowel
    // combination; require a separately sourced combination rule.
    withhold("vowel_combination");
  } else if (!vowelSigns.length) {
    withhold("inherent_vowel");
  } else {
    for (const sign of vowelSigns) {
      const id = VOWEL_IDS_BY_NAME[SIGNS[sign]?.unicode_name];
      const row = VOWELS[id || ""];
      if (id === "anusvara") {
        withhold("nasalization");
      } else if (!row?.ipa || !["established", "analysis_dependent"].includes(row.status) || !evidence(row).length) {
        withhold("vowel_realization");
      } else {
        const candidate = {
          kind: "vowel", source: id, ipa: row.ipa, status: row.status, evidence: evidence(row),
          ...(row.source_locator ? { source_locator: row.source_locator } : {}),
        };
        provisionalVowelIpa.push(row.ipa);
        provisionalSegments.push(candidate);
        if (row.status === "established") {
          vowelIpa.push(row.ipa);
          segments.push(candidate);
        } else {
          withhold("vowel_realization");
        }
      }
    }
  }

  for (const feature of PROSODIC_GAPS) {
    if (!unresolved.includes(feature)) unresolved.push(feature);
  }

  let ipa = onsetIpa && vowelIpa.length ? onsetIpa + vowelIpa.join("") : null;
  const partialInherent = Boolean(onsetIpa) && !vowelSigns.length
    && blocking.length === 1 && blocking[0] === "inherent_vowel";
  if (partialInherent) ipa = onsetIpa + "?";
  let provisionalIpa = provisionalOnsetIpa && provisionalVowelIpa.length === 1
    && blocking.every(feature => ["onset_realization", "vowel_realization"].includes(feature))
    && provisionalSegments.some(item => item.status === "analysis_dependent")
    ? provisionalOnsetIpa + provisionalVowelIpa[0] : null;
  const ruleIds = [];

  // Ishida describes YA/RA as /j/ by default, with context-conditioned
  // palatalized outcomes after velars. Expose only a provisional segmental
  // candidate for one YA/RA on a non-velar onset; never canonical IPA.
  const medials = syllable.medials || [];
  const medialId = medials.length === 1
    ? (typeof medials[0] === "string" ? ({ "ျ": "medial_ya", "ြ": "medial_ra" }[medials[0]]) : medials[0]?.id)
    : null;
  const medialIds = medials.map(item => typeof item === "string"
    ? ({ "ျ": "medial_ya", "ြ": "medial_ra", "ွ": "medial_wa", "ှ": "medial_ha" }[item])
    : item?.id);
  const haFusionCandidates = new Map([
    ["ရ|medial_ha", { ipa: "ʃ", ruleId: "MEDIAL_HA_SIBILANT_FUSION", source: "U+101B U+103E", locator: "Consonant sounds to characters; onset ရှ /ʃ/" }],
    ["ယ|medial_ha", { ipa: "ʃ", ruleId: "MEDIAL_HA_SIBILANT_FUSION", source: "U+101A U+103E", locator: "Consonant sounds to characters; onset ယှ /ʃ/" }],
    ["သ|medial_ya|medial_ha", { ipa: "ʃ", ruleId: "MEDIAL_HA_SIBILANT_FUSION", source: "U+101E U+103B U+103E", locator: "Consonant sounds to characters; onset သျှ /ʃ/" }],
    ["လ|medial_ya|medial_ha", { ipa: "ʃ", ruleId: "MEDIAL_HA_SIBILANT_FUSION", source: "U+101C U+103B U+103E", locator: "Consonant sounds to characters; onset လျှ /ʃ/; open-syllable-only candidate" }],
    ["မ|medial_ha", { ipa: "m̥", ruleId: "MEDIAL_HA_VOICELESS_SONORANT", source: "U+1019 U+103E", locator: "Aspirated consonants; onset မှ /m̥/" }],
    ["န|medial_ha", { ipa: "n̥", ruleId: "MEDIAL_HA_VOICELESS_SONORANT", source: "U+1014 U+103E", locator: "Aspirated consonants; onset နှ /n̥/" }],
    ["ည|medial_ha", { ipa: "ɲ̥", ruleId: "MEDIAL_HA_VOICELESS_SONORANT", source: "U+100A U+103E", locator: "Aspirated consonants; onset ညှ /ɲ̥/" }],
    ["င|medial_ha", { ipa: "ŋ̊", ruleId: "MEDIAL_HA_VOICELESS_SONORANT", source: "U+1004 U+103E", locator: "Aspirated consonants; onset ငှ /ŋ̊/" }],
    ["ဝ|medial_ha", { ipa: "ʍ", ruleId: "MEDIAL_HA_VOICELESS_APPROXIMANT", source: "U+101D U+103E", locator: "Consonant sounds to characters; onset ဝှ /ʍ/" }],
    ["လ|medial_ha", { ipa: "ɬ", ruleId: "MEDIAL_HA_VOICELESS_LATERAL", source: "U+101C U+103E", locator: "Consonant sounds to characters; onset လှ /ɬ/" }],
  ]);
  const haFusion = haFusionCandidates.get([syllable.onset || "", ...medialIds].join("|"));
  const velarPalatalizationCandidates = new Map([
    ["က|medial_ya", { ipa: "tɕ", source: "U+1000 U+103B", locator: "Onsets > Medial YA and RA; ကျောင်း /tɕ/" }],
    ["က|medial_ra", { ipa: "tɕ", source: "U+1000 U+103C", locator: "Onsets > Medial YA and RA; ကြက် /tɕ/" }],
    ["ခ|medial_ya", { ipa: "tɕʰ", source: "U+1001 U+103B", locator: "Onsets > Medial YA and RA; ချ /tɕʰ/" }],
    ["ခ|medial_ra", { ipa: "tɕʰ", source: "U+1001 U+103C", locator: "Onsets > Medial YA and RA; ခြ /tɕʰ/" }],
    ["ဂ|medial_ya", { ipa: "dʑ", source: "U+1002 U+103B", locator: "Onsets > Medial YA and RA; ဂျပန် /dʑ/" }],
    ["ဂ|medial_ra", { ipa: "dʑ", source: "U+1002 U+103C", locator: "Onsets > Medial YA and RA; ဂြ /dʑ/" }],
    ["င|medial_ra", { ipa: "ɲ", source: "U+1004 U+103C", locator: "Onsets > Medial YA and RA; ငြ /ɲ/" }],
  ]);
  const velarPalatalization = velarPalatalizationCandidates.get([syllable.onset || "", ...medialIds].join("|"));
  const velarCandidate = Boolean(velarPalatalization && provisionalOnsetIpa && provisionalVowelIpa.length === 1
    && !syllable.conjunct?.length && !syllable.kinzi && !syllable.kinziCoda
    && !syllable.coda && !syllable.asat
    && blocking.every(feature => ["medial", "onset_realization", "vowel_realization", "prosody"].includes(feature)));
  const fusionCandidate = Boolean(haFusion)
    && provisionalOnsetIpa && provisionalVowelIpa.length === 1
    && !syllable.conjunct?.length
    && !syllable.kinzi && !syllable.kinziCoda
    && !syllable.coda && !syllable.asat
    && blocking.every(feature => ["medial", "onset_realization", "vowel_realization", "prosody"].includes(feature));
  const medialCandidate = medials.length === 1
    && ["medial_ya", "medial_ra"].includes(medialId)
    && provisionalOnsetIpa
    && provisionalVowelIpa.length === 1
    && !["k", "kʰ", "ɡ", "ŋ"].includes(onsetRow?.ipa)
    && !syllable.conjunct?.length
    && !syllable.kinzi && !syllable.kinziCoda
    && !syllable.coda && !syllable.asat
    && blocking.every(feature => ["medial", "onset_realization", "vowel_realization", "prosody"].includes(feature));
  if (fusionCandidate) {
    const vowelSegments = provisionalSegments.filter(item => item.kind === "vowel");
    provisionalSegments.splice(0, provisionalSegments.length, {
      kind: "onset_fusion", source: haFusion.source, ipa: haFusion.ipa, status: "analysis_dependent",
      evidence: ["ISHIDA2026"],
      source_locator: haFusion.locator,
    }, ...vowelSegments);
    provisionalIpa = haFusion.ipa + provisionalVowelIpa[0];
    ruleIds.push(haFusion.ruleId);
  } else if (velarCandidate) {
    const vowelSegments = provisionalSegments.filter(item => item.kind === "vowel");
    provisionalSegments.splice(0, provisionalSegments.length, {
      kind: "onset_fusion", source: velarPalatalization.source, ipa: velarPalatalization.ipa,
      status: "analysis_dependent", evidence: ["ISHIDA2026"],
      source_locator: velarPalatalization.locator,
    }, ...vowelSegments);
    provisionalIpa = velarPalatalization.ipa + provisionalVowelIpa[0];
    ruleIds.push("MEDIAL_YA_RA_VELAR_PALATALIZATION");
  } else if (medialCandidate) {
    provisionalSegments.splice(1, 0, {
      kind: "medial", source: medialId, ipa: "j", status: "analysis_dependent",
      evidence: ["ISHIDA2026"],
      source_locator: "Onsets > Medial YA and RA; default non-velar context; examples ပျော် and ပြည်",
    });
    provisionalIpa = provisionalOnsetIpa + "j" + provisionalVowelIpa[0];
    ruleIds.push("MEDIAL_YA_RA_DEFAULT_J");
  }

  const medialWaCandidate = medials.length === 1 && medialIds[0] === "medial_wa";
  const waOpenGlideCandidate = medialWaCandidate
    && provisionalOnsetIpa && provisionalVowelIpa.length === 1
    && !syllable.coda && !syllable.asat
    && !syllable.conjunct?.length
    && !syllable.kinzi && !syllable.kinziCoda
    && blocking.every(feature => ["medial", "onset_realization", "vowel_realization", "prosody"].includes(feature));
  const waClosedInherentCandidate = medialWaCandidate
    && provisionalOnsetIpa && vowelSigns.length === 0
    && typeof syllable.coda === "string" && Boolean(syllable.asat)
    && !syllable.conjunct?.length
    && !syllable.kinzi && !syllable.kinziCoda
    && blocking.every(feature => ["medial", "coda", "inherent_vowel", "onset_realization", "prosody"].includes(feature));
  if (!fusionCandidate && !medialCandidate && waOpenGlideCandidate) {
    provisionalSegments.splice(1, 0, {
      kind: "medial", source: "medial_wa", ipa: "w", status: "analysis_dependent",
      evidence: ["ISHIDA2026"],
      source_locator: "Medial WA; w-glide realization; example သွား",
    });
    provisionalIpa = provisionalOnsetIpa + "w" + provisionalVowelIpa[0];
    ruleIds.push("MEDIAL_WA_OPEN_W_GLIDE");
  } else if (!fusionCandidate && !medialCandidate && waClosedInherentCandidate) {
    provisionalSegments.splice(1, 0, {
      kind: "vowel", source: "medial_wa", ipa: "ʊ", status: "analysis_dependent",
      evidence: ["ISHIDA2026"],
      source_locator: "Vowel sounds mapped to characters; closed syllable, medial WA without following vowel sign; example နွမ်း",
    });
    provisionalIpa = provisionalOnsetIpa + "ʊ";
    ruleIds.push("MEDIAL_WA_CLOSED_INHERENT_U");
  }

  const result = {
    status: ipa && blocking.length === 0 ? "SEGMENTAL_ONLY" : "NOT_ESTABLISHED",
    ipa: ipa && (blocking.length === 0 || partialInherent) ? ipa : null,
    segments,
    unresolved_features: unresolved,
    rule_ids: ruleIds,
  };
  if (provisionalIpa) {
    result.provisional_ipa = provisionalIpa;
    result.provisional_segments = provisionalSegments;
    result.provisional_status = "PROVISIONAL_SEGMENTAL_ONLY";
  }
  return result;
}
