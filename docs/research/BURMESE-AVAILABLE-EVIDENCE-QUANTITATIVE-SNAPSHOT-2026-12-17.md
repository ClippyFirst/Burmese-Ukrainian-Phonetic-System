# Burmese available-evidence quantitative snapshot — 2026-12-17

This note extracts the coverage already present in the repository's source-linked registers. It does not add a new source, fill a missing phonological cell by analogy, or convert source notation to project IPA.

## 1. Green (1995): all 50 published major-syllable rhyme rows

Input: `data/burmese/green-1995-major-rhymes.json`, Table (25), printed p.10.

| Dimension | Count in the 50 source rows | Interpretation |
|---|---:|---|
| Underlying rime group /i/ | 7 | low, high, creaky open/nasal, checked |
| /u/ | 7 | same source-defined pattern |
| /a/ | 7 | same source-defined pattern |
| /ɛ/ | 4 | three open + checked; /ɛN/ is explicitly an accidental gap |
| /ai/ | 4 | closed-only diphthongal surface rows |
| /ei/ | 7 | three open allophones + checked + three nasal |
| /au/ | 7 | three open allophones + checked + three nasal |
| /ou/ | 7 | three open allophones + checked + three nasal |
| **Total** | **50** | major syllables only; no lexical wordlist |

Cross-cutting counts:

| Dimension | Source-row count |
|---|---:|
| Low | 14 |
| High | 14 |
| Creaky | 14 |
| Checked | 8 |
| Open CV | 21 |
| Nasal-coda /N/ | 21 |
| Glottal-coda /ʔ/ | 8 |
| Long open surface quantity | 21 |
| Short closed surface quantity | 29 |

Important interpretation:
- The table is a phonological analysis assembled from descriptive sources, not a new controlled speaker sample.
- It contains no lexical items, onset or medial cross-product, or tone-by-prosodic-position measurements.
- The /ɛN/ absence is marked by Green as an accidental gap, not a categorical prohibition.
- Open [ɛː] remains underlyingly ambiguous between /ɛ/ and /ai/ in the source analysis.
- Green's four-way categories are not collapsed into Duan & Zhu's eight-category modal/breathy proposal.
- Every row retains source notation and null project IPA; the 50-row coverage is not a 50-word lexical corpus or runtime rule.

## 2. What the other existing Burmese studies contribute

| Source already registered | What is actually available | Dimensions not supplied by that source |
|---|---|---|
| Repetti-Ludlow (2023), medial HA production | Nine speakers; four exact HA onset forms; /a/ nucleus; high/low tone; phrase-medial targets; separately segmented spread-glottis period in 78% of voiceless-sonorant tokens | Full onset inventory, all medials, multiple rimes, full tone/phonation × prosody grid |
| Ni (2025), PR #237 | Four Yangon-origin speakers; /ʔə/ and /a/ carrier design; four onset pairs; pairwise onset-F0 evidence, including a non-significant /d–t/ comparison | Full rime/coda inventory, lexical tone assignment, connected-speech generalization |
| Mooney & Repetti-Ludlow (2021), PR #238 | One native Yangon speaker; open oral CV vs closed nasalized CVN vs closed oral killed CVʔ; isolation and phrase-medial declarative/focus/question conditions; duration, voice-quality and F0 cue findings | Multi-speaker distribution, formant measurements, complete stimulus/token tables, full coda × tone × context cross-tabulation |
| Duan & Zhu (2025), PR #238 | Five mixed-region speakers (two Yangon, two Taunggyi, one Mandalay region); 89 words; 694 valid tokens; proposed four modal-voiced plus four breathy-voiced categories | Lexeme-level token cross-tabulation over medial, onset, rime/coda and prosody; perceptual adjudication; project consensus |
| Green (1995) | 50 major-syllable rhyme rows; source's four-way analysis | Speakers, lexical items, onset/medial, prosody and measured acoustics |

These are complementary but non-commensurate evidence slices. They cannot be multiplied into a complete cross-product because the studies differ in speaker populations, source conventions, elicitation tasks, lexical sets and dependent variables.

## 3. Current completion ledger

| Work item | Status | Evidence available now | Acceptance still unmet |
|---|---|---|---|
| Green major-rhyme table extraction | DONE_VERIFIED | 50 source rows, schema and row-level tests; count distribution pinned by regression tests | Does not itself complete the Burmese system |
| Source-scoped onset-F0 evidence (Ni 2025) | DONE_VERIFIED as a bounded source record | PR #237; four speakers and controlled onset/carrier design | No general tone or surface-IPA rule |
| Mooney 2021 rhyme/prosody evidence | DONE_VERIFIED as a bounded source record | PR #238; one-speaker coda/tone/context observations | No multi-speaker or full lexical cross-tabulation |
| Duan & Zhu eight-category evidence | DONE_VERIFIED as a source-scoped competing analysis | Five speakers, 89 words, 694 valid tokens | No adjudication against the traditional four-way analysis |
| Medial HA acoustic observation | DONE_VERIFIED as a bounded source record | Nine speakers, four forms, 78% separate spread-glottis-period observation | No full medial inventory or all-rime interactions |
| Full medial × onset × rime/coda × tone/phonation × prosody | PARTIAL | Independent source slices above | Matched lexical/token data across all dimensions, with source/profile metadata and held-out negative cases |
| Independent IPA gold | TODO / BLOCKED BY EVIDENCE | No eligible independently adjudicated gold items; engine smoke outputs exist only | Blind dual annotation, adjudication and held-out set |

## 4. Rules for using the existing evidence

1. Preserve Green's source notation and four-way analysis as one source model.
2. Preserve Duan & Zhu's eight-category proposal as a separate, source-specific competing model.
3. Treat /N/, orthographic ASAT, surface nasalization and place approximation as distinct typed concepts.
4. Treat killed /ʔ/ as a coda-bearing category; do not collapse it into a tone mark or a generic checked label.
5. Treat Mooney's sentence-frame effects as context-conditioned acoustic evidence, not a general sandhi rule.
6. Treat Ni's onset-F0 coefficients as an onset-conditioned experiment, not a lexical tone-to-IPA mapping.
7. Do not use candidate corpora, raw G2P outputs or model benchmark scores as phonetic gold.

**Result:** the existing materials now yield a complete descriptive count of Green's published 50-rhyme table and a clearer cross-study coverage ledger. The Burmese phonological system remains PARTIAL; no unsupported IPA, tone rule, medial mapping or Ukrainian adaptation is enabled.

## 5. Newly identified Burmese G2P software candidate: Epitone 0.1.0

PyPI advertises `BurmeseG2P` with four tones, medials, phonation, Chao tone marks and NFD output; package metadata says MIT, Alpha and 2026-11-25 release. Both wheel and source distribution lack PyPI provenance attestations. The public description does not disclose Burmese rule/data lineage, dialect profile, held-out set or accuracy. Source download was unavailable and no execution was performed. Registered as a candidate only; integration is BLOCKED pending source review and reproducible profile-scoped comparison. It is not independent IPA gold.
