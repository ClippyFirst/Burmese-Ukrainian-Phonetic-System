# Numeric input → Burmese words → IPA

**Status:** PARTIAL implementation; engineering tests are running on the feature branch.

## Supported behavior

`burmese_ukrainian.spellout_cardinal()` expands unambiguous standalone cardinal tokens, including tokens embedded in mixed text when separated from letters by punctuation or whitespace written with Myanmar digits U+1040–U+1049 or ASCII digits. It supports integers, decimal fractions whose fractional tail is rendered as a cardinal, following the locale's CLDR `>>` rule (so leading zeros in the fractional tail are not preserved), negative values, and correctly grouped thousands. `burmese_ukrainian.to_ipa()` routes numeric-only input through the spellout and then the ordinary Burmese structural analysis → phonology → typed IPA pipeline. The returned dictionary preserves the original input and a `numeric_expansion` record with source spans, spoken Burmese forms, ruleset and pinned source revision. The browser runtime uses the same rules; its source offsets are marked as UTF-16 code units.

## Evidence and data provenance

The number-spelling rules are taken from Unicode CLDR Rule-Based Number Formatting, locale `my`, `common/rbnf/my.xml`, pinned at commit `dcd3a6bf709b98824148aac44e2417e3fc12ce94`. Source: [CLDR RBNF file](https://github.com/unicode-org/cldr/blob/dcd3a6bf709b98824148aac44e2417e3fc12ce94/common/rbnf/my.xml). The special linker in forms such as 1001/2026 follows the CLDR 1001 rule; it is not an independently invented spelling.

## Deliberate non-guesses

The mixed-text tokenizer also withholds dates, times, ranges and separator-based phone-like strings; currency symbols and a bounded set of currency codes; percentages; URLs, email addresses, social handles and hashtags; English ordinal suffixes; common measurement-unit suffixes; mathematical expressions; malformed thousands grouping; and digit scripts not supported by the locale. These are marked as context-required or invalid rather than assigned a guessed pronunciation. Punctuation and symbols remain structural/non-linguistic unless a dedicated reading mode is selected.

Date/time/range/identifier-like forms (for example `၂၀၂၆-၁၂-၁၅`) are marked `CONTEXT_REQUIRED` rather than read as cardinals. Currency, percentages, ordinals, telephone numbers, and alphanumeric identifiers or numbers attached to words (for example `ABC-123` or `word123`) are not expanded automatically. A spellout result does not establish the IPA of a Burmese syllable whose medial, coda, tone, phonation or profile realization remains unresolved.

## IPA limitations

Spellout produces Burmese orthography, not IPA. The spoken form then enters the existing conservative IPA engine. Existing evidence gates remain active; unresolved units stay `?`/partial rather than being guessed. Number normalization does not promote provider output to independent gold and does not claim pronunciation accuracy.

## Next acceptance work

- Add explicit modes for dates, times, currency, percentages, ordinals, and digit-by-digit identifiers; align Python code-point offsets with browser UTF-16 offsets.
- Add explicit date, time, currency, percentage, ordinal and digit-by-digit identifier modes.
- Exhaustively test Myanmar and ASCII digit graphemes, decimal/grouping/sign boundaries and malformed forms.
- Complete independently sourced medial/rime/tone/phonation coverage separately from numeric spellout.
