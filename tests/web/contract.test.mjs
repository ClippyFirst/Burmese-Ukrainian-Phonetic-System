import test from "node:test";
import assert from "node:assert/strict";
import { ONSETS, VOWELS, SIGNS, MEDIALS, PRACTICAL, RULES } from "../../src/web/generated/data.js";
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
