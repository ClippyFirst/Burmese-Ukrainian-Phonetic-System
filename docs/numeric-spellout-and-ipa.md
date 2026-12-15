# Numeric input → Burmese words → IPA

**Status:** PARTIAL; numeric normalization is implemented in Python and browser JavaScript. It is not a complete number-reading system.

## Supported behavior

The Burmese numeric adapter expands standalone and embedded cardinal tokens bounded by non-letter boundaries. It accepts Myanmar digits U+1040–U+1049 and ASCII digits, signed integers, CLDR decimal forms, and valid comma-grouped integers. It preserves the original source token, source span, spoken Burmese form, token status, ruleset, and pinned CLDR revision. Browser offsets are UTF-16 code units; Python offsets are Unicode code points.

The locale RBNF includes special linker forms such as 11, 101, and 1001. Decimal fractions follow the locale's x.x rule; they are not automatically treated as digit-by-digit identifiers, and leading zeroes in a fractional tail are not a separate guaranteed reading mode. The spoken Burmese orthography is passed through structural analysis → source phonology → typed IPA. This does not make unresolved medials, kinzi, codas, tone, phonation, or dialect profile IPA magically known.

## Evidence and licensing

Source: [CLDR Burmese RBNF](https://github.com/unicode-org/cldr/blob/dcd3a6bf709b98824148aac44e2417e3fc12ce94/common/rbnf/my.xml), pinned commit dcd3a6bf709b98824148aac44e2417e3fc12ce94. The same-revision [CLDR LICENSE](https://github.com/unicode-org/cldr/blob/dcd3a6bf709b98824148aac44e2417e3fc12ce94/LICENSE) identifies Unicode License v3 / SPDX Unicode-3.0. The source is registered as CLDR_RBNF_MY_2026 in data/burmese/sources.csv.

## Explicitly withheld forms

Dates, times, ranges, phone-like strings, currency and percentage expressions, URLs, email addresses, handles, hashtags, ordinals, measurement expressions, mathematical expressions, malformed grouping, unsupported digit scripts, and attached/alphanumeric identifiers are not guessed as cardinals. They receive context-required/invalid metadata and retain their source text. Dedicated modes are required before these forms can be pronounced deterministically.

## Remaining work

- Add explicit, separately tested reading modes for dates, times, years, currencies, percentages, ordinals, phone numbers, identifiers, and mathematical expressions.
- Unify Python code-point and JavaScript UTF-16 span contracts, or make offset units explicit in every consumer.
- Extend exhaustive digit-token property tests across long inputs, signs, decimals, grouping, mixed scripts, and all protected contexts.
- Complete source-grounded Yangon segmental, rime, tone, phonation, compound, and phrase-prosody coverage separately from number spellout.
