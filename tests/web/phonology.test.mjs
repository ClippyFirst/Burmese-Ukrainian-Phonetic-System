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

test("velar YA/RA and WA/HA medials do not receive the default /j/ candidate", () => {
  for (const [onset, medial] of [["က", "ျ"], ["က", "ြ"], ["ပ", "ွ"], ["ပ", "ှ"]]) {
    const result = phonologizeSyllable({ ...established, raw: onset + medial + "ီ", onset, medials: [medial], vowels: ["ီ"] });
    assert.equal(result.ipa, null);
    assert.equal(result.provisional_ipa, undefined);
  }
});


test("the two documented HA sibilant fusions are provisional and source-backed", () => {
  const cases = [
    { raw: "ရှီ", onset: "ရ", medials: ["ှ"], source: "U+101B U+103E" },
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
  for (const [onset, medials] of [["ပ", ["ှ"]], ["လ", ["ှ"]], ["ရ", ["ျ", "ှ"]], ["ရှ", ["ွ"]]]) {
    const result = phonologizeSyllable({ ...established, raw: onset + medials.join("") + "ီ", onset, medials, vowels: ["ီ"] });
    assert.equal(result.ipa, null);
    assert.notEqual(result.rule_ids?.[0], "MEDIAL_HA_SIBILANT_FUSION");
  }
});
