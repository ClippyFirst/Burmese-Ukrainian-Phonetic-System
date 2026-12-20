# Burmese phonology coverage audit

Review date: 2026-10-20  
Repository: https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-

## Scope and interpretation

This is an implementation audit, not a claim that all standard Burmese pronunciations have been surveyed. "Implemented and tested" means an executable behavior has regression coverage; it does not mean the linguistic claim is empirically validated. A source listed in the bibliography does not, by itself, establish that code implements its findings.

Statuses:
- **Implemented and tested** — an executable behavior has regression coverage.
- **Partially implemented** — a limited representation or subset exists and has some tests.
- **Documented only** — the issue or analysis is described, but no complete implementation is verified.
- **Absent / not established** — no adequate implementation or independent evidence-backed evaluation is currently verified.

## Layer-by-layer inventory

| Layer | Status | What is present | What is still missing |
|---|---|---|---|
| Unicode normalization | Partially implemented | Python normalization exposes NFC/NFD/NFKC/NFKD; browser normalizer uses NFC. | Equivalence tests across canonical spellings, full normalization contract across runtimes, and policy on compatibility normalization. |
| Myanmar block recognition | Implemented and tested (bounded contract) | Python and browser recognize Myanmar, Extended-A/B and U+116D0–U+116FF ranges; shared JSON fixture tests unsupported script characters. | Range recognition is not proof that every code point is Burmese or supported by the parser. |
| Grapheme/syllable segmentation | Partially implemented | Conservative segmentation and structural parser; browser has a separate parser. | Independent annotated boundary corpus; differential Python/browser tests for punctuation, mixed scripts, combining marks and ambiguous boundaries. |
| Main consonants | Partially implemented | Graphemic inventory and a small onset IPA table. | Complete phoneme inventory, lexical/phonological conditions, contrast validation and coverage accounting. |
| Kinzi | Partially implemented | Explicit sequence recognition in parser and browser. | Source-backed cases for onset/medial/coda contexts; consistent phonological interpretation across runtimes. |
| Medials and complex onsets | Partially implemented | Four medial signs and structural combination handling; browser derives some contextual IPA. | Complete combination inventory, source-anchored IPA, competing analyses and a cross-runtime gold set. |
| Dependent and inherent vowels | Partially implemented | Vowel signs are parsed; inherent-vowel state exists; Python maps only a small set of vowel IDs. | Full vowel combinations, context rules, length/quality contrasts and independent word-level validation. |
| Finals/codas and checked syllables | Partially implemented | Parser records some coda structures; browser has contextual coda/rime rules. | Complete coda inventory, checked-syllable realization and validated lexical examples. |
| Tone | Documented only / not established in runtime | Analysis registries retain traditional four-way and eight-tone/register analyses. | Source-backed tone-labelled examples, F0/phonation/duration interpretation, dialect/scope metadata and calibrated output. |
| Phonation/register | Documented only | The literature registry includes competing register/phonation accounts. | No complete evidence-gated implementation or benchmark verified. |
| Allophony and phonological rules | Partially implemented in browser; not established as a complete model | Hand-written contextual cases exist. | Rule-by-rule source mapping, environments, counterexamples and cross-runtime tests. |
| IPA | Partially implemented | Python IPA uses a small onset/vowel seed map and marks output conservative_partial or analysis_dependent; browser has a separate, richer handwritten derivation. | No validated comprehensive IPA layer; no independent gold set; no guarantee the two runtimes agree. |
| IPA → Ukrainian | Partially implemented | Table-driven candidate registry and explicit not_established fallback; Russian rules are kept as a comparison layer. | Independent validation of every correspondence, contextual Ukrainian spelling policy and name-level benchmark. |
| Unknown/ambiguous inputs | Partially implemented | Parser and practical layer have uncertainty/unsupported outcomes. | One cross-runtime status contract, no-confident-output guarantee, and adversarial tests for every API path. |
| Citation and licensing metadata | Citation metadata added in this audit; project license unresolved | CITATION.cff declares the work as a research prototype and license NOASSERTION. | A maintainer must choose and document a project license after separating code, corpus and third-party data rights. No license is inferred from public visibility. |

## Evidence-gated output contract

Use statuses at the layer where uncertainty originates. Do not collapse them into one success flag.

- SUPPORTED: the specific analysis is covered by a source-backed rule and an applicable regression/gold test.
- UNCERTAIN: more than one plausible analysis remains, source scope does not settle the case, or the runtime has only a hypothesis.
- UNSUPPORTED: the input or construction is outside the implemented inventory.
- NOT_ESTABLISHED: the system has no defensible output mapping.

A successful Unicode parse must not imply supported phonology. Supported IPA must not automatically imply a single Ukrainian spelling. A placeholder such as ? is diagnostic output, not a transcription.

## Current independent-corpus measurement

The repository has literature/source registries and structural regression fixtures, but this review did not verify a complete independently adjudicated lexical IPA corpus. Therefore:
- phonological gold-corpus size: **0 verified entries** in this audit;
- validated word-level IPA accuracy: **not measured**;
- Ukrainian name-level accuracy: **not measured**;
- browser/Python phonological agreement: **not measured**.

These are unknown measurements, not 0% accuracy. The shared Unicode JSON fixture is explicitly a structural/status contract and must not be counted as phonological gold data.

## Next acceptance gates

1. Add source-located examples with the exact source page/table/entry and a documented IPA convention.
2. Require a second source or independent reviewer for disputed lexical/tonal analyses where possible.
3. Separate phonemic/broad IPA from surface phonetic detail.
4. Compare Python, browser and external engines only on the same adjudicated examples.
5. Report coverage as supported examples / eligible examples, with unresolved and unsupported cases shown separately.
6. Keep tone, phonation and dialect claims analysis-dependent until the evidence supports a narrower conclusion.

## Sources

See docs/references.md, data/burmese/sources.csv, data/burmese/source_claims.csv, and data/burmese/tone_analyses.csv.


## Evidence update — 2026-11-13

- **Segmentation:** Python now recognizes a base consonant + U+103A ASAT as a final/coda in the preceding syllable, matching the browser parser. Tests cover မြန် (one syllable), မြန်မာ (two) and ကတ်. Overall segmentation remains partial because there is no independent annotated boundary corpus.
- **Medials:** the orthographic inventory is now source-verified as four basic signs plus seven combinations. Phonetic behavior remains partial/context-dependent; the existence of a combination is not an IPA rule.
- **Coda:** Green's placeless /N/ analysis requires nasalization/approximate place realization, not an unconditional independent [ɴ]. The Ukrainian /ɴ/ target rule remains conditional on the selected IPA representation.
- **External models:** Google Thrax /m j àɴ/ and Epitran /məjaɴ/ disagree on မြန်; both have zero gold. CRF source concordance is not empirical accuracy.
- **Tone:** four-tone and eight-tone/register analyses remain separate. No tone rule is enabled.
- **Release boundary:** independent adjudicated IPA gold remains zero; word-level accuracy remains unmeasured.


### Typed IPA metadata gap — 2026-11-13

The IPA gold schema can preserve nasalization in its literal IPA value, but has no separate typed nasalization property. This is not a current transcription blocker if the literal string is preserved; it is a downstream-query limitation. Defer schema expansion until the phonemic /N/ vs surface nasalization convention is expert-approved.


## Text-only historical and contextual evidence update — 2026-11-13

- **Historical medial structure:** STEDT (1996), Nishi (1997) and Matisoff (2003) show that Written Burmese periodization, proto-medial reconstruction and modern spoken correspondences must remain separate. Historical WB *-r- > Modern Burmese -y- is documented, but no direct mapping to current Unicode U+103B/U+103C is established.
- **Written/spoken distinction:** Nishi (1997) explicitly distinguishes written H and spoken L systems and their non-coterminous periods. A written romanization or historical spelling cannot alone establish modern Yangon IPA.
- **Contextual voicing:** Nishi (1998) describes two Standard Burmese voicing-sandhi patterns, but documents optionality, exceptions and regional differences. Both remain analysis-dependent; no global runtime rule is enabled.
- **Text corpora:** Myanglish and orthographic correction datasets may support romanization diagnostics or spelling-normalization research after schema and row review; neither supplies IPA gold. Okell text corpus is authorized for research by the project owner; its bytes remain inaccessible in this execution environment.
- **Measurement:** independent expert-adjudicated text-based IPA gold remains **0**; word-level accuracy remains **null/unmeasured**. No audio is part of the active scope or acceptance criteria.


### Nishi full-text evidence and text-corpus status — 2026-11-13

- Nishi (1998), *Old Burmese: Toward the History of Burmese*, is now inspected in full. It distinguishes historical -h as a voiceless/aspirated sonorant marker from actual -r/-l/-y/-w medial clusters; documents OWB -l- and later conditioned reflexes; places the MB -r-/-y- merger in Standard EModWB; and compares cluster reflexes across WB, SB, Arakanese, Tavoyan, Intha and Minor Taungyo.
- These are historical written/phonological correspondences, not direct modern Unicode mappings. Four historical rules and thirteen new matrix rows are source-linked and tested; every such row remains WITHHELD.
- Nishi (1998) voicing paper contributes seven source-phonemic sandhi examples. They follow Okell 1995's source transcription convention and are explicitly NOT project IPA; IPA field is empty.
- Text-use permissions for external resources are confirmed by the project owner. Okell and SEAlang remain blocked only by actual byte/entry retrieval and schema access, not by permission.
- Myanglish raw CSV vs dataset metadata has an unresolved 2-column/3-feature discrepancy. The myX orthography corpus has sampled target_words misalignment and multi-substitution examples; quarantine pending full row audit and deduplication.
- Exact-head CI 43393402710: 217 Python tests + 66 subtests, 20 Node tests and 58 browser tests passed; build, generated-data freshness and IPA schema validation passed. Gold remains 0 and accuracy null.

### Final verified state — 2026-11-13

Exact head c03706474cf67b480c449790c9592e5fe0e53fd4 passed CI run 43394274053: 217 Python tests + 66 subtests, 20 Node tests, 58 browser tests, IPA-gold schema validation, build and generated-data freshness. Diagnostic run 43394274111 also passed, but it has no gold and no accuracy result.

The registries contain 56 sources, 71 claims, 42 medial rows, 28 phonological rules and 7 source-phonemic sandhi examples. Nishi (1998) historical and dialect evidence is now more fully represented; all such rows remain WITHHELD. Nishi (1976) is a registered but unread primary-source target.

Text research permissions are confirmed by the project owner; remaining external-source blockers are retrieval/schema and dataset quality, not permission. No audio was used. IPA gold=0, empirical accuracy=null, no runtime rules promoted.


### Okell (1995) regional medial profiles — 2026-11-13

Full text of *Three Burmese Dialects* inspected. It explicitly separates Written Burmese from Standard spoken Burmese and documents distinct Arakanese, Intha and Tavoyan profiles:
- Arakanese preserves WB r/y, which SB merges in speech; the registered AR profile is specifically high-prestige Sit-twe, not all Arakanese varieties.
- Intha and Tavoyan have restricted medial /l/ combinations; Tavoyan /-l/ is explicitly absent from SB.
- The book's transcribed texts are phonemic with limited allophonic approximations, not project IPA gold.
Added source OKELL1995_THREE_DIALECTS, seven claims, two dialect-dependent rules and three withheld medial rows. No audio was accessed. No regional rule was enabled for Yangon.


Okell (1969), *A Reference Grammar of Colloquial Burmese*, is registered as a high-priority primary text target. Nishi (1998) cites §§17-20 for voicing sandhi and Okell (1995) identifies it as the Spoken Burmese reference. Full text was not retrieved; no direct claims are attributed to it. Permission is confirmed; retrieval and exact page locators remain the gate.


### Consolidated final snapshot — 2026-11-13

Exact tested head 2a96f4121a43f704a8f0d2eb6d81cb343fba47db passed CI 43395906072: 219 Python tests + 66 subtests, 20 Node tests, 58 browser tests, IPA schema validation, build and generated-data freshness. Diagnostics 43395906100 passed but has zero gold and no accuracy result.

The evidence registries now contain 58 sources, 78 claims, 45 medial rows, 30 rules and 7 source-phonemic sandhi cases. Okell (1995) documents dialect-specific AR/IT/TV medial inventories; Nishi (1998) documents historical medial distinctions and dialect reflexes. Neither source licenses direct modern Yangon mappings. Okell (1969) and Nishi (1976) remain unread primary-source targets.

Text permissions are confirmed; remaining blockers are retrieval/schema and data quality. No audio was used. IPA gold=0; empirical accuracy=null; no runtime rules promoted.


### Final verified evidence state — 2026-11-13

Exact tested code/data head cda73ccb7fa80a0404fed5a65588ebd690253f94 passed CI 43397172081: 220 Python tests + 66 subtests, 20 Node, 58 browser tests, IPA schema validation, build and generated-data freshness. Optional diagnostics 43397181331 passed but has zero gold and no accuracy result.

The registries contain 59 sources, 81 claims, 45 medial rows, 30 phonological rules and 7 source-phonemic sandhi cases. Okell (1995) regional and Nishi (1998) historical evidence is source-linked/tested and withheld from runtime. SEAlang interface-level IPA support is confirmed by the 2008 project description, but internal storage vs MLCTS2 remains unresolved. Okell (1969) and Nishi (1976) remain unread primary-source targets.

Text permissions are confirmed; remaining blockers are retrieval/schema and data quality. No audio was used. IPA gold=0; empirical accuracy=null; no runtime rules promoted.


### Runtime architecture update — 2026-11-16

The Burmese runtime now follows a clearer staged boundary inspired by the Lao implementation architecture: parser output → registry-backed phonology → typed segmental IPA → completeness/profile gate → Ukrainian adapter. This is an architecture transfer only; no Lao phonological rule or sound value was copied.

Python `phonologize_syllable()` and browser `phonologizeSyllable()` read the same canonical onset/vowel correspondences (Python directly from CSV; browser from generated data) and emit the same typed segmental result. The result preserves source component IDs, IPA values, registry status, source evidence and unresolved features. The browser's previous inline IPA derivation block has been replaced by the dedicated stage. The Python wheel now packages the canonical CSV registries.

The shared contract fixture exercises:
- established simple CV segmental output;
- ya-medial withholding;
- checked-coda withholding;
- prosodic-marker withholding;
- analysis-dependent onset and vowel withholding;
- isolated bare-consonant / inherent-vowel withholding.

Earlier implementation-head CI [43940264184](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43940264184) passed 320 Python tests + 68 subtests, wheel registry verification, 48 Node tests, 72 built-browser tests, production build, generated-data freshness and npm audit (0 vulnerabilities).

**Coverage interpretation:** DONE_VERIFIED for the typed registry boundary and the explicit shared fixtures only. PARTIAL for full Python/browser parser and phonological parity. No vowel combination, medial, coda, checked-syllable, tone, register, phonation or quantity rule was added. Independent adjudicated IPA gold remains 0; empirical accuracy remains null. This is not evidence of improved phonetic accuracy or release readiness.

### Final integration verification — 2026-11-16

The implementation is available in [PR #167](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/167). Runtime-head PR test workflow [43943933652](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43943933652) passed: 320 Python tests + 68 subtests, 49 Node tests and 73 built-browser tests. The Python wheel includes the canonical onset/vowel registries. Runtime-head Pages PR build [43943933659](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43943933659) also passed its pinned Google WFST/OpenFst build, symbol-table checks, upstream CLI parity and built-browser checks; deployment was skipped for the PR event. A later documentation-checkpoint test workflow [43946446370](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43946446370) passed; Pages workflow [43946446443](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43946446443) was still running at last inspection. Subsequent commits only corrected documentation evidence.

The shared cross-runtime contract now explicitly withholds multi-sign vowel sequences unless a dedicated combination rule is sourced, and preserves adjacent bare-consonant placeholders as incomplete. This does not change the linguistic coverage assessment: vowel combinations, medials, codas/checked syllables, nasalization and prosody remain incomplete; independent adjudicated IPA gold remains 0 and empirical accuracy remains null.


### Final architecture and evidence checkpoint — 2026-11-16

- The Lao-inspired architecture transfer is now verified as an engineering boundary: parser output → shared registry-backed onset/vowel phonology → typed segmental IPA → completeness/profile gate → Ukrainian adapter. Python and browser consume the same canonical onset/vowel correspondence data; Python wheel packaging is verified.
- Exact implementation-head workflow [43949402563](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43949402563) passed on `78308eb897116491b634e723de1918debcf2f929`: 320 Python tests + 68 subtests, 49 Node tests, 73 built-browser Playwright tests, wheel registry verification, IPA corpus structural validation, production build, generated-data freshness and npm audit with 0 vulnerabilities.
- Exact-head Pages build [43949402698](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43949402698) passed pinned Google Burmese WFST/OpenFst compilation, symbol-table and input-alphabet checks, upstream `thrax_g2p` CLI parity, production site build, 73 browser tests and Pages artifact upload. Deployment was skipped because this was a PR event.
- The declared shared fixture set proves only the represented cases. It does not establish full parser parity, complete Burmese phonology or empirical accuracy. Multi-sign vowel combinations, medials, codas/checked syllables, nasalization, tone/register/phonation and quantity remain withheld where their realization is not source-adjudicated.
- No new Burmese phonological rule, IPA label, Ukrainian correspondence, gold-corpus entry, dialect claim or third-party asset was introduced by the architecture transfer. Independent profile-matched adjudicated IPA gold remains **0**; empirical word-level IPA and Ukrainian name-level accuracy remain **not measured**.
- Current status: typed registry boundary and declared fixtures — DONE_VERIFIED; complete parser/phonology parity — PARTIAL; vowel/coda realization — TODO/evidence-limited; tone/register/phonation/quantity — BLOCKED pending specialist/profile adjudication; independent gold — BLOCKED / DEFERRED under owner direction.
- Review remains stacked: PR #166 is the documentation base; PR #167 contains the architecture implementation. Both remain open and unmerged. No production deployment occurred.
- A non-blocking Pages-workflow warning notes that `actions/setup-java@v4` and `bazelbuild/setup-bazelisk@v3` target Node.js 20 while the runner forces Node.js 24. The current pinned WFST build and tests passed; treat action-runtime modernization as maintenance work requiring a verified compatible version and exact-head rerun, not as a linguistic blocker.


### CI maintenance migration and exact code-head verification — 2026-11-16

- The Pages workflow migrated from archived `bazelbuild/setup-bazelisk@v3` and deprecated `actions/setup-java@v4` to pinned Node 24 actions: `actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880` (v6) and `bazel-contrib/setup-bazel@104e3eea9447cdaa4b00d0fb46191a3985d26ab3` (0.19.1). Bazelisk 1.30.0 is pinned; Java 17, Bazel 7.4.1 and all upstream Google/OpenFst/Thrax source pins are unchanged.
- Exact code-head test workflow [43959491958](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43959491958) SUCCESS: 320 Python + 68 subtests, 49 Node, 73 browser tests, wheel/registry verification, IPA corpus structural validation, generated-data freshness and npm audit 0 vulnerabilities.
- Exact code-head Pages build [43959491968](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43959491968) SUCCESS: new action setup, Google Burmese WFST/OpenFst build, IPA symbol-table and input-alphabet checks, upstream `thrax_g2p` parity, site build, 73 browser tests and Pages artifact upload. Deployment skipped for PR event.
- The Node.js 20 deprecation warning is resolved. A non-fatal GCC `-Wstringop-overflow` warning remains in the legacy upstream native build; it did not affect the successful build/tests.
- This is CI maintenance only. No source phonological value, IPA label, Ukrainian mapping, dialect assertion or gold-corpus entry changed. Independent profile-matched adjudicated IPA gold remains 0; empirical accuracy remains unmeasured. The language-coverage statuses above remain unchanged.


## Comprehensive phonetic IPA coverage expansion — 2026-12-15

**Target profile:** careful/standard Yangon Burmese as the primary profile. Southern varieties and colloquial/discourse styles must remain explicitly separate.

### Newly consolidated source evidence

- Watkins's IPA illustration is a broad transcription of one male Rangoon speaker reading slowly and deliberately. It is a valuable source-located baseline, not a population-level or conversational norm. It distinguishes voiced, voiceless unaspirated and aspirated stops, and reports dental affrication, partly devoiced sonorants and medial-related secondary articulation. [Wat01]
- Burmese tone categories are multi-cue: pitch, phonation, duration and coda/syllable type interact. Mooney & Repetti-Ludlow report that isolation-vs-sentence context changes duration and F0 patterns; Gruber's perception study shows listeners weight phonation, F0 and duration differently. Do not encode the traditional low/high/creaky/killed labels as four invariant pitch contours. [Moo21, Gru11]
- Standard-vs-southern comparison indicates different cue weighting, with voice-quality correlates more important in standard speech and F0 more prominent in the southern sample. Do not port those southern targets into Yangon. [Del20]
- Connected-speech coverage must include checked/glottal coda behaviour at juncture, consonant lengthening, compound-specific reduction, voicing/deaspiration, and the distinction between lexical creaky tone and grammatically induced creaky tone. Compound reduction is tone- and construction-sensitive; induced creaky tone has syntactic/pragmatic and prosodic conditioning. [Wat01, Bur20, Lee13b, Tia18]
- Accentual phrasing, focus, quotation and phrase-final position affect pitch/duration. A 2025 preliminary study by Keita Kurabe and Seunghun J. Lee, “Breathy Phonation in Burmese,” uses four speakers and restricted sentence materials; it supports treating phonation as context-sensitive, but is not a full Yangon gold corpus ([Proceedings of the 39th General Meeting of the Phonetic Society of Japan, pp. 19–22](https://conference.wdc-jp.com/psj/2025/contents/common/doc/ALL.pdf#page=21)). [Oze20, Tia19]
- Oo et al.'s SLR80 corpus metadata reports 2,528 read-speech utterances from 20 Yangon-recorded women and CC BY-SA 4.0; however, the existing source registry explicitly records the owner's prior direction to exclude SLR80 from active text-only research and prohibits acquiring, processing, annotating or using its audio for G2P/IPA acceptance. This exclusion remains in force. Its transcripts are not IPA gold. [Oo20]

### Verified implementation comparison

- The current phonology layer deliberately withholds full phonologization for unresolved medials, conjuncts, kinzi, codas, tone marks, multi-vowel sequences and inherent-vowel cases. The existing `_PROSODIC_GAPS` diagnostics already identify tone, phonation, quantity and profile adjudication as unresolved. This fail-closed behaviour is correct and must not be weakened by filling gaps with orthographic guesses.
- Existing source-label engines and renderer candidates are useful diagnostic sources, not independent phonetic adjudication. Do not promote teacher outputs, dictionary IPA or external G2P agreement to gold.

### Task ledger

| Work item | Status | Acceptance evidence |
|---|---|---|
| Yangon segmental baseline | PARTIAL | Watkins baseline exists; require source-located onset/medial/rime examples and explicit transcription conventions |
| Medial × onset × rime × tone interactions | PARTIAL / BLOCKED | Resolve only with Yangon-profile audio/source evidence, independent adjudication and cross-runtime tests |
| Multi-cue tone and phonation | PARTIAL | Separate tone category, measured F0, duration, phonation and coda fields; collect isolated/phrase-medial/final contrasts |
| Compound reduction and juncture | TODO | Minimal/near-minimal paradigms tagged by compound type, tone, boundary and style; independently annotated audio |
| Induced creaky tone | TODO | Grammatical paradigms with syntactic/pragmatic/prosodic conditioning; distinguish from lexical creaky tone |
| Focus, quotation, questions and accentual phrases | TODO | Profile-controlled audio set and source-located broad/narrow annotations |
| Independent Yangon IPA gold | BLOCKED | No complete independently adjudicated Yangon IPA gold set; current independent gold count remains 0 |

### Implementation policy

Preserve orthographic decomposition, phonological analysis and phonetic realization as separate layers. Kinzi is an orthographic/G2P structural handling problem unless a source establishes an additional phonetic contrast. Store the four traditional tone labels independently from measured F0, phonation and duration. Mark all allophones with conditioning and profile; do not convert preliminary findings into categorical universal rules. Add deterministic output only when source-located rules and independent audio annotation support it; otherwise keep typed unresolved/provisional output.

**Next acceptance batch:** inspect Watkins and Mooney full text for exact source-located examples; audit the Yangon speech-corpus archive metadata and rights; build an audio annotation manifest stratified by rime/coda, tone, compound type and prosodic position; then adjudicate a speaker-held-out pilot before expanding deterministic rules.


### Full-text verification addendum — Watkins, Mooney & Repetti-Ludlow, and Oo et al.

- Watkins's 2001 IPA illustration gives a broad consonant chart including aspirated stop/affricate contrasts, voiced/voiceless sonorants, dental fricatives often realized as [t̪θ d̪ð], partly voiced realizations of voiceless sonorants, and optional /ɹ/ → /j/ in some Pali loans. Its vowel account separates open-syllable vowels from a second set in glottal-closed and nasalized syllables; it does not reduce to one unconditioned vowel lookup. Four traditional tone labels are represented jointly through pitch, phonation and length. The killed-tone /ʔ/ may be replaced at compound juncture by lengthening the following consonant. The source's sample is one 30-year-old Rangoon man reading slowly and deliberately; its transcription is broad, not narrow. Exact locators: Watkins 2001, PDF pp.1–4.
- Mooney & Repetti-Ludlow (2021) is also a one-consultant acoustic study (one female native Yangon speaker, late 20s), not a multi-speaker standard. It measures F0, duration, CPP, H1*–H2* and H1*–A1* in isolation and sentence frames. In isolation, duration and voice-quality measures distinguish tone categories; F0 alone does not distinguish all four as a group. In sentence contexts, syllables shorten and duration contrasts largely neutralize, while F0 is significant in declarative, contrastive-focus and polar-question conditions. The study also finds nasalization/rime context changes contours. It does not provide a complete vowel inventory. Exact locators: §2.1–2.2, PDF pp.4–6; figures 2–3, PDF pp.5–6.
- Oo et al. (2020) report 2,528 read-speech utterances from 20 native Burmese women aged 25–35 recorded in Yangon, 48 kHz mono 16-bit PCM, with word-segmented Burmese text (22,443 tokens; 9,941 unique words). The paper states CC BY-SA 4.0 and OpenSLR SLR80. These recordings are a viable audio-annotation candidate after manifest and metadata inspection, but their released transcripts are not IPA. The separate Thrax G2P outputs IPA from Unicode and has no quantitative accuracy evaluation in the paper. Do not treat the grammar as gold. Exact locators: Oo et al. 2020, §4.4–5, PDF pp.5–7.

**Implementation consequence:** the current withheld states for medial/kinzi/coda/tone combinations remain appropriate. A practical next step is a reproducible SLR80 audio manifest and annotation sample stratified by rime, tone, compound boundary and sentence condition; no new lexical IPA labels should be inferred from the text transcript alone.


## Owner scope decision and exact-head numeric continuation — 2026-12-15

- **User-directed scope:** independent IPA gold collection, audio submission, outside adjudication and independent-expert review are explicitly **DEFERRED / OUT OF SCOPE** for this continuation. They are not current execution blockers and no request for those materials is outstanding. Do not acquire, annotate or claim independent gold. Existing counts/accuracy statements remain historical factual disclosures only; no accuracy claim is introduced.
- **Work retained in scope:** continue using already registered, rights-checked public sources and existing code/tests to improve deterministic orthographic structure, source-phonology rules, typed IPA boundaries, Ukrainian IPA adaptation, numeric preprocessing, Python/browser parity, and fail-closed handling. Only add IPA values where existing source evidence gives an exact, applicable environment; unsupported combinations stay explicit.
- **Numeric continuation branch:** `feat/cldr-numeric-spellout-ipa-2026-12-15`, PR #212, exact head `c8fb3429b5d06409ebc70686c21303f33a34965c`. The latest exact-head workflows are all complete: tests #6368 (run 49538009420) SUCCESS; optional raw-output benchmark #1574 (run 49538009499) SUCCESS; Pages workflow #795 (run 49538009419) SUCCESS.
- **Verified fixes on this head:** protected numeric-leading hyphenated identifiers and spaced date/range separators from accidental cardinal expansion; Khmer structural segmentation benchmarks can disable pronunciation-number expansion so their source-reconstruction contract remains orthographic. Regression tests are included in the branch.
- **Numeric acceptance status:** cardinal spellout and the tested protected contexts are implemented; explicit date/time/year/currency/percentage/ordinal/phone reading modes remain TODO rather than being guessed. Python source spans are Unicode code-point offsets; browser source spans are UTF-16 code-unit offsets and carry an explicit unit label. This runtime-specific contract remains documented; no false parity claim is made.
- **Remaining phonological work:** existing profile-specific structural/context matrices remain PARTIAL/TODO and should be advanced from already available source-located evidence. Do not promote dictionary/model agreement, CLDR spellout, or parser coverage into pronunciation evidence. Preserve unresolved/provisional statuses and source provenance.
- **Local verification:** not run in this connector-only environment (the prior local clone attempt failed because github.com DNS was unavailable). Hosted exact-head CI above is the verification evidence; it does not replace unrun local commands or establish linguistic accuracy.


## Owner-directed scope correction — 2026-12-15

This section supersedes the earlier gold-corpus status and any next-step wording that treated independent audio adjudication as a current prerequisite. The existing SLR80 exclusion remains unchanged.

| Work item | Current status | In-scope acceptance |
|---|---|---|
| Independent Yangon IPA gold | **DEFERRED / OUT OF SCOPE** | No audio collection, annotator recruitment or independent adjudication in this continuation. Do not report its absence as a blocker. |
| Yangon segmental and medial × onset × rime × tone coverage | PARTIAL | Improve deterministic orthographic decomposition and typed IPA only from already registered source claims with exact environments; preserve fail-closed output elsewhere. |
| Multi-cue tone and phonation | PARTIAL / evidence-limited | Keep tone category, measured F0, duration, phonation and coda as separate typed dimensions. Do not turn traditional labels into invariant contours. |
| Compound reduction and induced creaky tone | TODO / evidence-limited | Preserve unresolved status unless an already registered publication provides an exact, applicable rule; no audio acquisition or guessed reduction. |
| Focus, quotation, questions and accentual phrases | TODO / evidence-limited | Keep profile/style distinctions explicit; no new runtime prosody values without source-grounded environments. |

**Current execution focus:** expand tests for source-orthographic combinations, medials, kinzi, codas, tone marks, mixed text and Python/browser parity using existing rights-checked sources. Do not process or acquire SLR80 audio, and do not treat dictionary/G2P agreement as phonetic gold.


## Numeric preprocessing verification addendum — 2026-12-15

**DONE_VERIFIED:** CLDR Burmese cardinal spellout is integrated before the existing phonological/typed-IPA pipeline. PR [#214](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/pull/214) merged as `7addd299fedd3480f4c2d761014430cf4b7c25ec`. Exact post-merge main checks all passed: tests [49581701052](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49581701052), optional Epitran raw-output benchmark [49581701014](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49581701014), and Pages build/deploy [49581701057](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49581701057). This is orthographic number expansion, not IPA gold or pronunciation-accuracy evidence. Independent Yangon IPA gold remains DEFERRED / OUT OF SCOPE.


## Structural inventory correction — 2026-12-20

A targeted review found two structural category errors that affected the meaning of “recognized”:

- U+1023, U+1024, U+1025, U+1026, U+1027, U+1029 and U+102A are independent vowel letters listed in `data/burmese/independent_vowels.csv`. They had been included in Python `BASE_CONSONANTS`, causing them to be represented as onset consonants. They are now represented as `independent_vowel` in the Python syllable model and the browser parser's generated inventory. Their IPA remains withheld as `independent_vowel_realization`: the orthographic registry does not itself establish surface IPA.
- U+104E is MYANMAR SYMBOL AFOREMENTIONED, not a consonant. It was included in `BASE_CONSONANTS`. Myanmar digits, punctuation and symbols U+1040–U+104F are now preserved as non-phonetic text boundaries in both runtimes; U+104E no longer creates a synthetic onset.

The schema now allows the explicit nullable `independent_vowel` field. Regression tests cover all seven registered independent vowels, U+104E preservation, browser candidate withholding, and Python/browser symbol passthrough.

Verification at commit `6817c5034d32eadf4d571a442f8a6d3d92e626bb`: CI [#50664394976 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50664394976), 422 Python tests +68 subtests, 84 browser tests, npm audit 0 vulnerabilities, build and generated-data drift checks passed.

This corrects structural categorization; it does **not** add independent-vowel IPA values, establish all Myanmar code points as Burmese, complete phonological coverage, or provide accuracy evidence. Independent adjudicated IPA gold remains 0 and accuracy remains NOT_ASSESSED.
