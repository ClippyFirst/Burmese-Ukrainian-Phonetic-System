# Shared coda-onset consonant spelling in Modern Burmese

**Review date:** 2026-12-20  
**Status:** source-attested orthographic parser feature; phonetic realization remains separate.

## Finding

Richard Ishida's *Myanmar (Burmese) Orthography Notes* §Consonant repetition documents a limited spelling pattern: where the same consonant occurs at the end of one syllable and the beginning of the next, it is usually represented with a consonant cluster; in a few words, a single consonant plus ASAT represents both positions. The source examples are:

- `ယောက်ျား`, segmented in the source as `ယော,က်ျား`;
- `ကျွန်ုပ်`, segmented in the source as `ကျွ,န်ု,ပ်`.

The source explicitly notes the unusual position of ASAT between the consonant and a following medial or vowel sign. Source locator: §Consonant repetition, lines 896–918, updated 2026-04-28.

## Parser representation

The parser recognizes a shared coda-onset only when all of these conditions hold:

1. The shared letter belongs to the nine Modern Burmese coda letters (five nasals and four stops).
2. It is followed by U+103A ASAT.
3. A medial sign or dependent vowel sign follows the ASAT.
4. A preceding, structurally established Myanmar syllable exists in the same uninterrupted Myanmar run and has no other coda.
5. The candidate syllable parses successfully after the shared letter and ASAT are treated as the next syllable's shared onset prefix.

The source text is not duplicated. The preceding syllable's coda and following syllable's onset point to the same source character and carry reciprocal metadata:

- preceding coda: `orthographic_function=shared_coda_onset`, `shared_with_next_onset=true`;
- following onset: `shared_from_previous_coda=true`.

The parse result also exposes `shared_coda_onset_boundaries` with source ID, syllable indices and `canonical_ipa=null`.

## Why this is not a phonetic gemination rule

The spelling identifies a shared orthographic consonant. It does not, by itself, establish whether the surface realization is a long consonant, a true geminate, a released/unreleased sequence, or another profile-specific outcome. The feature therefore changes only structural parsing and diagnostics. It does not duplicate an IPA segment, assign duration, or promote a canonical IPA/Ukrainian output.

## Boundaries and abstentions

- The pattern is not applied across whitespace, punctuation or mixed-script boundaries.
- It is not applied at the beginning of an input run without a preceding syllable.
- Ordinary coda-plus-next-onset sequences such as `မြန်မာ` retain their existing segmentation.
- The detector is limited to the documented five nasal and four stop coda letters; Pali/Sanskrit conjuncts and other ASAT uses are not reinterpreted.
- A candidate that fails structural parsing remains partial/unparsed rather than being silently repaired.

## Regression coverage

The shared fixture `tests/fixtures/shared_coda_onset_cases.json` is used by Python parser tests and browser tests. It checks both source examples, exact source reconstruction, reciprocal coda/onset links, no false sharing across spaces, and no IPA promotion.
