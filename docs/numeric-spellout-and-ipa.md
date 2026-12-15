# Numeric input → Burmese words → IPA

**Status:** PARTIAL implementation; engineering tests are running on the feature branch.

## Supported behavior

`burmese_ukrainian.spellout_cardinal()` expands a single unambiguous cardinal token written with Myanmar digits U+1040–U+1049 or ASCII digits. It supports integers, decimal fractions whose fractional tail is rendered as a cardinal, following the locale's CLDR `>>` rule (so leading zeros in the fractional tail are not preserved), negative values, and correctly grouped thousands. `burmese_ukrainian.to_ipa()` routes numeric-only input through the spellout and then the ordinary Burmese structural analysis → phonology → typed IPA pipeline. The returned dictionary preserves the original input and a `numeric_expansion` record with the spoken Burmese form, ruleset and pinned source revision.

## Evidence and data provenance

The number-spelling rules are taken from Unicode CLDR Rule-Based Number Formatting, locale `my`, `common/rbnf/my.xml`, pinned at commit `dcd3a6bf709b98824148aac44e2417e3fc12ce94`. Source: [CLDR RBNF file](https://github.com/unicode-org/cldr/blob/dcd3a6bf709b98824148aac44e2417e3fc12ce94/common/rbnf/my.xml). The special linker in forms such as 1001/2026 follows the CLDR 1001 rule; it is not an independently invented spelling.

## Deliberate non-guesses

Date/time/range/identifier-like forms (for example `၂၀၂၆-၁၂-၁၅`) are marked `CONTEXT_REQUIRED` rather than read as cardinals. Currency, percentages, ordinals, telephone numbers, and mixed text containing numbers are not yet normalized automatically. A spellout result does not establish the IPA of a Burmese syllable whose medial, coda, tone, phonation or profile realization remains unresolved.

## IPA limitations

Spellout produces Burmese orthography, not IPA. The spoken form then enters the existing conservative IPA engine. Existing evidence gates remain active; unresolved units stay `?`/partial rather than being guessed. Number normalization does not promote provider output to independent gold and does not claim pronunciation accuracy.

## Next acceptance work

- Expand numeric tokens embedded in ordinary Burmese phrases while preserving source spans.
- Add explicit date, time, currency, percentage, ordinal and digit-by-digit identifier modes.
- Exhaustively test Myanmar and ASCII digit graphemes, decimal/grouping/sign boundaries and malformed forms.
- Complete independently sourced medial/rime/tone/phonation coverage separately from numeric spellout.
