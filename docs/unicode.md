# Burmese Unicode model

Unicode 18.0 documents a modern Burmese syllabic structure with kinzi, base consonant/vowel letters, subjoined consonants, asat, four medials, dependent vowels and prosodic signs. U+1031 is logically encoded after the base consonant although rendered to its left.

Kinzi is U+1004 U+103A U+1039 before the following base consonant. It is a rendering form, not a separate encoded character.

Canonical normalization can reorder some U+103A/U+1037 sequences; canonically equivalent inputs must be treated as linguistically equivalent.

Myanmar ordinary word boundaries are not represented by ordinary spaces; U+200B may mark a word-break opportunity.


## Executed parser coverage audit — Unicode 17.0 Table 16-4 — 2026-11-14

The project parser's common Modern Burmese structural order is now tested through a shared Python/browser projection. The projection records source code points, onset, kinzi presence, conjuncts, medial IDs, dependent-vowel IDs, inherent-vowel state, coda marker/function, tone-mark class and structural status. It deliberately does not infer phonetic values.

The regression set includes all four medials and selected combinations, subjoined consonant, kinzi-final nasal, all dependent-vowel signs in the project inventory, medial-ya + ASAT, dependent-vowel + ASAT, and canonical reordering of ASAT after dot below. U+1031 remains logically encoded after the consonant even though it is rendered to the left. The parser preserves unsupported Myanmar-block characters as unsupported rather than treating them as ordinary passthrough.

Unicode 17.0 §16.3 and Table 16-4: https://www.unicode.org/versions/Unicode17.0.0/core-spec/chapter-16/. The specification explicitly notes that canonical normalization can reorder U+103A ASAT after U+1037 dot below and implementations should treat the orders as fundamentally the same text.

Coverage remains PARTIAL: this audit does not claim all legal/illegal orthographic permutations, or the extended conventions of Shan, Mon, Karen, Khamti, Pali or Sanskrit, are implemented. Those require language-specific inventories and should not be forced into the Modern Burmese parser.


## Unicode 18.0 Myanmar block inventory

The project now pins a generated inventory from the Unicode 18.0.0 UCD for all four Myanmar-related blocks:

| Block | Range | Code points |
|---|---:|---:|
| Myanmar | U+1000–U+109F | 160 |
| Myanmar Extended-B | U+A9E0–U+A9FF | 32 |
| Myanmar Extended-A | U+AA60–U+AA7F | 32 |
| Myanmar Extended-C | U+116D0–U+116FF | 48 |
| **Total** | | **272** |

The inventory records 243 assigned and 29 unassigned/reserved code points. Unicode 18.0's `Script=Myanmar` property has 51 ranges covering exactly those 243 assigned code points, with no Myanmar-script ranges outside these four blocks. Of the assigned code points, 59 are currently classified as Burmese core structural components (35 consonants, 7 independent vowels, 9 dependent vowel signs, 4 medials, 2 prosodic marks, asat and virama); 16 Myanmar digits/punctuation/symbols are explicitly non-phonological passthrough; 168 other assigned Myanmar-script code points are recognized as Myanmar but remain outside the selected Burmese phonological inventory. Independent vowels have provisional phonemic IPA candidates, not canonical phonetic IPA.

The machine-readable matrix is `data/burmese/grapheme_coverage.csv`; provenance and UCD source blob identifiers are in `data/burmese/grapheme_coverage_manifest.json`. Regenerate it with `scripts/generate_grapheme_coverage.py` after downloading the three pinned UCD 18.0.0 files from [Unicode's UCD release](https://www.unicode.org/Public/18.0.0/ucd/). The generator verifies the exact source blob hashes. This inventory distinguishes Unicode block recognition from Burmese phonological support: being in a Myanmar block never licenses an invented IPA value.
