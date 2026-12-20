# Shared coda-onset consonant spelling in Modern Burmese

**Review date:** 2026-12-20  
**Status:** source-scoped orthographic candidate; phonetic realization remains separate.

## Finding

Richard Ishida's *Myanmar (Burmese) Orthography Notes* §Consonant repetition and the Unicode Consortium's *Unicode Standard 18.0.0* §16.3.1, subsection “Contractions”, independently document a limited spelling pattern: where the same consonant occurs at the end of one syllable and the beginning of the next, it is usually represented with a consonant cluster; in a few words, a single consonant plus ASAT represents both positions. The source examples are:

- `ယောက်ျား`, segmented in the source as `ယော,က်ျား`;
- `ကျွန်ုပ်`, segmented in the source as `ကျွ,န်ု,ပ်`.

Both sources give the same two lexical examples. Unicode calls the consonant “double-acting” and supplies encoded sequences plus broad IPA examples (`/jaʊʔ.t͡ɕá/` for `ယောက်ျား`; `/t͡ɕən.noʊʔ/` for `ကျွန်ုပ်`). Ishida's transcription for `ကျွန်ုပ်` is `/tɕʊ̀N.noʊʔ/`, so the sources do not provide one uniform narrow phonetic target. The project therefore records the orthographic contraction only and does not select or synthesize canonical IPA from these differing transcriptions. Ishida additionally notes the unusual position of ASAT between the consonant and a following medial or vowel sign. Source locators: Ishida §Consonant repetition, lines 896–918, updated 2026-04-28; Unicode 18.0.0 §16.3.1, “Contractions”.

## Parser representation

The parser emits a shared coda-onset structural candidate only when all of these conditions hold:

1. The shared letter belongs to the nine Modern Burmese coda letters (five nasals and four stops).
2. It is followed by U+103A ASAT.
3. A medial sign or dependent vowel sign follows the ASAT.
4. A preceding, structurally established Myanmar syllable exists in the same uninterrupted Myanmar run and has no other coda.
5. The candidate syllable parses successfully after the shared letter and ASAT are treated as the next syllable's shared onset prefix.

The source text is not duplicated. The preceding syllable's coda and following syllable's onset point to the same source character and carry reciprocal metadata. The two listed forms are the complete directly attested inventory in the two inspected sources; no third lexical example has been established in this review. Matches in other words remain source-scoped structural candidates, not lexically verified spellings:

- preceding coda: `orthographic_function=shared_coda_onset`, `shared_with_next_onset=true`;
- following onset: `shared_from_previous_coda=true`.

The parse result also exposes `shared_coda_onset_boundaries` with source ID, syllable indices, status `SOURCE_SCOPED_PATTERN_CANDIDATE` and `canonical_ipa=null`.

The source's comma-separated notation for `ကျွန်ုပ်` is `ကျွ,န်ု,ပ်`. This parser groups the final `ပ်` with the second syllable's rime and records two syllable records, `ကျွ` and `န်ုပ်`; the complete input code-point sequence is preserved. This is an explicit parser grouping choice, not a change to the source example.

## Distinction from ordinary written consonant repetition

Ishida also gives `ပိန္နဲသီး` as an example where a consonant repeated across adjacent syllables is written in the usual cluster form, with separate written consonant occurrences. That ordinary representation is not the exceptional single-letter-plus-ASAT contraction implemented here. The parser must not collapse ordinary written clusters into a shared single grapheme.

## Why this is not a phonetic gemination rule

The spelling identifies a shared orthographic consonant. It does not, by itself, establish whether the surface realization is a long consonant, a true geminate, a released/unreleased sequence, or another profile-specific outcome. The feature therefore changes only structural parsing and diagnostics. It does not duplicate an IPA segment, assign duration, or promote a canonical IPA/Ukrainian output.

## Boundaries and abstentions

- The pattern is not applied across whitespace, punctuation or mixed-script boundaries.
- It is not applied at the beginning of an input run without a preceding syllable.
- Ordinary coda-plus-next-onset sequences such as `မြန်မာ` retain their existing segmentation.
- The detector is limited to the five nasal and four stop coda letters; this inventory bounds candidate detection and does not assert that all nine letters participate in the exceptional spelling. Pali/Sanskrit conjuncts and other ASAT uses are not reinterpreted.
- A candidate that fails structural parsing remains partial/unparsed rather than being silently repaired.

## Regression coverage

The shared fixture `tests/fixtures/shared_coda_onset_cases.json` is used by Python parser tests and browser tests. It checks both source examples, exact source reconstruction, reciprocal coda/onset links, no false sharing across spaces, and no IPA promotion.
