import test from "node:test";
import assert from "node:assert/strict";
import { phonologizeSyllable } from "../../src/web/phonology.js";

const established = {
  raw: "ကာ",
  onset: "က",
  kinzi: false,
  conjunct: [],
  medials: [],
  vowels: ["ာ"],
  asat: false,
  coda: null,
  prosodyMarks: [],
  structureStatus: "established",
  status: "ESTABLISHED",
};

test("browser phonology stage returns typed source-backed IPA components", () => {
  assert.deepEqual(phonologizeSyllable(established), {
    status: "SEGMENTAL_ONLY",
    ipa: "ka",
    segments: [
      { kind: "onset", source: "က", ipa: "k", status: "established", evidence: ["U18", "GREEN2002"] },
      { kind: "vowel", source: "aa", ipa: "a", status: "established", evidence: ["U18", "GREEN2002"] },
    ],
    unresolved_features: ["tone", "phonation", "quantity", "profile_adjudication"],
    rule_ids: [],
  });
});

test("browser phonology stage preserves medial, coda and prosody blockers", () => {
  for (const [patch, feature] of [
    [{ medials: ["ျ"] }, "medial"],
    [{ coda: "တ", asat: true }, "coda"],
    [{ prosodyMarks: ["့"], status: "ANALYSIS_DEPENDENT" }, "prosody"],
  ]) {
    const result = phonologizeSyllable({ ...established, ...patch });
    assert.equal(result.status, "NOT_ESTABLISHED");
    assert.equal(result.ipa, null);
    assert.ok(result.unresolved_features.includes(feature));
  }
});


test("multiple established vowel signs are not concatenated into an invented combination", () => {
  const result = phonologizeSyllable({ ...established, raw: "ကော", vowels: ["ေ", "ာ"] });
  assert.equal(result.status, "NOT_ESTABLISHED");
  assert.equal(result.ipa, null);
  assert.deepEqual(result.segments, [
    { kind: "onset", source: "က", ipa: "k", status: "established", evidence: ["U18", "GREEN2002"] },
  ]);
  assert.ok(result.unresolved_features.includes("vowel_combination"));
});



test("analysis-dependent onset and vowel rows create a separate provisional segmental IPA", () => {
  const result = phonologizeSyllable({ ...established, raw: "ကီ", vowels: ["ီ"] });
  assert.equal(result.status, "NOT_ESTABLISHED");
  assert.equal(result.ipa, null);
  assert.equal(result.provisional_ipa, "ki");
  assert.equal(result.provisional_status, "PROVISIONAL_SEGMENTAL_ONLY");
  assert.ok(result.provisional_segments.every(part => part.evidence.length > 0));
});


test("browser phonology carries exact Green 2005 locators for source-attested CV examples", () => {
  const cases = [
    { raw: "လေ", onset: "လ", vowels: ["ေ"], expected: "le" },
    { raw: "ပူ", onset: "ပ", vowels: ["ူ"], expected: "pu" },
    { raw: "နေ", onset: "န", vowels: ["ေ"], expected: "ne" },
  ];
  for (const item of cases) {
    const result = phonologizeSyllable({ ...established, ...item });
    const candidate = result.ipa || result.provisional_ipa;
    const parts = result.provisional_segments || result.segments;
    assert.equal(candidate, item.expected, item.raw);
    assert.ok(parts.every(part => part.source_locator), item.raw);
    assert.ok(result.unresolved_features.includes("tone"), item.raw);
  }
});


test("non-velar YA/RA expose a source-backed provisional /j/ segment, never canonical IPA", () => {
  for (const medial of ["ျ", "ြ"]) {
    const result = phonologizeSyllable({ ...established, raw: "ပ" + medial + "ီ", onset: "ပ", medials: [medial], vowels: ["ီ"] });
    assert.equal(result.status, "NOT_ESTABLISHED");
    assert.equal(result.ipa, null);
    assert.equal(result.provisional_ipa, "pji");
    assert.equal(result.provisional_status, "PROVISIONAL_SEGMENTAL_ONLY");
    assert.deepEqual(result.rule_ids, ["MEDIAL_YA_RA_DEFAULT_J"]);
    const segment = result.provisional_segments.find(item => item.kind === "medial");
    assert.equal(segment.ipa, "j");
    assert.equal(segment.status, "analysis_dependent");
    assert.deepEqual(segment.evidence, ["ISHIDA2026"]);
  }
});

test("exact Ishida velar YA/RA pairs expose provisional onset fusions only", () => {
  const cases = [
    ["က", "ျ", "tɕi", "U+1000 U+103B"],
    ["က", "ြ", "tɕi", "U+1000 U+103C"],
    ["ခ", "ျ", "tɕʰi", "U+1001 U+103B"],
    ["ခ", "ြ", "tɕʰi", "U+1001 U+103C"],
    ["ဂ", "ျ", "dʑi", "U+1002 U+103B"],
    ["ဂ", "ြ", "dʑi", "U+1002 U+103C"],
    ["င", "ြ", "ɲi", "U+1004 U+103C"],
  ];
  for (const [onset, medial, expected, source] of cases) {
    const result = phonologizeSyllable({ ...established, raw: onset + medial + "ီ", onset, medials: [medial], vowels: ["ီ"] });
    assert.equal(result.ipa, null);
    assert.equal(result.status, "NOT_ESTABLISHED");
    assert.equal(result.provisional_ipa, expected);
    assert.deepEqual(result.rule_ids, ["MEDIAL_YA_RA_VELAR_PALATALIZATION"]);
    assert.equal(result.provisional_segments[0].kind, "onset_fusion");
    assert.equal(result.provisional_segments[0].source, source);
    assert.equal(result.provisional_segments[0].ipa, expected.slice(0, -1));
    assert.deepEqual(result.provisional_segments[0].evidence, ["ISHIDA2026"]);
  }
  const withheld = [
    { raw: "ပှီ", onset: "ပ", medials: ["ှ"], vowels: ["ီ"] },
    { raw: "ကှီ", onset: "က", medials: ["ှ"], vowels: ["ီ"] },
    { raw: "ပျွီ", onset: "ပ", medials: ["ျ", "ွ"], vowels: ["ီ"] },
  ];
  for (const item of withheld) {
    const result = phonologizeSyllable({ ...established, ...item });
    assert.equal(result.ipa, null);
    assert.equal(result.provisional_ipa, undefined);
  }
});


test("the two documented HA sibilant fusions are provisional and source-backed", () => {
  const cases = [
    { raw: "ရှီ", onset: "ရ", medials: ["ှ"], source: "U+101B U+103E" },
    { raw: "ယှီ", onset: "ယ", medials: ["ှ"], source: "U+101A U+103E" },
    { raw: "သျှီ", onset: "သ", medials: ["ျ", "ှ"], source: "U+101E U+103B U+103E" },
    { raw: "လျှီ", onset: "လ", medials: ["ျ", "ှ"], source: "U+101C U+103B U+103E" },
  ];
  for (const item of cases) {
    const result = phonologizeSyllable({ ...established, ...item, vowels: ["ီ"] });
    assert.equal(result.status, "NOT_ESTABLISHED");
    assert.equal(result.ipa, null);
    assert.equal(result.provisional_ipa, "ʃi");
    assert.deepEqual(result.rule_ids, ["MEDIAL_HA_SIBILANT_FUSION"]);
    const fusion = result.provisional_segments[0];
    assert.equal(fusion.kind, "onset_fusion");
    assert.equal(fusion.source, item.source);
    assert.equal(fusion.ipa, "ʃ");
    assert.deepEqual(fusion.evidence, ["ISHIDA2026"]);
  }
});

test("HA sibilant fusion remains exact-sequence-only", () => {
  for (const [onset, medials] of [["ပ", ["ှ"]], ["ရ", ["ျ", "ှ"]], ["ရှ", ["ွ"]]]) {
    const result = phonologizeSyllable({ ...established, raw: onset + medials.join("") + "ီ", onset, medials, vowels: ["ီ"] });
    assert.equal(result.ipa, null);
    assert.notEqual(result.rule_ids?.[0], "MEDIAL_HA_SIBILANT_FUSION");
  }
});


test("medial WA has separate open /w/ and closed inherent /ʊ/ candidates", () => {
  const open = phonologizeSyllable({ ...established, raw: "သွား", onset: "သ", medials: ["ွ"], vowels: ["ာ"] });
  assert.equal(open.ipa, null);
  assert.equal(open.status, "NOT_ESTABLISHED");
  assert.equal(open.provisional_ipa, "θwa");
  assert.deepEqual(open.rule_ids, ["MEDIAL_WA_OPEN_W_GLIDE"]);
  const glide = open.provisional_segments.find(item => item.kind === "medial");
  assert.equal(glide.ipa, "w");
  assert.equal(glide.status, "analysis_dependent");
  assert.deepEqual(glide.evidence, ["ISHIDA2026"]);

  const closed = phonologizeSyllable({ ...established, raw: "နွမ်း", onset: "န", medials: ["ွ"], vowels: [], coda: "မ", asat: true });
  assert.equal(closed.ipa, null);
  assert.equal(closed.status, "NOT_ESTABLISHED");
  assert.equal(closed.provisional_ipa, "nʊ");
  assert.deepEqual(closed.rule_ids, ["MEDIAL_WA_CLOSED_INHERENT_U"]);
  assert.ok(closed.unresolved_features.includes("coda"));
  const vowel = closed.provisional_segments.find(item => item.kind === "vowel");
  assert.equal(vowel.ipa, "ʊ");
  assert.equal(vowel.status, "analysis_dependent");
  assert.deepEqual(vowel.evidence, ["ISHIDA2026"]);
});

test("medial WA candidates are withheld outside exact open/closed environments", () => {
  const cases = [
    { medials: ["ွ"], vowels: [], coda: null, asat: false },
    { medials: ["ွ"], vowels: ["ာ"], coda: "မ", asat: true },
    { medials: ["ွ", "ှ"], vowels: ["ီ"], coda: null, asat: false },
  ];
  for (const patch of cases) {
    const result = phonologizeSyllable({ ...established, ...patch });
    assert.equal(result.ipa, null);
    assert.equal(result.provisional_ipa, undefined);
  }
});


test("HA maps source-listed voiceless sonorant and approximant onsets provisionally", () => {
  const cases = [
    ["မ", "ှ", "m̥i", "U+1019 U+103E", "MEDIAL_HA_VOICELESS_SONORANT"],
    ["န", "ှ", "n̥i", "U+1014 U+103E", "MEDIAL_HA_VOICELESS_SONORANT"],
    ["ည", "ှ", "ɲ̥i", "U+100A U+103E", "MEDIAL_HA_VOICELESS_SONORANT"],
    ["င", "ှ", "ŋ̊i", "U+1004 U+103E", "MEDIAL_HA_VOICELESS_SONORANT"],
    ["ဝ", "ှ", "ʍi", "U+101D U+103E", "MEDIAL_HA_VOICELESS_APPROXIMANT"],
    ["လ", "ှ", "ɬi", "U+101C U+103E", "MEDIAL_HA_VOICELESS_LATERAL"],
  ];
  for (const [onset, medial, expected, source, ruleId] of cases) {
    const result = phonologizeSyllable({ ...established, raw: onset + medial + "ီ", onset, medials: [medial], vowels: ["ီ"] });
    assert.equal(result.ipa, null);
    assert.equal(result.provisional_ipa, expected);
    assert.deepEqual(result.rule_ids, [ruleId]);
    assert.equal(result.provisional_segments[0].kind, "onset_fusion");
    assert.equal(result.provisional_segments[0].source, source);
    assert.equal(result.provisional_segments[0].ipa, expected.slice(0, -1));
    assert.deepEqual(result.provisional_segments[0].evidence, ["ISHIDA2026"]);
  }
});

test("closed LA-YA-HA sequence remains withheld because source examples vary by context", () => {
  const result = phonologizeSyllable({ ...established, raw: "လျှင်", onset: "လ", medials: ["ျ", "ှ"], vowels: ["ိ"], coda: "င", asat: true });
  assert.equal(result.ipa, null);
  assert.ok(result.unresolved_features.includes("coda"));
  assert.notDeepEqual(result.rule_ids, ["MEDIAL_HA_SIBILANT_FUSION"]);
});


test("independent vowels receive source-backed provisional IPA but remain non-canonical", () => {
  const result = phonologizeSyllable({
    raw: "ဣ",
    onset: null,
    independentVowel: "ဣ",
    kinzi: false,
    conjunct: [],
    medials: [],
    vowels: [],
    asat: false,
    coda: null,
    prosodyMarks: [],
    structureStatus: "established",
    status: "ESTABLISHED",
  });
  assert.equal(result.status, "NOT_ESTABLISHED");
  assert.equal(result.ipa, null);
  assert.equal(result.provisional_ipa, "ʔḭ");
  assert.equal(result.provisional_status, "PROVISIONAL_SEGMENTAL_ONLY");
  assert.equal(result.analysis_level, "phonemic_candidate");
  assert.ok(result.unresolved_features.includes("profile_adjudication"));
  assert.ok(result.unresolved_features.includes("independent_vowel_gold_validation"));
  assert.ok(result.rule_ids.length);
});
