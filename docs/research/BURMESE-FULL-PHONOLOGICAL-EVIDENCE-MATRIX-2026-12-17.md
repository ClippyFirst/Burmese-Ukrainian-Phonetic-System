# Burmese full phonological evidence matrix — 2026-12-17

## Purpose and interpretation

This document consolidates the repository's existing source-backed evidence into a single, inspectable matrix. Its machine-readable companion is `data/burmese/full_phonological_evidence_matrix.csv` (38 rows, 15 dimensions). It is a **complete map of the currently registered evidence and its limits**, not a claim that every phonological combination has been empirically observed.

The user's available scope excludes new audio access and independent annotators. Therefore the matrix does not invent missing lexical forms, IPA, measurements, tone labels, or Ukrainian outputs. All rows keep `runtime_status=WITHHELD`. Existing bounded runtime candidates elsewhere in the repository are not generalized by this consolidation.

### Coverage vocabulary

| Status | Meaning |
|---|---|
| `SOURCE_SCOPED_ATTESTED` | A named source explicitly supports this bounded structural or distributional claim. |
| `SOURCE_SCOPED_PARTIAL` | Some evidence exists, but the interaction or lexical distribution is incomplete. |
| `PROFILE_LIMITED` | The result is tied to a restricted speaker, dialect, elicitation or sentence context. |
| `ORTHOGRAPHIC_ONLY` | Script structure is documented; phonological value is not thereby established. |
| `COMPETING_ANALYSIS` | A published analysis is recorded but is not project consensus. |
| `NOT_COVERED` | The requested joint cell is not observed in available source material. |

## 1. Coverage inventory

| Dimension | Rows | What is represented |
|---|---:|---|
| Syllable structure | 2 | Major/minor syllable templates and restrictions |
| Onset | 4 | Simple and CG onset classes, segmental register, minor onset restriction |
| Onset × prosody | 1 | Major-to-minor onset reduction |
| Medial | 6 | YA/RA/WA/HA, multiple orthographic medials, glide realization |
| Rime | 3 | Green's 50-rhyme register, source vowel inventory and orthographic vowel-sign entry |
| Coda | 3 | /N/, /ʔ/, and orthographic final markers |
| Coda × tone | 1 | Nasal-rhyme tone restriction |
| Rime × coda | 4 | Diphthongs, mid vowels, schwa and closed-syllable alternation |
| Tone | 1 | Traditional four-way analysis |
| Tone × phonation | 2 | Duan & Zhu's competing eight-category modal/breathy analysis; Gruber & Feizollahi's limited five-vowel × four-register cue study |
| Tone × onset | 1 | Ni (2025) onset-conditioned F0 result |
| Phonation | 3 | Creaky, breathy and voiceless-sonorant spread-glottis evidence |
| Prosody | 4 | Minor syllable position, isolation/sentence frames, induced creaky tone |
| Profile | 2 | Standard/southern cue weighting and historical/dialectal medial differences |
| Full cross-dimension | 1 | Explicitly uncovered lexical cross-product |

The creaky and breathy evidence rows are counted under `phonation`, not as separate `tone × phonation` interaction rows.\n\nCoverage statuses across 38 rows: 14 source-scoped attested, 13 source-scoped partial, 6 profile-limited, 2 orthographic-only, 2 competing analyses, and 1 not covered. These counts describe matrix rows, not the percentage of Burmese phonology known.

## 2. Structural and segmental baseline

- Green's major syllable is represented as `C(G)V((V)C)`; major syllables may have simple C or complex CG onsets.
- Green's minor syllables are schwa-only, open, toneless, simple-onset and non-final in the described foot analysis. Reduction of a major syllable may delete the second member of a complex onset when it becomes minor.
- The repository's `ipa_onsets.csv` contains 29 grapheme-to-source-IPA entries with mixed statuses. These are source-backed registry entries, not an independently adjudicated complete lexical onset inventory. The conflict between Green's /s/ and LREC 2020's /tʃ/ treatment of စ remains visible.
- `ipa_vowels.csv` contains 12 vowel-related entries with established, analysis-dependent or context-dependent status. It does not amount to a complete lexical vowel × coda × tone table.
- The Unicode vowel-sign and final-marker registries are orthographic inventories. U+103A asat, U+1036 anusvara, U+1038 visarga and kinzi must not be treated as interchangeable phonological codas.

## 3. Medials and onset interactions

The matrix separates:
1. **Unicode/script facts:** four basic medial signs and documented multiple-medial sequences.
2. **Phonological onset clusters:** Green's CG onset class and Watkins' /j,w/ glide observations.
3. **Source-scoped modern candidates:** Ishida's YA/RA palatalization, WA open/closed behavior and exact HA combinations.
4. **Historical/dialectal analyses:** Written Burmese, Rangoon and regional reflexes.

YA and RA cannot be assigned a universal /j/ or /r/ value solely from their grapheme names. WA has a narrowly described /w/ open-syllable versus /ʊ/ closed-syllable distinction. HA evidence is exact-sequence/context dependent. Two- and three-medial spellings remain orthographic-only unless an exact source supplies phonological behavior. Historical -r-, -y-, -w- and -h notation is not silently mapped to modern Unicode signs.

## 4. Rime, coda and vowel interactions

Green's 50 major-rhyme records remain a separate four-way source analysis:
- 14 low, 14 high, 14 creaky and 8 checked rows;
- 21 open, 21 nasal /N/ and 8 glottal /ʔ/ rows;
- 21 CV, 13 CVC and 16 CVVC shapes;
- /i,u,a,ei,au,ou/ have 7 rows each; /ɛ,ai/ have 4 each.

The table has no accompanying lexical word list, onset/medial cross-product or prosodic-position token data. Its transcription is retained as source notation; no IPA values are inferred into the structured register.

Source-scoped distributional constraints:
- /N/ is a placeless nasal coda; Green describes preceding-vowel nasalization and approximate place realization conditioned by monophthong versus diphthong.
- /ʔ/ is a segmental glottal coda associated with checked syllables in the four-way analysis; it is not synonymous with creaky phonation.
- Nasal rhymes allow low, high and creaky categories in Green's analysis; checked is excluded there.
- Diphthongs /ei, ai, ou, au/ occur in closed syllables in Green's distribution.
- The cited /e, o, ɔ/ mid monophthongs occur only open; /ə/ is open or before /ʔ/, but not /N/.
- Mooney & Repetti-Ludlow's closed-vowel alternation is a distinct, tone-independent sonority-based proposal from a one-speaker experimental sample. It is not merged into Green's inventory.

## 5. Tone, phonation and prosody

Do not average or collapse the competing accounts.

**Traditional four-way analysis (Green):** low, high, creaky and checked categories; pitch, phonation, duration and vowel quality contribute. Checked is constrained by the coda environment in the source account.

**Eight-category double-register proposal (Duan & Zhu, 2025):** four modal-voiced categories and four breathy-voiced lower-register categories from five mixed-region speakers and 694 valid tokens. This is a competing author analysis, not a project consensus or a token-level lexical crosswalk.

**Onset-conditioned F0 (Ni, 2025):** four Yangon-origin Burmese-English bilingual speakers in a restricted /ʔə/ + open /a/ carrier-sentence frame. Reported coefficients: /b–p/ β=2.46, p=.036; /g–k/ β=2.98, p=.011; /s–z/ β=3.84, p=.001; /d–t/ β=1.88, p=.108. This does not establish a lexical tone rule, general onset voicing rule, coda interaction or broad prosodic model.

**Mooney & Repetti-Ludlow (2021):** one native Yangon speaker; open CV, nasalized CVN and killed CVʔ elicitation; isolation and phrase-medial declarative, contrastive-focus and polar-question frames. In isolation, duration and voice-quality measures distinguished the source's four categories while F0 did not distinguish all four jointly; selected pairwise F0 effects were reported. In sentence contexts, pitch remained significant and duration distinctions were largely neutralized. No complete item × coda × tone × context table is available.

**Other phonation evidence:** Repetti-Ludlow's restricted voiceless-sonorant study reports a separately segmented spread-glottis period in 78% of target tokens; this is not vowel breathiness or an eight-tone register. Kurabe & Lee (2025) use four speakers, open syllables and voiced onsets only; their preliminary sentence-level H1*-H2* results do not settle the role of phonation in tone categories. Tian's induced creaky-tone description is optional and conditioned by syntax, pragmatics and prosodic-word domains.

## 6. Explicitly unknown cells

The matrix does **not** contain a complete matched lexical table for:

`speaker × lexical item × onset × medial × vowel/rime × coda × tone × phonation × prosodic position/context`.

In particular, no available source jointly supplies:
- all base consonants × YA/RA/WA/HA × rimes;
- every vowel × /N/ or /ʔ/ × tone category;
- tone × phonation × coda × phrase position for the same items and speakers;
- complete lexical identities, speaker IDs, repetitions and token-level acoustic measurements across these factors;
- independent, adjudicated IPA for held-out items.

The Mozilla Data Collective and VOA Myanmar Voices entries remain candidate corpus metadata only. They do not provide accessible, verified speaker-linked phonetic labels for this work. The user has explicitly stated that new audio and independent-annotator access are unavailable. These cells therefore remain unknown/blocked rather than guessed.

## 7. Engineering and linguistic status

- **DONE_VERIFIED:** consolidate the currently available source claims into a 38-row, 15-dimension machine-readable matrix; source IDs and evidence locators are checked by tests.
- **BLOCKED:** the empirical full phonological cross-product. The matrix is complete as an evidence/uncertainty map, not as a complete observed Cartesian grammar.
- **WITHHELD:** all new matrix entries at runtime. No IPA, tone classifier, Ukrainian adaptation or generated pronunciation is enabled by this documentation work.
- **DEFERRED:** independent IPA gold. No user-provided access exists; do not reopen this workstream unless access changes.

The matrix complements rather than replaces `medial_evidence_matrix.csv`, `onset_cluster_evidence.csv`, `rime_prosody_evidence.csv`, `phonological_rules.csv`, `phonotactics.csv`, `green-1995-major-rhymes.json` and the source/claim registries. It is a consolidated index across those sources, not a new source of phonetic facts.

## Ni (2025) onset-conditioned F0 evidence

The single **tone × onset** row is now linked to detailed evidence row `NI25-BIDIRECTIONAL-ONSET-F0-001` and claim `CLM-NI2025-BIDIRECTIONAL-ONSET-F0-001`.

Ni reports anticipatory and carry-over F0 perturbation in a restricted disyllabic `/ʔə/ + /a/` carrier-sentence task with four Yangon-origin Burmese–English bilinguals and four onset-voicing pairs. Three pair contrasts are significant; `/d–t/` is not. This is a bounded phonetic F0 observation, not a new lexical tone, general sandhi rule, isolated IPA value or Ukrainian mapping. Runtime remains `WITHHELD`.

The paper calls `/b–p/` the largest effect although the listed coefficient is numerically largest for `/s–z/`; prose classifier accuracies also differ from diagonal accuracies calculated from the displayed confusion matrices. Both reporting caveats remain explicit in the source-linked record.


## Addendum — Gruber & Feizollahi (2006) vowel/register cue experiment

A newly registered abstract-level study adds a narrow **five vowel qualities × four source-described register categories** acoustic design slice. Four speakers produced 20 words (5 vowel qualities × high, low, creaky and killed registers), with five consecutive repetitions in a frame sentence surrounded by low-register syllables. The abstract reports F0 sampling at vowel quartiles and peaks/valleys, plus H1-H2 spectral slope from a 50-ms FFT window. Pitch height and timing differed consistently across registers; spectral slope did not differ significantly. [DOI 10.1121/1.4786672](https://doi.org/10.1121/1.4786672).

**Evidence boundary:** this is a conference abstract, not a full-text or audio review. It does not identify the speakers' dialect, lexical items, coda/medial environments or token-level measurements. It therefore supports a source-scoped partial cue-design record only; it does not establish a Yangon-specific rule, a four-way classifier, lexical IPA, or a resolution of the competing four- versus eight-category analyses. Runtime remains WITHHELD.


## Exact-main reconciliation — 2026-12-18

The Gruber & Feizollahi (2006) source-scoped partial row is included in the canonical inventory. The machine-readable matrix now contains **38 rows × 15 dimensions**, and the rime/prosody ledger contains **24 records**. All 38 matrix rows and all 24 rime/prosody records remain `runtime_status=WITHHELD`; the additional row does not authorize a new runtime rule or lexical IPA value.

Verified current `main`: `074c1c4e5e37c028d677a13bcf43873f20dbdd06`. Exact-main Tests [50179370096](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50179370096) and Pages build/deployment [50179370014](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50179370014) both completed successfully on that SHA. This verifies engineering and deployment only; independent IPA gold remains 0 and pronunciation accuracy remains NOT_ASSESSED.
