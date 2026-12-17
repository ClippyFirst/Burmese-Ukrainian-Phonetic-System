# Burmese vowel × medial × checked-syllable × prosody evidence matrix — 2026-11-01

**Profile:** Modern Standard Burmese is the initial target, but historical analyses, dialects and competing phonological conventions remain separate. This matrix records published analyses; it is not an adjudicated lexical corpus.

## 1. Syllable and rhyme baseline — Green

Antony Green, “Word, Foot, and Syllable Structure in Burmese” (revised from the 1995 Cornell Phonetics Laboratory paper), [full text](https://roa.rutgers.edu/files/551-1002/551-1002-GREEN-0-1.PDF), provides an inspectable model.

| Dimension | Green's analysis | Locator | Implementation consequence |
|---|---|---|---|
| Major syllable | Obligatory onset; C(G)V((V)C); 50 listed major-syllable rhymes | §§1.1–2 | Do not infer a vowel from orthography alone |
| Major-syllable tones | Low, high, creaky, checked | §1.1 | Retain as one four-way analysis |
| Nasal rhymes | Only low, high and creaky; checked excluded | §1.1 | No unrestricted tone × nasal-coda cross-product |
| Coda | Placeless glottal stop /ʔ/ or placeless nasal /N/ | §§1.2, 2.2 | Keep place assimilation and phonological coda separate |
| Diphthongs | /ei, ai, ou, au/ require a closed syllable | §2.2 | Do not accept these as open-syllable outputs in this analysis |
| Mid monophthongs | /e, o, ə/ occur only in open syllables in the described distribution | §2.2 | Add negative tests for closed forms |
| /ə/ distribution | Open syllable or before /ʔ/, but not before /N/ | §2.2 | Coda-specific rule |
| Vowel length | Not contrastive in Green's analysis; major syllables are bimoraic | §2.1 | Distinguish phonemic length from duration/weight |
| Duration | Checked < creaky < low < high in rhyme duration | §2.1 | Tone/phonation can condition duration without creating length contrast |
| Minor syllable | Schwa only; open, toneless, simple onset, non-final | §3 | Do not assign major-syllable tone or coda |

## 2. Competing accounts

| Source | Claim | Status |
|---|---|---|
| Green (1995/revised chapter) | Four-way low/high/creaky/checked analysis with major/minor syllables | SOURCE_ANALYSIS |
| Mooney & Repetti-Ludlow (2021), [CC BY 4.0](https://doi.org/10.3765/plsa.v6i1.4900) | Two acoustic experiments with one female native Yangon consultant; duration/voice quality distinguish four tones in isolation, F0 distinguishes selected pairs; in sentential contexts duration largely neutralizes and pitch remains robust. Vowel alternations are argued to be coda/sonority-conditioned, not tone-driven. Four surface categories retained; killed H→HL with coda and creaky HL are hypotheses, not settled analysis. | PEER_REVIEWED_COMPETING_ANALYSIS; narrow one-speaker sample |
| Duan & Zhu (2025), [publisher record](https://doi.org/10.1075/lali.00203.dua) | Full text proposes eight yin/yang tone categories across modal and lower/breathy registers; five mixed-region speakers (two Yangon, two Taunggyi, one Mandalay region), 89 words and 694 valid tokens; reports T1/T3 speaker variation | PEER_REVIEWED_COMPETING_ANALYSIS; full text inspected, no audio accessed; mixed-region sample, not Yangon-only |
| Repetti-Ludlow (2023), [Phonetica DOI](https://doi.org/10.1515/phon-2022-0026) | Voiceless sonorants show spread-glottis/turbulent cues; duration, F0 and following-vowel excitation contribute | CONSONANT_PHONATION_EVIDENCE, not vowel-tone inventory |
| LREC 2020, [paper](https://aclanthology.org/2020.lrec-1.777.pdf) | Reports 34 consonants, seven basic vowels, schwa, four diphthongs and four tone categories; tone cues include pitch, contour, length and phonation | SYSTEM_DESCRIPTION, not gold data |

### Sentence-level phonation evidence: Kurabe & Lee (2025)

Kurabe and Lee, “Breathy Phonation in Burmese: A Preliminary Study,” *Proceedings of the 39th General Meeting of the Phonetic Society of Japan* (2025), pp. 19–22, report a controlled sentence-production study that adds evidence about the interaction of tone, phonation and prosodic context.

| Design/result | Source-reported detail | Scope boundary |
|---|---|---|
| Participants | Four Burmese speakers, two women and two men; participants came from Burmese-speaking cities and were residing outside Myanmar | Small sample; the paper does not establish a Yangon-only or nationally representative profile |
| Materials | 32 target sentences forming 16 minimal pairs that differ in tone; each sentence contains four monosyllabic words | Lexical coverage is small and sentence-frame specific |
| Segmental controls | Only open syllables with voiced onsets; aspirated onsets explicitly excluded | Does not test checked /ʔ/, nasal /N/, medial combinations or aspirated-onset interactions |
| Tokens | 1,024 vowel tokens (4 target vowel positions × 32 sentences × 2 repetitions × 4 speakers) | Token count is not a lexical inventory size |
| Measures | Praat f0 and duration; VoiceSauce H1*-H2* spectral tilt sampled at 10 ms intervals | Acoustic measurements, not IPA adjudication |
| H1*-H2* result | L/H tone changes did not produce a spectral-tilt shift in V1–V3; the final vowel often had breathy trailing-off | Does not establish that phonation never contrasts lexically; it shows limited sentence-context realization in this experiment |
| Speaker-group result | Mean H1-H2 across vowels: female 10.52, male 4.16 | The authors interpret the group difference as greater breathiness among female speakers; do not turn it into a language-wide gender rule |
| Tone result | Authors report that f0 plays a reduced role in sentence-level tone production; whether phonation distinguishes tonal categories requires follow-up | Supports context-sensitive caution, not a new four/eight-tone inventory or a deterministic phonation decoder |

This study is useful counter-evidence against assuming that citation-form tone/phonation cues transfer unchanged into sentences. It does not resolve the traditional four-tone vs. eight-category/two-register dispute: it tests a small set of open syllables in a sentence frame, and its authors explicitly leave the phonation contribution to tonal categorization for future research. No source audio was accessed.

**Implementation boundary:** register this as sentence-level experimental evidence only. Do not add tone or phonation rules, alter IPA labels, or infer coda/medial combinations from this study. It strengthens the need for prosodic-context metadata and multi-speaker evidence while leaving the full cross-product PARTIAL/BLOCKED.

Do not average four- and eight-tone inventories. Keep source terminology, speaker variety and phonetic evidence separate pending specialist adjudication.

## 3. Medials: orthographic sequence is not phonological value

| Written structure | Established | Unresolved |
|---|---|---|
| Medial ya | Unicode defines encoding/ordering; Green allows glide-bearing onsets | Modern Standard Burmese distribution and realization by base consonant |
| Medial wa | Script sequence is structurally represented; Green allows glide-bearing onsets | Whether each occurrence is /w/, part of the rhyme or context-specific |
| Medial ra | Orthographic/stacking history must be retained | Modern phonemic status, dialectal reflexes and phonetic value |
| Medial ha | Orthographic category must be parsed separately | Segmental aspiration vs register/phonation effect by environment |
| Multiple medials | Unicode stack/ordering validity is an orthographic fact | Phonological legality and lexical status require attested examples |

LREC 2020 describes the abugida, stacking, vowel/tone marks and asat/virama; Unicode describes encoding. Neither justifies mapping every written medial one-to-one to an IPA segment.

## 4. Checked syllables and vowel × coda matrix

| Rhyme environment | Green analysis | Status |
|---|---|---|
| Open major syllable | Bimoraic vowel; four tone categories | SOURCE_ANALYSIS |
| Nasal coda /N/ | Low/high/creaky only; placeless nasal | SOURCE_ANALYSIS |
| Checked coda /ʔ/ | Checked tone possible; placeless coda | SOURCE_ANALYSIS |
| Diphthong + /N/ | Permitted in listed rhyme inventory | SOURCE_ANALYSIS |
| Diphthong + /ʔ/ | Permitted in listed rhyme inventory | SOURCE_ANALYSIS |
| Diphthong with no coda | Not permitted in Green's analysis | SOURCE_ANALYSIS |
| /e,o,ə/ + coda | Not permitted for the described mid monophthongs | SOURCE_ANALYSIS |
| /ə/ + /N/ | Not permitted in the described distribution | SOURCE_ANALYSIS |
| Minor schwa + coda/tone | Not permitted | SOURCE_ANALYSIS |

Keep separate: (a) segmental checked coda /ʔ/, (b) creaky phonation, and (c) lexical tone/register. Do not collapse these into one IPA feature.

## 5. Runtime acceptance criteria

1. Every vowel rule cites a source and identifies phonemic, phonetic, orthographic or historical status.
2. Every medial rule specifies base consonant, written medial sequence, profile and source locator.
3. Every coda rule distinguishes /ʔ/, /N/, orthographic asat and other final signs.
4. Tone, register and phonation remain separately typed; broad vs narrow IPA is explicit.
5. Add positive and negative tests for each accepted vowel × coda cell.
6. No deterministic output changes until independent expert annotations cover the relevant cell and Python/browser implementations agree.

**Status:** PARTIAL. Green supplies an inspectable rhyme model, but modern dialect, medials and newer register analyses remain unresolved. Independent expert gold = 0. No IPA labels or unsupported rules were added.


## 6. Consonantal phonation and voiceless sonorants

Green's 2002 analysis (also published as a 2005 chapter) argues that the contrast between voiced and voiceless sonorants is probably [spread glottis], i.e. phonological aspiration, rather than simply [voice] (Green §1.2, pp. 4–5). This is a consonant-level laryngeal contrast and must remain distinct from vowel breathiness or a lower register.

Repetti-Ludlow (2023), [full text](https://d-nb.info/1311139060/34), supplies an acoustic test but has a narrow sample:

| Design/result | Evidence |
|---|---|
| Target sonorants | /w, w̥, l, l̥, ŋ, ŋ̥, m, m̥/ |
| Prosodic controls | monosyllabic minimal pairs, high and low tones, one nucleus vowel /a/ |
| Position | phrase-medial tokens only |
| SG realization | spread-glottis gesture in 78% of voiceless-sonorant tokens; no SG gesture in 22% |
| Strong cues | SG duration, sonorant F0 and duration, strength of excitation in following vowel |
| Limitation | does not test all six voiced/voiceless sonorant pairs, all vowels, all tones or all syllable positions |

The paper therefore supports a typed distinction between phonemic voicelessness and its variable phonetic realization; it does not justify turning every voiceless sonorant into a fixed aspirated sequence in all contexts.

## 7. Source reconciliation and licensing

- Green (2002) is the October 2002 ROA paper; Green (2005) is the published chapter in *Studies in Burmese Linguistics*, pp. 1–25. Both are the same research line; cite the exact edition used.
- LREC 2020 is CC BY-NC. Its phonological description is usable as research evidence, but its corpus and resource package must not be copied into a commercial project without a separate rights review.
- Duan & Zhu (2025) is an open-access CC BY 4.0 article. The full text was inspected: it proposes eight yin/yang tone categories across modal and lower/breathy registers; §1.2 reports five speakers from Yangon, Taunggyi and the Mandalay region, 89 items and 694 valid tokens; §5.3 reports speaker variation, especially T1/T3. No audio was accessed. This remains a competing author analysis, not project consensus.
- Repetti-Ludlow (2023) is a production study of a restricted subset of sonorants and contexts, not a general register or tone study.


## 8. LREC 2020's explicit open/closed vowel partition

The LREC 2020 paper gives a second, distinct inventory following Watkins (2000/2001). It should not be merged silently with Green's 50-rhyme analysis.

| Set | Distribution | Reported inventory | Evidence locator |
|---|---|---|---|
| Open, non-nasal set | Orthographically open syllables, not nasalized | Eight vowels including /ə/ | LREC 2020 §4.3, pp. 6331–6332 |
| Closed/nasal set | Nasalized syllables or syllables closed by /ʔ/ | Four vowels; /ɛ/ and /a/ overlap with the first set, while /ɛ/ is restricted to non-nasalized syllables | LREC 2020 §4.3 |
| Diphthongs | Only in the second set | Four diphthongs; must be closed by /ʔ/ or placeless /N/ | LREC 2020 §4.3 |
| Tone categories | Low, high, creaky, checked | Four categories | LREC 2020 §3 |
| Checked tone | Always has final /ʔ/; unavailable with nasal rhymes | Segmental coda + tone interaction | LREC 2020 §4.3 |

LREC 2020 explicitly describes tone cues as pitch, contour, length and phonation type. It also describes 34 consonants. This is a system-description/G2P analysis, not an independent gold dataset.

## 9. Rights boundary for LREC 2020 resources

The paper states that the authors' in-house Burmese speech corpora and segmentation corpus are not in the public domain (pp. 6328–6330). The article itself is CC BY-NC, but that does not grant redistribution rights to the underlying speech data. Do not copy or train on the in-house speech corpus. The Google language-resource grammar/code must be rights-reviewed separately from the speech data; the project does not import either as production assets in this change.


**Extraction limit:** Green's 50-rhyme table is present in the source PDF, but the available text extraction corrupts several IPA symbols and tone marks. This pass records the table count and the source's explicit phonotactic restrictions, but does not reconstruct all 50 entries from corrupted OCR. A page-image/manual linguistic transcription is required before turning the table into machine-readable rows.


## Full-text primary-source reconciliation — 2026-11-14

### Thu et al. (2016), WSSANLP — benchmark interpretation

The full paper confirms 25,300 Myanmar Language Commission dictionary words: 25,000 training items, three 100-word open test sets, and a separate 100-word closed test sampled from training. PER is phoneme-level Levenshtein after syllable alignment. Best open-set values are WFST 14.7 (Open1), 11.4 (Open2), and 15.7 (Open3, tied with CRF); PBSMT reports 16.1/13.1/22.0 and is described by the authors as best overall in manual evaluation, especially tone. The closed-set zero-error results are not held-out evidence. The paper's phone strings are romanized transcription, not project IPA. These figures are historical source-specific benchmark results, not accuracy estimates for this repository.

### Oo et al. (2020), LREC — grammar and inventory

The paper describes a Thrax grammar compiling to a weighted OpenFst transducer: Myanmar Unicode input, IPA phone output, 195 states and 2,966 arcs, with 139 input-side and 263 output-side epsilon transitions. It reports 88 phone symbols (34 consonants, 54 vowels), context-conditioned open and nasalized/glottally-closed vowel sets, four diphthongs, and four tone categories (low, high, creaky, checked). The paper's `/N/` notation is source-specific and not automatically a project decision about surface nasal consonants versus vowel nasalization. Counts and architecture are paper-reported, not independent current-build measurements. The in-house speech/segmentation corpus is explicitly not public domain; it is not imported.

### Hlaing (2014) — orthographic segmentation, not G2P

The full text reports 11,732 tested words and 99.93% word-level orthographic syllabification accuracy. It contains a numerical discrepancy: the abstract and Table 6 say 32,238 syllables, while §6.1 says 32,283. Table 4's counts imply eight stacked-word errors, while the prose says nine. This measures orthographic syllable-boundary segmentation, not pronunciation or IPA. The discrepancy is now explicitly recorded in the source registry; no corrected total is guessed.

### Runtime acceptance consequence

Medials, conjuncts and kinzi remain structurally parsed but are withheld by the IPA adapter until their Yangon-profile realizations are implemented and adjudicated. The parser still exposes the structural fields. Regression probes cover `ကြွေ`, `က္ကာ`, and `င်္ဂါ`; this is conservative abstention, not a new phonological rule.


## Google WFST and primary-source closeout — 2026-11-14

The current branch's optional comparator workflow **43582075278 SUCCESS**: pinned Google grammar built with Bazel 7.4.1, symbol-table invariants passed, and 6/6 structural-only probes emitted output. The artifact was downloaded and inspected; report SHA-256 `88372233d85df73593b030ee0f91aa678fe86fd1c6d5cdc18e7c609b8eefd2c6`, zero gold, accuracy null. Epitran 1.35.3 produced six raw structural-only outputs; CRF produced 100/100 outputs with 84 source-concordant but possible train/test overlap; both artifacts inspected, no accuracy claim. The required CI on the same test-bearing SHA passed 267 Python tests + 68 subtests, 20 Node tests, and 58 Playwright tests.

Source registry closeout: **80 sources / 164 claims**. Rime ledger: **0 unadjudicated / 9 secondary equivalence / 1 conflict / 3 distinctions / 11 one-side-only / 1 special non-rime**. Independent adjudicated IPA gold remains 0. One high-severity npm vulnerability remains. PR #147 remains open/draft; PR #129 was selectively ported but left open and untouched.

## Source-scoped onset, medial and coda constraints — 2026-11-15

The project now keeps a 13-row, source-linked evidence matrix in data/burmese/onset_cluster_evidence.csv, validated by schemas/onset_cluster_evidence.schema.json and tests/test_onset_cluster_evidence.py.

| Finding | Evidence scope | Consequence |
|---|---|---|
| Obligatory onset; placeless /N/ excluded from onset; only placeless /ʔ, N/ in coda | Green 2005, pp.4-5; one source analysis | Do not infer an onset or coda phonetic value from script signs alone |
| C(G) permitted in major syllables | Green 2005, pp.1-2 | A broad C+glide template is not a complete legal cluster inventory |
| Complex onset excluded in minor syllables | Green 2005, pp.2-3 | Scoped prohibition only; never generalize to all Burmese syllables |
| Cluster tolerance at foot edge and simplification under reduction | Green 2005, pp.19-20 | Requires prosodic/morphological context; not an orthographic parser rule |
| /mj/ examples | Green 2002, §1.1 p.2 | Attests a glide-bearing analysis, not a Unicode YA/RA mapping |
| YA/RA, WA and HA correspondences | Ishida 2026, relevant medial sections | Keep palatalization, glide/rime alternatives and aspiration/fusion contextual |
| Multiple medial signs | Hlaing 2014, Table 5 p.26 | Orthographic combinations are not a sequence of independent IPA segments |
| Written Burmese and historical Rangoon inventories | STEDT Monograph 3, pp.61-66 | Keep historical and profile-specific inventories separate from modern standard Yangon |

The matrix explicitly does not assert a complete prohibited consonant-pair list. In particular, the sequences ကျ and ကြ are not marked globally prohibited: Ishida documents velar-conditioned palatalized outcomes. Every row remains WITHHELD from runtime pending profile-matched lexical/phonetic evidence. See the workpack for locators and acceptance boundaries.


## 10. Cross-source terminology matrix — phonemic category vs phonetic cue

| Term/dimension | Green 2002/2005 | Watkins 2001 | Mooney & Repetti-Ludlow 2021 | Duan & Zhu 2025 | Repetti-Ludlow 2023 | Project interpretation |
|---|---|---|---|---|---|---|
| Tone inventory | Four major-syllable categories: low, high, creaky, checked; tone-bearing unit is the foot | Describes four categories, including killed; one Rangoon consultant, broad transcription | Retains four surface categories; acoustic cues differ by context | Proposes eight yin/yang categories across modal and lower/breathy registers | Not a tone-inventory study | Keep four-way and eight-way accounts separate; neither becomes a runtime selector |
| Checked/killed | Checked category; coda analysis permits placeless /ʔ/; nasal rhymes exclude checked | Uses killed-tone terminology and describes /ʔ/ as the only modern coda | Uses killed label in examples with /ʔ/; does not license a universal merged label | Uses tone categories/register distinctions; not reducible to one coda label | Not in scope | Preserve lexical tone label and segmental coda as separate fields; do not infer one from the other outside the cited source |
| Creaky | One of four tone categories | Broad tone description | Voice-quality measures contribute to tone contrasts; creaky is a surface category | Register/phonation participates in a competing eight-way analysis | Not a vowel-tone study | A creaky tone category is not identical to a generic creaky-voice phonetic feature |
| Vowel length vs duration | Length is not phonemic in Green's analysis; major syllables are bimoraic and open vowels may be predictably longer | Broad phonetic descriptions do not establish a project-wide phonemic length contrast | Duration distinguishes categories in isolation but largely neutralizes in sentential frames | Length is one of the reported cues in the eight-category analysis | Not in scope | Keep phonemic quantity, moraic weight and measured duration as separate dimensions |
| Voiceless sonorants | Proposes [spread glottis] as the phonological contrast rather than simply [voice] | Documents /j,w/ secondary articulation; not a dedicated sonorant-phonation experiment | Not the principal target | Lower/breathy register concerns vowels/register, not proof of consonant aspiration | 78% of voiceless-sonorant tokens show SG interval; 22% do not, in a restricted phrase-medial /a/ study | Consonantal voicelessness/aspiration must not be conflated with breathy vowel register or lexical tone |
| Nasal coda /N/ | Placeless /N/; realized through preceding-vowel nasalization with approximate place conditioned by monophthong/diphthong | Source-specific coda and nasalization descriptions | Phrase-final nasal coda may lose its C-slot while nasal features remain on the vowel | Its own vowel/rhyme analysis must remain separate | Not in scope | Keep underlying /N/, orthographic ASAT, surface nasalization and place realization typed separately |
| Glide/medial | C(G) template and /mj/ examples; no one-to-one Unicode medial map | /j,w/ may surface as secondary palatalization/labialization | Not the focus | Not the focus | Not the focus | A written medial is not automatically an independent [j] or [w]; preserve onset-conditioned effects |
| Transcription convention | Broad IPA-style transcription of spoken Burmese; Written Burmese orthography transliterated separately via ALA-LC | Broad IPA based on one consultant | Experimental phonetic symbols and acoustic measures; not a complete script-to-IPA lexicon | Acoustic/phonological proposal, mixed-region sample | Acoustic measurements, restricted contexts | Keep source transcription, project IPA, phonemic notation and orthographic romanization distinct |

**Source scope:** Green 2002/2005, Watkins 2001, Mooney & Repetti-Ludlow 2021, Duan & Zhu 2025 and Repetti-Ludlow 2023 are not independent replications of one common sample or transcription convention. The table reconciles terminology and incompatible analysis levels; it does not average them or establish a consensus inventory. Duan & Zhu's full text has been inspected, but no audio was accessed. Independent adjudicated project IPA gold remains 0; no runtime or Ukrainian mapping is enabled by this matrix.


## 11. Source-scoped rime × coda × tone × phonation evidence — 2026-11-15

Added `data/burmese/rime_prosody_evidence.csv` (11 source-linked rows), `schemas/rime_prosody_evidence.schema.json`, and `tests/test_rime_prosody_evidence.py`. The rows are typed by dimension and preserve the source's scope; all are `WITHHELD` from runtime.

| Source finding | Scope and locator | Interpretation boundary |
|---|---|---|
| Diphthongs /ei ai ou au/ occur only in closed major syllables; /e, o/ are open-only in the listed analysis | Green 2005 §2.2, pp.7–8, examples (12)–(13) | Source-specific rime constraints; not a grapheme-to-IPA table |
| Nasal rhymes permit low/high/creaky but not checked in Green's four-tone account | Green 2005 §1.1, p.3; §2.4, pp.13–14 | Keep the tone category distinct from coda /N/ and glottal /ʔ/ |
| /N/ is placeless and realized through vowel nasalization, with approximate place varying after monophthongs vs diphthongs | Green 2005 §1.2, p.5 | Do not map ASAT directly to a standalone [ŋ]/[ɴ] |
| Vowel length is non-contrastive in Green's account; major syllables are analyzed as bimoraic and duration varies with tone | Green 2005 §2.1, p.7 | Moraic weight, phonemic quantity and measured duration remain separate |
| Mooney & Repetti-Ludlow describe different open vs closed vowel sets and closed-syllable centralization/diphthongization | 2021 §§2.1, 3; pp.26–31 | Their tone-independent sonority analysis is a competing account, not project consensus |
| Acoustic cue weighting differs between isolation and sentence frames | 2021 §§2.1.1–2.2.1, pp.26–28 | Citation-form duration/F0 cannot be reused as a universal sentential realization rule |
| Closed high/low/creaky tokens were nasalized and killed tokens oral in the experiment | 2021 §2.1, pp.26–27 | One-speaker experimental observation, not a universal ASAT-conditioned rule |

Mooney & Repetti-Ludlow's experiments used one female native Yangon consultant and a restricted onset/vowel set; their work is valuable profile-relevant phonetic evidence but does not constitute a complete lexical inventory or independent multi-speaker validation. The article's reported acoustic results were inspected textually; project audio was not accessed.

**Acceptance:** machine-readable source evidence and integrity tests are implemented; exact-head CI is required before marking the artifact `DONE_VERIFIED`. No IPA labels, Ukrainian correspondences, runtime phonological rules or tone-decoding behavior were added. The broader vowel × coda × tone × phonation inventory remains `PARTIAL`.


### Printed-table verification correction — Green 2005

A page-image check of Green's printed Table (9) and §2.2 (PDF pp.6–8) resolves the previously ambiguous OCR symbol: the open-only mid monophthongs are /e, o, ɔ/. The additional /ɛ/ class is allowed in open syllables and before /ʔ/, but not before /N/ (example (14)). The evidence CSV now records this as a separate twelfth row with its own source claim and regression assertion. This correction is based on the page image, not a guessed Unicode or IPA conversion.


## 2026-11-15 — expanded tone and dialect evidence

New source records and source claims were added for Gruber 2011, Tian 2018 and Dellwo & Jenny 2020. The rime/prosody evidence dataset now contains 18 source-linked rows (all `WITHHELD` from runtime), including:
- Gruber's limited Rangoon-listener/one-speaker cue-perception experiment: tone perception integrates phonation, F0 and duration; no single cue is sufficient.
- Tian's grammatical induced-creaky-tone analysis: surface realization can depend on syntax, pragmatic factors and prosodic-word context.
- Dellwo & Jenny's standard/southern comparison: different weighting of voice-quality and F0 cues across 10+10 speakers, from a conference abstract only.

These findings strengthen the requirement to keep lexical tone, phonation, duration, grammatical tone and dialect profile separate. They do not supply a redistributable pronunciation lexicon or authorize a runtime tone decoder.


## Runtime update — bounded YA/RA provisional candidate — 2026-12-15

The Python and browser phonology stages now expose a separate provisional segmental candidate for a single U+103B YA or U+103C RA medial in a non-velar onset context with one recognized vowel sign, provided no conjunct, kinzi or coda is present. The candidate is onset + /j/ + vowel, carries MEDIAL_YA_RA_DEFAULT_J and ISHIDA2026 provenance, and remains PROVISIONAL_SEGMENTAL_ONLY; canonical IPA stays null and medial remains unresolved. Velar contexts are excluded because the source reports context-conditioned palatalization; WA/HA and multi-medial combinations remain withheld. This is a bounded diagnostic preview, not a full Yangon medial rule or accuracy claim. Regression tests were added for Python and browser behavior; exact-head CI is pending.


## Bounded HA sibilant-fusion candidate update — 2026-12-15

Two exact orthographic sequences described by Ishida 2026 now receive provisional onset-fusion candidates: ရှ (U+101B U+103E) and လျှ (U+101C U+103B U+103E), both /ʃ/ in the cited descriptive account. The Python and browser adapters emit a separate PROVISIONAL_SEGMENTAL_ONLY candidate only for those exact onset+medial sequences with one recognized vowel sign and no coda/conjunct/kinzi. Canonical IPA remains null; the medial remains unresolved; the Ukrainian adapter does not treat the candidate as established. The rule is registered as MEDIAL_HA_SIBILANT_FUSION and linked to ISHIDA2026 / CLM-MED-H-001. This does not generalize medial HA or approve other sequences. Tests include negative controls; exact-head CI is pending.


## YA/RA runtime candidate — exact verification evidence — 2026-12-15

**DONE_VERIFIED (bounded provisional segmental preview):** PR [#216](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/pull/216) merged as `8ccc0f09b3a2f012e1eef49634f91f8b79ab7893`. Exact PR-head tests [49591462343](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49591462343) and Pages build [49591462311](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49591462311) passed; post-merge main tests [49592993166](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49592993166) and Pages deploy [49592993249](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49592993249) passed. Single YA/RA in non-velar contexts receives provisional /j/ only; canonical IPA remains withheld. Velar, WA/HA and other medial combinations are not inferred. Full medial coverage remains PARTIAL.


## HA sibilant-fusion runtime verification — 2026-12-15

**DONE_VERIFIED (runtime and tests):** PR [#217](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/pull/217) merged as `294c6ad829e3e0c4d6c4fdbf3ccacd10bf876585`. Exact PR-head tests [49595149170](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49595149170) and exact post-merge main tests [49595573395](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49595573395) passed. Post-merge Pages build/deploy [49595573349](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49595573349) remains in progress at the pinned WFST build stage. The /ʃ/ fused onset is provisional and limited to the two source-described sequences; no canonical IPA or general HA mapping is promoted.


## Bounded medial-WA runtime candidates — 2026-12-15

Ishida's Burmese orthography notes distinguish two context-conditioned uses of U+103D MEDIAL WA: the /w/ glide in open syllables and /ʊ/ in closed syllables when no following vowel sign is present (examples: သွား and နွမ်း). The Python and browser phonology adapters now expose only these two separately typed **provisional** candidates:

- **MEDIAL_WA_OPEN_W_GLIDE:** exactly one U+103D, exactly one recognized dependent-vowel sign, no coda, conjunct or kinzi; candidate onset + /w/ + vowel.
- **MEDIAL_WA_CLOSED_INHERENT_U:** exactly one U+103D, no dependent-vowel sign, and a written base+asat coda; candidate onset + /ʊ/. The coda itself remains unresolved and is not silently supplied.

Both carry ISHIDA2026 provenance and remain PROVISIONAL_SEGMENTAL_ONLY; canonical IPA remains null, the medial remains unresolved, and tone/phonation/quantity remain separate unresolved dimensions. No unconditional /w/ mapping, no universal /ʊ/ rule outside this environment, and no WA+HA or multi-medial composition is inferred. Full medial × onset × rime × prosody coverage remains PARTIAL.


## Exact medial-HA onset mappings — 2026-12-15

Ishida's Burmese Orthography Notes explicitly lists source-side outcomes for selected U+103E MEDIAL HA combinations. The provisional runtime table now covers these exact open-syllable onset patterns when there is exactly one recognized dependent-vowel sign and no coda, conjunct or kinzi:

- /ʃ/: ရှ, ယှ, သျှ and open-syllable လျှ;
- voiceless nasals: မှ /m̥/, နှ /n̥/, ညှ /ɲ̥/, ငှ /ŋ̊/;
- other voiceless sonorants: ဝှ /ʍ/, လှ /ɬ/.

Python and browser return the same candidate IPA, with ISHIDA2026 provenance and rule IDs. Canonical IPA remains null, and tone, phonation, quantity and profile adjudication remain unresolved. The implementation does not assign an independent /h/ to U+103E and does not generalize to arbitrary onsets or medial combinations.

Important context boundary: Ishida gives both an /ʃ/ example for open လျှ (လျှာ) and /l̥j/ for closed လျှင်. Therefore the /ʃ/ candidate is restricted to open forms; coda-bearing လျှင် remains withheld rather than being forced into /ʃ/.

The exact pair evidence is registered in MED-HA-SIB-001, MED-HA-M-001, MED-HA-N-001, MED-HA-NY-001, MED-HA-NG-001, MED-HA-W-001 and MED-HA-L-001, with rule records and Python/browser regression cases. These are descriptive-reference candidates, not independent gold. The full medial × vowel × coda × tone/phonation matrix remains PARTIAL.


## Bounded velar YA/RA candidates — 2026-12-15

The Ishida Burmese Orthography Notes give exact onset outcomes for the listed velar/medial combinations: ကျ/ကြ /tɕ/, ချ/ခြ /tɕʰ/, ဂျ/ဂြ /dʑ/, and ငြ /ɲ/. These are now exposed in Python and browser as provisional onset-fusion candidates only when followed by exactly one dependent vowel sign and without coda, conjunct or kinzi. The canonical IPA field remains null; tone, phonation, quantity and profile realization are not inferred.

The implementation is an exact allowlist, not a productive rule over all velar consonants or all medial combinations. Non-listed sequences, coda-bearing forms and multi-medial combinations remain withheld. Seven source-linked rows were added to `data/burmese/medial_evidence_matrix.csv`, and positive/negative regression cases were added in Python and browser tests. Independent IPA gold remains deferred/out of scope.

Source: Richard Ishida, [Burmese Orthography Notes](https://r12a.github.io/scripts/mymr/my.html), “Onsets”, “Medial YA and RA”, and “Consonant sounds to characters”.

## Continuation reconciliation — 2026-12-16

The evidence registry is already broader than the runtime: four medials are orthographically established, while phonological rules are intentionally limited to source-located contexts. Green's 2005 source-scoped distribution claims (mid monophthongs /e o ɔ/ in open syllables; diphthongs with /ʔ/ or /N/; nasal-rhyme tone restrictions) and Mooney's experimental observations must remain evidence records, not universal spelling rules. The corresponding test suite asserts that these rows remain WITHHELD.

The full cross-product remains TODO/evidence-limited. The four-tone traditional analysis, eight-tone double-register proposal and TTS synthesis model are separate analyses. Acceptance requires profile-specific lexical mappings, source locators, representative positive/negative cells, audio/phonation evidence and independently held-out evaluation. No unsupported runtime mappings were added.


## 2026-12-16 — Repetti-Ludlow (2023) medial-HA evidence linked

- **DONE_VERIFIED (evidence integration):** PR [#229](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/pull/229), merge SHA `77bc93f64a3b240f9c4a38795d330924d00a2b22`. The existing Phonetica 2023 source and claims are now linked from the medial evidence matrix for the four controlled forms မှ /m̥/, ညှ /ɲ̊/, ဝှ /w̥/, and လှ /l̥/.
- Study scope is retained: nine speakers, /a/ only, high/low tones, phrase-medial tokens; separately segmented SG period 78%, no separate period 22%. This does not cover the full phonemic sonorant inventory or all prosodic positions. The separate ICPhS study's 79% result is not merged into this row.
- Regression test enforces source linkage and `WITHHELD` runtime status. Exact PR-head tests [49812224312 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49812224312), including pytest, npm tests, build and browser tests.
- **No status promotion:** the Burmese medial × onset × rime × tone/phonation/prosody matrix remains PARTIAL; no general HA rule or IPA gold is promoted.


## 2026-12-16 — Green (1995) Table (25): complete source-reported 50-rhyme register

The earlier extraction note that Green's 50-rhyme table could not be reconstructed from OCR is superseded by a direct page-image inspection of the ROA PDF. Printed page 10, Table (25), has now been transcribed into `data/burmese/green-1995-major-rhymes.json` (50 ordered records), validated by `schemas/burmese-green1995-major-rhymes.schema.json` and `tests/test_green_1995_major_rhymes.py`.

- The register preserves Green's four source tone categories: low, high, creaky and checked. It is not merged with the Duan & Zhu (2025) eight-tone double-register analysis.
- The table includes monophthongal and diphthongal rhyme rows with oral /ʔ/ and placeless nasal /N/ codas. Source notation (underlined low, grave high, acute creaky, glottal checked) is retained verbatim in `source_surface_form`; project `ipa` remains null.
- The three open [ɛː] rows retain both underlying candidates /ɛ/ and /ai/ because Green explicitly states that the underlying distinction is not recoverable from the open surface form for some words.
- The open [eː], [øː] and [oː] rows are marked as surface allophones of /ei/, /au/ and /ou/. Diphthongal realizations occur only in closed syllables. /ɛN/ remains a reported accidental gap, not a categorical phonotactic ban.
- Quantity is recorded as predictable long-open vs short-closed, not as phonemic vowel length.

The 50-row register is a complete transcription of this one source's major-syllable rhyme table, **not** a lexical word list, a medial × onset cross-product, a modern Yangon dialect gold corpus, or a tone/phonation/prosody surface model. Every row remains `SOURCE_REPORTED`, `ipa=null`, and runtime-withheld. No production rule changed.

## 2026-12-16 — Green (1995) 50-rhyme register verification

PR [#231](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/pull/231) merged as `fee9195ab23b823ae6f647603d945d5289288264`. Exact PR-head tests [49819090690](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49819090690), PR-head Pages deployment [49819090791](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49819090791), exact-main tests [49820695254](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49820695254) and exact-main Pages deployment [49820695280](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49820695280) all completed SUCCESS. The source-table extraction is DONE_VERIFIED; full onset/medial/rime/prosody cross-product remains PARTIAL. Four-way and eight-category tone analyses remain distinct.


## 2026-12-16 — Duan & Zhu (2025) full-text scope reconciliation

The canonical source record and the earlier CLM-DUAN2025-TONE-001 claim had diverged: the source registry and newer claims already recorded full-text inspection, while this older claim still said only metadata/abstract had been inspected. The claim is now reconciled to the inspected full text and its exact scope: the paper proposes eight yin/yang categories across modal and lower/breathy registers; the reported sample is five mixed-region speakers, 89 words and 694 valid tokens, with inter-/intra-speaker variation particularly in T1/T3. No audio was accessed. The eight-category analysis remains author-proposed and analysis_dependent, not project consensus or a runtime tone inventory.

The four-way Green/Watkins tradition and Duan & Zhu's eight-category double-register proposal remain separate hypotheses at different analytical levels. The preliminary Kurabe & Lee (2025) sentence study does not adjudicate between them. Acceptance still requires a comparable, profile-controlled lexical-rime sample with multi-speaker phonation and prosodic-boundary measurements, transparent category diagnostics and independent specialist review. No tone label, IPA, or surface realization was promoted.


## 2026-12-16 — Duan & Zhu source-scope correction merge verification

- PR [#233](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/pull/233) merged as `0d0fcb2a45976e1007a28592a10b76115e319eb8`.
- Exact-head tests [49834726310 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49834726310) and Pages deployment [49834726051 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49834726051). Post-merge main tests [49835700836 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49835700836) and Pages [49835700772 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49835700772).
- The stale abstract-only statement is corrected. Four-way traditional analysis remains well_supported within its source tradition; Duan & Zhu's eight yin/yang categories remain analysis_dependent. No audio was accessed and no runtime tone model, IPA or Ukrainian mapping was promoted.
- Full medial × onset × rime × tone/phonation/prosody coverage remains PARTIAL/TODO; four-tone vs eight-category adjudication remains unresolved.


## Mooney & Repetti-Ludlow (2021) — Yangon rhyme and phrase-context evidence — 2026-12-17

The existing source MOONEY2021 is now linked to claim CLM-MOONEY2021-YANGON-RHYME-PROSODY-001 and evidence row MOONEY21-YANGON-RHYME-PROSODY-001.

- **Speaker/profile:** one female native Burmese speaker from Yangon (Rangoon), in her late 20s, resident in the United States for approximately ten years. This is Yangon-linked single-speaker evidence, not a multi-speaker Yangon Standard sample.
- **Rhyme/syllable coverage:** Experiment 1 contrasts open oral CV, closed nasalized CVN and closed oral killed CVʔ material. The source uses open Set A [a, e, E, i, o, O, u] and closed Set B [5, eI, aI, I, oU, aU, U] notation. Nasal codas may lose the C-slot phrase-finally while leaving vowel nasalization; this must not be collapsed with phonological openness.
- **Tone/phonation:** the authors use the traditional labels low, high, creaky and killed; killed is restricted to closed syllables in this study. In isolation, duration, CPP, H1*-H2* and H1*-A1* are reported as significant across the four categories, while F0 is not significant for separating all four together. Pairwise F0 contrasts are reported for high–low and creaky–killed; among nasal syllables, all measured cues including F0 and duration are reported significant.
- **Prosody:** Experiment 2 places targets phrase-medially in declarative, contrastive-focus and polar-question sentence frames, with isolation as a control. Pitch is reported significant in all three sentence contexts; duration distinctions are largely neutralized, and duration is not significant for tone distinction in contrastive-focus sentences. Open syllables are reported around 102.3 ms longer than nasalized syllables in isolation.
- **Limits:** no F1/F2 or other acoustic vowel-quality measurements; no complete lexical list, token counts, repetition counts, model formula or coefficient tables; no raw audio or token-level supplementary dataset. The study does not report a full coda × tone × prosody cross-tabulation or a controlled phrase-final/phrase-medial comparison holding each item constant.

This is a useful bounded slice of tone × syllable type × phrase context, not a complete medial × onset × rime × tone/phonation × prosody cross-product. Preserve the source's four traditional labels; it does not adjudicate the separate eight-category yin/yang analysis. runtime_status=WITHHELD; no surface IPA, runtime rule or Ukrainian mapping is derived.

**Engineering verification:** PR #238 exact head `93e366057473412f2730a3aa5a225bf31aba4993` passed hosted Python/Node/build/generated-data/Chromium checks in run [49920673415](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49920673415): 372 Python tests + 68 subtests, 67 Node tests, 82 browser tests. Exact-head Pages workflow [49920673223](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49920673223) also succeeded; no PR-event deployment was performed. This verifies the registry and regression, not the linguistic completeness of the matrix.


## 2026-12-17 — Access-gated corpus candidate (no matrix cells promoted)

Mozilla Data Collective lists a separate **Burmese Speech Collection** (dataset ID `cmrp30fdp0120o007a69s3nfc`) with WAV/TSV files and a `metadata.csv` containing `speaker_id`, filename, language, age, gender, theme, domain, sub-theme, sentence ID and verified sentence transcript. The catalog labels the licence `MDC DLA-1.0`, offers request access and a paid purchase route, and does not publish sample size, dialect/region, elicitation balance, phonetic segmentation, IPA, tone or phonation labels. It is registered as a **dataset candidate only**; no data were acquired and no medial × onset × rime × tone/phonation × prosody cell is filled. Acceptance requires authorized access, rights review, dialect/speaker audit, and speaker-linked token annotation with lexical and prosodic context. The previously excluded OpenSLR SLR80 corpus remains excluded; this is a distinct candidate.


### Duan & Zhu (2025): eight-tone analysis is a separate mixed-regional evidence layer

The open-access article (CC BY 4.0) proposes four modal-voiced tones in a modal register and four breathy-voiced tones in a lower register. Its recorded design is five speakers aged 22–38 (two Yangon, two Taunggyi, one Mandalay region), 89 words (80 monosyllabic and nine disyllabic), read twice, with 694 valid word tokens. This contributes a source-attested tone/phonation analysis, but the sample is not Yangon-only and the registered evidence does not provide an onset × medial × rime × coda × tone × prosody token table. Keep this eight-category analysis distinct from the four-category accounts; no individual lexical tone label or runtime rule is derived from it.


### MDC DLA-1.0 access terms — 2026-12-17

The dataset's listed licence identifier is MDC DLA-1.0. The general licence permits sharing derived analyses/outputs only where they do not disclose or redistribute licensed data; it restricts dataset re-hosting/redistribution, substantial derivative datasets, and AI/ML training intended to reproduce the licensed data. The dataset-specific datasheet restrictions must also be reviewed before access. No access request, acceptance, purchase, download or analysis has been performed. Any future use would retain only non-disclosing derived evidence and would not copy source audio/transcripts into the repository. See the [MDC DLA 1.0 terms](https://community.mozilladatacollective.com/mdc-data-licence-agreement-1-0/).


### Additional metadata for the access-gated Burmese corpus candidate

The MDC catalogue describes this as 41 hours of read speech from native Burmese speakers (7.21 GB WAV/TSV), with manually verified transcripts and a claimed balance across genders and age groups. It still does not disclose the number of speakers, dialect/region, lexical distribution, phonological segmentation, tone/phonation labels or prosodic-boundary annotation. The candidate therefore remains non-evidence for the full cross-product until licensed access and an annotation audit; no matrix cell is promoted.


### Exact-head verification — 2026-12-17

- Evidence/test head: `d08b6ff56dff9063fef55c671bef503cf0cb97c4` (49 commits ahead of main, 0 behind at verification).
- Python [50013928609 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50013928609): 376 tests + 68 subtests passed. Node: 67 passed; Chromium: 82 passed.
- The companion push run [50013928585 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50013928585) completed raw-output and CRF-baseline checks and the optional Google-FST raw-output benchmark successfully. Production build succeeded; deployment was skipped for this PR.
- A CSV quoting issue in the first MDC rights-note attempt caused one schema failure; the row was re-serialized with correct quoting and the exact-head test run passed. No runtime pronunciation code or generated data changed.


## 2026-12-17 — Quantitative audit of Green (1995)'s existing 50-rhyme register

The 50 source rows distribute as follows:

| Dimension | Count |
|---|---:|
| Low / high / creaky / checked | 14 / 14 / 14 / 8 |
| Open / nasal / glottal coda | 21 / 21 / 8 |
| CV / CVC / CVVC | 21 / 13 / 16 |
| Rime groups /i,u,a,ei,au,ou/ | 7 rows each |
| Rime groups /ɛ,ai/ | 4 rows each |

The table is a source-level four-way major-syllable analysis, not a lexical corpus or a measured speaker sample. It contains no onset or medial cross-product and no tone-by-prosodic-position measurements. Green explicitly treats /ɛN/ as an accidental gap, not a categorical ban. All source rows retain null project IPA. Regression coverage is in \`tests/test_green1995_coverage_summary.py\`; full interpretation and cross-study coverage are in \`docs/research/BURMESE-AVAILABLE-EVIDENCE-QUANTITATIVE-SNAPSHOT-2026-12-17.md\`.

No full Burmese matrix cell is promoted from these counts.


## Full evidence-matrix consolidation — 2026-12-17

The current registered evidence is now consolidated in [BURMESE-FULL-PHONOLOGICAL-EVIDENCE-MATRIX-2026-12-17.md](../../research/BURMESE-FULL-PHONOLOGICAL-EVIDENCE-MATRIX-2026-12-17.md) and `data/burmese/full_phonological_evidence_matrix.csv` (37 rows, 15 dimensions).

This closes the bounded documentation/evidence-map task, not the empirical phonological cross-product:
- `DONE_VERIFIED`: all currently registered evidence dimensions and source-located constraints have a consolidated, machine-readable status, including explicit orthographic-only, competing, profile-limited and uncovered cells.
- `BLOCKED`: matched lexical/token coverage across onset × medial × rime/coda × tone × phonation × prosody. The user's current scope has no audio access or independent annotators; no source in the existing registry supplies the complete joint table.
- All consolidated rows retain `runtime_status=WITHHELD`; no new IPA, tone rule, phonological runtime behavior or Ukrainian mapping is introduced.

The 4-way Green analysis and 8-category Duan & Zhu proposal remain separate. The matrix records evidence coverage and uncertainty; it must not be interpreted as 100% empirical coverage.

## Ni (2025) bidirectional consonant-induced F0 evidence — 2026-12-17

Ni's “Bidirectional Consonantal Effects on Vowel F0 Production in Burmese” is linked as source `NI2025`, claim `CLM-NI2025-BIDIRECTIONAL-ONSET-F0-001` and evidence row `NI25-BIDIRECTIONAL-ONSET-F0-001`.

- Four native Burmese–English bilinguals originally from Yangon; remote Zoom; unstressed toneless minor `/ʔə/` followed by stressed open major `/a/`; major tone H/L; four onset pairs; one carrier sentence; F0 only.
- The following voiceless onset is associated with higher F0 and the voiced onset with lower F0, anticipatorily in the late minor and as carry-over in the early major. Significant: /b–p/ β=2.46 p=.036, /g–k/ β=2.98 p=.011, /s–z/ β=3.84 p=.001. /d–t/ β=1.88 p=.108 is not significant.
- Reporting caveats: prose calls /b–p/ largest although listed β is numerically largest for /s–z/; prose classifier means (61.7%, 47.2%) do not match confusion-matrix diagonal calculations (~56.8%, ~48.4%).
- This is bounded phonetic F0 perturbation, not lexical tone, sandhi or general surface IPA. Runtime remains WITHHELD.

## Ni (2025) repository integration verification — 2026-12-17

The detailed Ni source/claim/evidence link and regression test passed on PR #239 head `de6872d7b85a9b5471b0062244e59dde271a5ce5` (workflow #50140469150 SUCCESS). The source-scoped rime/prosody ledger contains 23 rows. The observation remains WITHHELD from runtime; it is not lexical tone, a general sandhi rule or a surface IPA value.
