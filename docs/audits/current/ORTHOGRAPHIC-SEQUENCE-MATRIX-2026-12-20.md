# Modern Burmese orthographic sequence matrix — 2026-12-20

## Purpose and boundary

This audit translates the relative ordering in Unicode 18.0.0 §16.3, Table 16-4 into a small, executable regression matrix for the Modern Burmese structural parser.

It is **not** a complete grammar of Burmese orthography. Unicode explicitly describes the table as the relative order of characters used for Modern Burmese syllabic structure; it does not enumerate every legal lexical spelling, every optional combination, or every malformed sequence. Therefore this matrix distinguishes:

- `TABLE_SEQUENCE`: a sequence explicitly represented by Table 16-4 or its examples;
- `CANONICAL_EQUIVALENCE`: an ordering variation Unicode says can arise through canonical normalization and must be treated as equivalent;
- `ORDER_CONTRARY`: a deliberately out-of-order structural probe, expected to remain unparsed/invalid rather than be silently accepted;
- `UNICODE_WORKED_EXAMPLE`: an explicit Unicode example that is structurally valid in the standard but is not yet fully represented by the current parser;
- `UNSPECIFIED`: a combination for which this source does not license a valid/invalid conclusion;
- `OUTSIDE_MODERN_BURMESE_SCOPE`: Myanmar-script material belonging to other language-specific inventories.

A parser result of `established` means only that the declared orthographic structure was parsed. It does **not** establish pronunciation, lexical validity, dialect, tone, phonation, or IPA.

## Table 16-4 ordering model

For the Modern Burmese inventory, the table gives this relative sequence:

1. Optional kinzi: U+1004 U+103A U+1039, before the following base.
2. Consonant or independent vowel letter.
3. Optional subscript consonant, encoded as U+1039 followed by an eligible consonant.
4. Asat sign where used as a structural component.
5. Medial ya (optionally followed by asat), then medial ra, medial wa, medial ha.
6. Vowel sign e.
7. One of the i / ii / ai signs.
8. One of the u / uu signs.
9. Tall-aa / aa sign, optionally followed by asat.
10. Anusvara, dot below, visarga.

The table gives **relative order**, not a licence to generate every Cartesian product of these classes. The Unicode examples explicitly demonstrate composite spellings such as e+aa and i+u; these are included as positive controls. The table also describes the asat-after-medial-ya and asat-after-aa contexts.

Important details:

- U+1031 is encoded after the base even though its glyph renders to the left.
- Kinzi is a sequence, not a standalone character.
- The sequence U+1004 U+103A U+1039 is the kinzi form; virama alone has a different stacking function.
- Unicode says canonical normalization can move some U+103A occurrences after U+1037. Both canonically equivalent orders must be treated as the same text.
- U+102B and U+102C are distinct encoded signs even though both are used for /a/; Burmese spelling selects the appropriate shape contextually.
- The Unicode table includes U+104E in its encoded base-letter row. This repository's parser deliberately keeps U+1040–U+104F digits, punctuation and symbols in a non-phonological text path. In particular, U+104E is not treated as a consonant onset or assigned synthetic IPA. This is a project-level parsing policy, not a claim that the Unicode table omits U+104E.

## Regression matrix

The machine-readable cases are in `tests/fixtures/burmese-orthographic-sequence-matrix.csv`. The fixture contains no pronunciation targets and is not an IPA gold set.

| Case family | Example | Audit interpretation |
|---|---|---|
| Kinzi + base | င်္က | Table sequence |
| Subjoined consonant | က္က | Table sequence |
| Medial order | ကြွေ | Table sequence (Unicode example) |
| Composite vowel signs | ကော | Table example: e + aa |
| Composite vowel signs | ကို | Table example: i + u |
| Asat after aa | ကာ် | Table sequence |
| Medial ya + asat | ကျ် | Table sequence |
| Dot-below/asat normalization | U+1000 U+1031 U+1037 U+103A / U+1000 U+1031 U+103A U+1037 | Canonical-equivalence probe |
| Contraction example | ယောက်ျား | Unicode 18 worked example; shared coda-onset structure represented by PR #255; no IPA gold |
| Contraction example | ကျွန်ုပ် | Unicode 18 worked example; shared coda-onset structure represented by PR #255; no IPA gold |
| Medial after vowel | ကေျ | Out-of-order probe; not promoted to a valid parse |
| Virama after vowel | ကေ္က | Invalid structural placement in this parser |

The positive controls are deliberately few and source-anchored. The negative controls test only clear ordering/placement violations; they do not establish that every unlisted combination is invalid. The two Unicode contraction examples were initially gap detectors. The stacked follow-up PR #255 now recognizes the documented shared coda-onset structure for both forms while preserving the original code-point sequence. This closes the structural parsing gap only; it does not supply pronunciation gold or settle the surface realization.

## Known limitations and next acceptance gates

1. This matrix does not enumerate every possible sequence in the 272 code-point Unicode 18 Myanmar-block inventory. That inventory remains a separate coverage ledger.
2. It does not treat every assigned Myanmar-script character as Modern Burmese. Shan, Mon, Karen, Kayah, Pali/Sanskrit and historic orthographies need separate profiles.
3. It does not validate all combinations of four medials, vowel signs, codas, tone marks and phonation. The full Cartesian grammar requires attested lexical evidence and defensible negative examples.
4. It does not infer IPA from structural well-formedness. The phonology layer must continue withholding unresolved medial, coda, rime, tone and phonation combinations.
5. The fixture's `established` label is strictly parser-structural; it is not a linguistic gold label.

## Sources

- Unicode Consortium. *The Unicode Standard, Version 18.0.0*, Chapter 16, §16.3 “Myanmar”, especially “Kinzi”, “Medial Consonants”, “Asat”, “Tall aa”, and Table 16-4. https://unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/
- Unicode Consortium. *Unicode Technical Note #11: Representing Myanmar in Unicode*. https://www.unicode.org/notes/tn11/

The Unicode Standard is normative for the encoded character order cited here. The technical note is supplementary and is not used to silently extend the Modern Burmese parser's phonological inventory.
