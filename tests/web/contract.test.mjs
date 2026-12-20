import test from "node:test";
import assert from "node:assert/strict";
import { ONSETS, VOWELS, SIGNS, MEDIALS, INDEPENDENT_VOWELS, IPA_INDEPENDENT_VOWELS, PRACTICAL, RULES } from "../../src/web/generated/data.js";
import { spelloutBurmeseCardinal, expandBurmeseNumericTokens } from "../../src/web/numeric.js";
test("generated inventories",()=>{assert.equal(ONSETS["က"].ipa,"k");assert.equal(ONSETS["င"].ipa,"ŋ");assert.equal(ONSETS["ဉ"].ipa,"ɲ");assert.equal(VOWELS.i?.ipa,"i");assert.ok(SIGNS["ေ"]);assert.equal(MEDIALS["ျ"].id,"medial_ya");});
test("practical data is source-backed",()=>{assert.equal(PRACTICAL["k"][0].ukrainian_candidate,"к");assert.equal(PRACTICAL["kʰ"][0].ukrainian_candidate,"к\u0027");assert.ok(RULES["kʰ"]);});

test("Burmese browser numeric spellout covers every Myanmar digit and CLDR linker",()=>{
  const expected=["သုည","တစ်","နှစ်","သုံး","လေး","ငါး","ခြောက်","ခုနှစ်","ရှစ်","ကိုး"];
  assert.deepEqual([...Array(10)].map((_,i)=>spelloutBurmeseCardinal(String(i))),expected);
  assert.deepEqual([...Array(10)].map((_,i)=>spelloutBurmeseCardinal(String.fromCodePoint(0x1040+i))),expected);
  assert.equal(spelloutBurmeseCardinal("၁၀၀၁"),"တစ်ထောင့်တစ်");
  assert.equal(spelloutBurmeseCardinal("၁.၀၅"),"တစ်ဒသမငါး");
});

test("Burmese browser mixed-token expansion preserves source spans and protects dates",()=>{
  const source="မြန်မာ ၂၀၂၆";
  const expanded=expandBurmeseNumericTokens(source);
  assert.equal(expanded.text,"မြန်မာ နှစ်ထောင့်နှစ်ဆယ်ခြောက်");
  assert.deepEqual(expanded.tokens[0],{
    source:"၂၀၂၆",start:7,end:11,status:"EXPANDED",
    spoken_form:"နှစ်ထောင့်နှစ်ဆယ်ခြောက်",offset_unit:"utf16_code_unit"
  });
  assert.equal(expandBurmeseNumericTokens("၂၀၂၆-၁၂-၁၅").text,"၂၀၂၆-၁၂-၁၅");
});


test("Burmese browser spellout follows every pinned CLDR place-value boundary",()=>{
  const cases={
    "10":"ဆယ်", "11":"ဆယ့်တစ်", "19":"ဆယ့်ကိုး", "20":"နှစ်ဆယ်",
    "21":"နှစ်ဆယ်တစ်", "30":"သုံးဆယ်", "99":"ကိုးဆယ်ကိုး",
    "100":"တစ်ရာ", "101":"တစ်ရာ့တစ်", "999":"ကိုးရာ့ကိုးဆယ်ကိုး",
    "1000":"တစ်ထောင်", "1001":"တစ်ထောင့်တစ်", "10000":"တစ်သောင်း",
    "100000":"တစ်သိန်း", "1000000":"တစ်သန်း", "10000000":"တစ်ကုဋေ",
    "100000000000000":"တစ်ကောဋိ"
  };
  for (const [source,expected] of Object.entries(cases)) assert.equal(spelloutBurmeseCardinal(source),expected,source);
});


test("independent vowel registry is generated from the canonical orthographic inventory", () => {
  assert.deepEqual(Object.keys(INDEPENDENT_VOWELS).sort(), ["ဣ", "ဤ", "ဥ", "ဦ", "ဧ", "ဩ", "ဪ"].sort());
  assert.equal(INDEPENDENT_VOWELS["ဣ"].codepoint, "U+1023");
  assert.equal(IPA_INDEPENDENT_VOWELS["ဣ"].ipa, "ʔḭ");
  assert.equal(IPA_INDEPENDENT_VOWELS["ဣ"].status, "analysis_dependent");
});
