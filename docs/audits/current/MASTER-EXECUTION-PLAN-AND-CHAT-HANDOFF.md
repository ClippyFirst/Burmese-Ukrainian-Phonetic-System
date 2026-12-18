# Burmese → Ukrainian: Master Execution Plan and Chat Handoff

Last reviewed: 2026-11-18
Repository: https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-
Default branch: `main` at `f7f7d41a116c265481bdc17c225a763becab6013`. Active integration candidate: `integration/burmese-ipa-finals-2026-11-18`, tracked by open draft PR #171 and stacked on PR #168's finals-registry branch. The candidate is not merged; historical audit baselines below remain historical.
Working title: “Burmese-to-Ukrainian Transcription: Graphemic Analysis and an Evidence-Gated Phonological Model”.

## Operating rule

Do not describe the implementation as a complete phonetic transcription engine. The Python and browser runtimes now consume the same canonical CSV onset/vowel registries through typed phonology stages and a shared contract fixture. They emit only the established segmental subset and withhold unresolved medials, conjuncts, vowel combinations, codas, tone, phonation, quantity and profile claims. The parsers remain separate implementations. The repository is a **structural graphemic/syllabic parser with a registry-backed, evidence-gated segmental IPA layer and a separate IPA-to-Ukrainian adapter**; it is not a complete surface-phonetic transcription model.

## Latest verified repository evidence

Read on 2026-10-20:
- `README.md` (blob SHA `6ff0e347b553515372e2646271a229905faac28a`)
- `pyproject.toml` (blob SHA `11f6f48f3e79bb183af29a1d43039438268cc5a1`)
- `src/burmese_ukrainian/parser.py` (blob SHA `bb5c52a6d7a2fa36eb6172cf66232449ec57f701`)
- `src/burmese_ukrainian/unicode.py` (blob SHA `2bd992a35da001b46c4e9835f4ef40f74623ec05`)
- `src/burmese_ukrainian/model.py` (blob SHA `eb167ae15f73089c4bfa58f5ceba47db3f27aa55`)
- `src/burmese_ukrainian/ipa.py` (blob SHA `6769c01f148b797b6d4a0bd9e8180bc39d268931`)
- `src/burmese_ukrainian/practical.py` (blob SHA `63528876198a3cd0d60bab2e847b103ce80c81a5`)
- `src/burmese_ukrainian/__init__.py` (blob SHA `0504c70084baa3b95b70078ce17d5f12de2c79a7`)
- `tests/test_parser.py` (blob SHA `8d395d60138fbeec5931bb2ade1212bcbc09f1d`)
- `tests/test_practical.py` (blob SHA `98f68effde325ed20c51a7d5c73bfaed71ea1fe4`)
- `docs/practical-transcription.md` (blob SHA `989b30829c9c02161863056416f7064c0b6b40fe`)
- `docs/russian-vs-ukrainian.md` (blob SHA `5bbdeecb4b3f4e69cdbc0c089cb2cdfcb828cdcd`)

The handoff file exists at `docs/audits/current/MASTER-EXECUTION-PLAN-AND-CHAT-HANDOFF.md`; `CITATION.cff` exists and uses `NOASSERTION` pending an owner license decision. `docs/references.md`, `data/burmese/sources.csv`, and `data/burmese/source_claims.csv` are the current source registries. Both `.github/workflows/test.yml` and `.github/workflows/pages.yml` exist. The separate `test.yml` workflow runs `pytest`, `npm run build`, `npm test`, and `npm run test:browser`. The Pages workflow runs the Node build/unit/browser checks and deployment, but does not run `pytest` itself.

Historical context (not reverified against current branch): on 2026-10-09, prior work reported fixes to `ေ`/`ော်`, `ကြည်`, `ြ`, `စွယ်`, contextual /j/, separate phonetic/Ukrainian statuses, diagnostics, and Unicode code-point handling; Python/build/unit/browser CI was reported passing at that time. Live GitHub Pages deployment was still to be confirmed, including adversarial cases `ကေ`, `ကော်`, `ကြည်`, `စွယ်`, `မြန်`, `ယူ`. Treat these as historical leads, not current verification.

## Layer audit (current evidence-based assessment)

| Layer | Status | Evidence / gap |
|---|---|---|
| 1. Unicode normalization and grapheme structure | IN_PROGRESS | `unicode.py` supports NFC/NFD/NFKC/NFKD and a Myanmar-range predicate. Parser normalizes input and segments runs conservatively. Need test normalization equivalence, Unicode block edge cases, punctuation/mixed scripts, and cluster boundaries. |
| 2. Kinzi, medials, conjuncts, mark order | DONE_VERIFIED (structural contract only) | Python fixtures cover all four medials, five pairs, two triples, kinzi-final nasal, subjoined consonants, legal coda/mark order and malformed virama. Shared Python/browser fixtures and built-site tests verify structural fields and keep IPA withheld. Phonological realizations remain incomplete. |
| 3. Vowels and contextual realizations | TODO | `ipa.py` maps only a small set of parser vowel IDs directly. Complete vowel combinations and contextual/inherent-vowel derivation are explicitly not established. |
| 4. Codas and checked syllables | TODO | Model has a coda field, but inspected IPA layer does not implement a complete coda/checked-syllable realization. |
| 5. Tone | TODO | Model contains tone/prosody slots; README says competing analyses are retained. No complete tone derivation should be claimed. |
| 6. Phonation contrasts | TODO | No complete evidence-gated implementation verified. |
| 7. Allophony/contextual realization | TODO | No complete phonological-rule engine verified. |
| 8. IPA | IN_PROGRESS | Python and browser use the same CSV-derived onset/vowel registries through typed phonology adapters and `tests/fixtures/shared_phonology_contract.json`; only the established segmental subset is emitted. Parsers remain separate, and unresolved structures/prosody are withheld. No independent gold or complete surface-phonetic coverage exists. |
| 9. Ukrainian adaptation | IN_PROGRESS | A separate IPA-to-Ukrainian adapter is used after the typed IPA boundary; candidate/provisional and unknown outcomes remain explicit. Inventory and lexical coverage are incomplete. |
| 10. Unknown/ambiguous/unsupported inputs | IN_PROGRESS | Python and browser APIs expose independent graphemic, phonology, IPA and Ukrainian status fields; uncertainty is preserved and unsupported output is withheld. Broader entry-point parity and adversarial coverage remain open. |
| 11. Sources, tests, docs, UI, CI, deployment | IN_PROGRESS | Source/claim registries, schemas, Python/browser tests and Pages workflows exist. Exact code/UI head `ea37329` passed PR/push tests, Pages artifact build and optional diagnostics. `CITATION.cff` remains `NOASSERTION`; project license is an owner decision. PR deploy was skipped and the live public page was not independently verified. |

## Prioritized task registry

Statuses allowed: `TODO`, `IN_PROGRESS`, `PARTIAL`, `BLOCKED`, `DONE_VERIFIED`, `DEFERRED`, `NOT_APPLICABLE`.

### Gate 0 — repository integrity and reproducibility
- **BUR-001 — DONE_VERIFIED — P0 — Establish reproducible baseline.** Verified default branch `main` at `f7f7d41a116c265481bdc17c225a763becab6013`, recursive tree, source registries and workflows; integration candidate PR #171 remains open/draft. Exact latest code head `ea37329ae4a3ba59442a3a61e56210e7b971e8b2` passed PR and push Tests, Pages artifact build and optional diagnostics. Dependency: none.
- **BUR-002 — IN_PROGRESS — P0 — Inspect actual CI workflow and deployment configuration.** Exact-head tests, Pages artifact build and optional diagnostics all passed on `ea37329`. Pages deploy was skipped because the event was a PR; the live public Pages response was not independently verified. No production deployment is claimed. Depends on BUR-001.
- **BUR-003 — IN_PROGRESS — P0 — Add/maintain this handoff after every work cycle.** Master handoff, matrix, completion register, architecture note and README have been reconciled; this final documentation-only commit will receive its own exact-head CI.

### Stage A — scientifically honest research prototype
- **BUR-010 — DONE_VERIFIED — P0 — Harden the bounded Unicode and grapheme-segmentation contract.** NFC canonical-equivalence, Myanmar block/inventory boundaries, mixed scripts, digits/punctuation, CRLF, zero-width characters, C0/C1 controls, malformed virama, reordered marks and assigned-letter/mark lossless accounting have Python/browser regression coverage. This closes the declared structural contract, not every possible Unicode sequence or a linguistic differential corpus. Depends on BUR-001.
- **BUR-011 — DONE_VERIFIED — P0 — Validate structural kinzi/medial/conjunct parsing.** Tests cover all four medials and their registered pairs/triples, kinzi as a preceding-syllable final nasal, subjoined consonants, coda attachment, canonical mark ordering and malformed virama. Shared fixtures and built-browser tests assert structure and withholding. This is structural acceptance only; pronunciation remains unestablished. Depends on BUR-010.
- **BUR-012 — DONE_VERIFIED — P0 — Make analysis layers and confidence explicit in API output.** Python and browser now expose independent graphemic, source-phonology, IPA and Ukrainian-adaptation status fields; a shared JSON Schema constrains both runtime contracts, and tests cover established segmental, partial, unsupported, empty and mixed-text cases. Exact-head CI on implementation commit `c607cca` passed PR Tests and push Tests (324 pytest + 68 subtests; 73 Playwright); no pronunciation coverage or accuracy is implied. Depends on BUR-010.
- **BUR-013 — PARTIAL — P1 — Create an independent adversarial regression corpus.** Structural-only fixtures already cover Unicode boundaries, medials, kinzi, codas, tone-mark ordering, malformed input and mixed scripts. Still missing independently sourced/adjudicated lexical IPA cases for `ကေ`, `ကော်`, `ကြည်`, `စွယ်`, `မြန်`, `ယူ`, loanwords and names. Never fill expected IPA without source locators and review. Depends on BUR-010/BUR-011.
- **BUR-014 — PARTIAL — P1 — Keep IPA explicitly partial and evidence-gated.** Runtime withholding, typed IPA candidates, status fields and registry-backed tests exist. Full source/environment review, counterexamples and profile-matched adjudication are incomplete. Unsupported sequences remain unknown/analysis-dependent. Depends on BUR-012.
- **BUR-015 — PARTIAL — P1 — Audit Ukrainian adaptation independently.** A separate IPA-to-Ukrainian adapter, source-backed practical tables and mapped/unknown tests exist. Independent target-language review and complete feature/inventory validation remain incomplete; /h/ → г and /ɯ/ → и remain project hypotheses where not independently supported. Depends on BUR-014.
- **BUR-016 — DONE_VERIFIED — P1 — Document prototype scope and limitations in UI and README.** README and the browser research notice state that this is a partial research prototype, not complete phonetic transcription; UI exposes separate graphemic, phonology, IPA and Ukrainian-adaptation statuses. Browser regression verifies a segmental-only candidate remains analysis-dependent/provisional. Depends on BUR-012.
- **BUR-017 — PARTIAL — P1 — Verify source and data provenance.** Source/claim registries, locators and licensing notes exist, but primary MLC/MLCTS source access, exact rule environments and reuse/redistribution rights remain incomplete. Do not import dictionary material or promote unsupported rules without primary evidence and rights clearance.

### Stage B — expanded evidence-backed phonological model
- **BUR-020 — TODO — P2 — Complete vowel/rime and inherent-vowel derivation.** Source-backed inventory and context-conditioned rules; lexical exceptions explicit. Depends on BUR-017 and Stage A corpus.
- **BUR-021 — TODO — P2 — Model codas and checked syllables.** Explicit orthographic coda classes and evidence-backed surface outcomes. Depends on BUR-020.
- **BUR-022 — TODO — P2 — Model tone/register/phonation alternatives.** Preserve disputed analyses rather than averaging them; define dialect/speaker scope and the evidence that resolves each branch. Depends on BUR-017.
- **BUR-023 — TODO — P2 — Add contextual phonological and allophonic rules.** Every rule must specify domain, ordering/interaction, exceptions, confidence and evidence. Depends on BUR-020/BUR-021/BUR-022.
- **BUR-024 — TODO — P2 — Validate against independent lexical/audio or expert-annotated data.** Separate train/development fixtures from held-out evaluation. Do not claim measured accuracy without a defined reference set and reproducible scoring. Depends on BUR-020–BUR-023.
- **BUR-025 — TODO — P2 — Publish reproducible release.** Fix version, changelog, `CITATION.cff`, license, methods/limitations note, tagged release and Zenodo archive only after repository provenance and release metadata are verified. Depends on BUR-001, BUR-017, and selected release scope.

## Scientific rules of engagement
1. Unicode documentation supports encoding and script mechanics, not by itself the phonological value of every spelling.
2. Keep graphemic parsing, phonological representation, phonetic realization, broad IPA, and Ukrainian practical orthography as separate stages.
3. Do not infer tone, phonation, or allophony from a grapheme pattern unless a source explicitly supports that inference.
4. Every implemented phonetic rule should have source, scope/dialect, confidence/status, counterexamples/limits and regression coverage.
5. Unknown is a valid output. Do not use a successful parser/build as evidence of phonetic completeness.
6. Historical CI claims and old branch notes must be rerun/rechecked before being described as current.

## Checks run in this cycle

- GitHub file fetch: README, pyproject, parser, Unicode module, model, IPA seed, package exports, practical adapter, parser tests, practical tests, practical-transcription documentation, Russian-vs-Ukrainian documentation — successful reads.
- Historical missing-file finding superseded: the handoff now exists, and `CITATION.cff` is present with `NOASSERTION`.
- `.github/workflows/ci.yml` — not found at that exact path.
- `.github/workflows/pages.yml` — verified; latest run `39482511514` on `main` commit `e5bbf24049ec5bb7f6480435e2ea3e07f3e236b8` succeeded, including build, Node tests, browser tests, artifact upload and deployment.
- `package.json` — version 0.2.2; scripts include `build`, `test`, `test:browser`, `validate:data`, and `check`.
- `tests/test_unicode.py` — basic NFC idempotence, dependent-e vowel segmentation and kinzi segmentation tests exist.
- Local test suite/build: NOT RUN in this environment. The remote connector did not expose a local checkout or execute commands.
- Current repository head after this handoff update is `5bc93e81d07d6afbad366c300eae321790b91893`. The prior head `e5bbf24049ec5bb7f6480435e2ea3e07f3e236b8` passed `pytest`, `npm run build`, `npm test`, and `npm run test:browser` in run `39482511445`; Pages build/deployment succeeded in run `39482511514`. The new head's runs `39483042395` (tests) and `39483042499` (Pages) were in progress at last poll. This verifies CI workflow behavior only, not linguistic correctness.

## Exact next step

BUR-001, BUR-010, BUR-011, BUR-012 and BUR-016 are `DONE_VERIFIED` within their explicitly bounded engineering/structural acceptance criteria. Continue BUR-013's independent lexical IPA corpus and BUR-017's primary-source/rights work; expected phonetic outputs remain empty unless supported by exact source locators and independent review. Manual accessibility QA, complete phonological coverage and gold adjudication remain open. Do not claim phonetic completeness or merge old divergent branches wholesale.


## Audit cycle 2026-10-20 — verified baseline and branch reconciliation

### Verified repository state

- Default branch: `main`; current head `e5bbf24049ec5bb7f6480435e2ea3e07f3e236b8`.
- Repository tree fetched recursively; no truncation reported.
- Current files include both `.github/workflows/test.yml` and `.github/workflows/pages.yml`.
- Latest test run: [39482511445](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/39482511445) — success. Verified steps include `pytest`, `npm run build`, `npm test`, and `npm run test:browser`.
- Latest Pages run: [39482511514](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/39482511514) — success. Both build and deploy jobs succeeded; browser test, artifact upload and deployment steps all succeeded.
- The earlier missing-file finding was superseded by later repository state: `CITATION.cff` exists and uses `NOASSERTION`; `docs/references.md`, `data/burmese/sources.csv`, and `data/burmese/source_claims.csv` are present.

### Branch reconciliation

- `fix/adversarial-burmese-phonology`: graph diverged from `main` (11 commits ahead, 3 behind), but its current `src/web/app.js` and `tests/browser/converter.spec.js` blob SHAs match `main` exactly. Do not merge this branch just to retrieve those files; no unique file changes were established in the compared runtime/test files.
- `final-hardening`: diverged and stale relative to `main` (6 commits ahead, 47 behind); only a small set of UI/spec/test files differ in the comparison. No wholesale merge recommended.
- `service-ready`: substantially diverged and stale (33 commits ahead, 50 behind), with older build/workflow/data/UI additions. Treat as historical source for selective review only, not a merge candidate.
- Branch counts are GitHub compare metadata; they are not a measure of correctness.

### Important architecture finding — duplicated runtime engines

The browser converter in `src/web/app.js` contains its own syllable segmentation, contextual rime logic, IPA derivation and Ukrainian rendering. It imports generated data tables, but the central contextual phonology logic is handwritten in JavaScript.

The Python package's `src/burmese_ukrainian/ipa.py` is a much smaller seed mapper: onset plus vowel-sign concatenation, with `conservative_partial` / `analysis_dependent` status. The Python `parser.py` is structural and does not implement the browser's contextual phonology rules. Therefore the browser and Python APIs are not yet two interfaces to one authoritative phonology engine; they have materially different coverage and can disagree on the same Burmese input.

This is the most important reproducibility risk after confirming CI: passing both suites does not establish that the two runtimes implement the same linguistic model. Resolve it before broadening the rule inventory.

### Evidence and coverage findings

- `docs/methodology.md` and `docs/limitations.md` correctly state that the system is incomplete and should preserve uncertainty.
- `data/burmese/coverage.csv` marks several areas partial, including vowels, vowel structures, finals, phonological rules, IPA and Ukrainian correspondences. Prosody/phonation have analytical metadata but only partial testing; do not infer tone or surface phonation from orthography alone.
- `data/burmese/sources.csv`, `source_claims.csv`, `analyses.csv` and `tone_analyses.csv` exist. However, the present claim registry is small compared with the runtime's many contextual exceptions. Before promoting a rule's status, each implemented exception needs traceable source, scope/dialect, uncertainty and a counterexample/limit note.
- `tests/adversarial/README.md` lists useful required categories (canonical order, kinzi, malformed virama, asat ambiguity, medial combinations, unsupported Myanmar-script material, Pali/Sanskrit, mixed scripts, spaces and U+200B), but the current named browser regression cases do not yet constitute a complete gold-standard lexical benchmark.

### Task status update

- BUR-001 — `DONE_VERIFIED`: recursive tree, default branch/head, workflows and latest completed remote CI baseline checked.
- BUR-002 — `IN_PROGRESS`: prior Pages build/deploy and test workflow succeeded; public URL response is not independently verified and current-head workflow runs were pending at last poll.
- BUR-003 — `IN_PROGRESS`: handoff updated; poll current-head runs and record final status.
- New P0: add a shared, versioned golden/adversarial fixture format consumed by both runtimes; compare graphemic boundaries, phonological status, IPA and Ukrainian-candidate status separately.
- New P0: make Python and browser runtime ownership explicit. Preferred long-term design is one authoritative rule engine or generated common rule data with contract tests; do not silently claim parity before a differential test demonstrates it.
- New P1: link every high-impact contextual IPA rule to one or more source claims and an explicitly limited scope; where no reliable source is found, retain a proposal/uncertain status.
- New P1: add a reproducible lexical benchmark with held-out cases and no accuracy percentage until a defensible gold set exists.

### Recommended next work cycle

1. Read the current browser rules and Python package contracts side by side.
2. Create a small shared fixture set for the existing adversarial examples, recording expected parse shape and evidence status separately from exact phonetic output.
3. Add differential/contract tests that make runtime disagreement visible without forcing unsupported IPA.
4. Decide whether the Python library becomes authoritative and the browser consumes its generated rule model, or whether shared declarative rules are generated into both runtimes.
5. Run CI; record exact run IDs and any unresolved cases here before expanding vowel/coda/tone rules.


## Audit cycle 2026-10-20 — Unicode script-range parity fix

### Concrete code change

- Updated `src/burmese_ukrainian/unicode.py` so `is_myanmar()` recognizes U+116D0–U+116FF (Myanmar Extended-C), matching the wider block recognition already used by the browser's `isMyanmarCodePoint()`.
- Added `test_myanmar_extended_c_is_recognized_as_script_not_foreign_text` in `tests/test_unicode.py`, using U+116D0. The test explicitly distinguishes script-block recognition from linguistic support: a recognized Myanmar character is not thereby assigned a Burmese IPA value.
- Code commit: `f76e2476a5a953af5ccb1ad463896578570aecc6`.
- Test commit: `ba7aafa22a7903747c2cc14905f80b3b236b5c57`.
- These are separate sequential commits to `main`; no local test execution is available in this connector environment. CI is the verification gate.

### Why this is in scope

The browser's Myanmar block predicate already included U+116D0–U+116FF, while Python's predicate did not. This was a concrete cross-runtime script-detection inconsistency. The fix aligns block recognition without pretending that Myanmar Extended-C characters belong to the supported Standard Burmese grapheme/pronunciation inventory.

### Current follow-up

- The `tests` workflow for handoff commit `5ad517106dd159232dca0c4d5eae227aa871abc9` completed successfully: [run 39483567569](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/39483567569). Verified steps: `pytest`, `npm run build`, `npm test` and `npm run test:browser`.
- The Pages workflow for the same commit was still `in_progress` when polled: [run 39483567533](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/39483567533). Do not record deployment success until that run completes.
- The main architectural gap remains duplicated browser and Python phonology. Next: add a shared, versioned adversarial fixture corpus and differential/contract tests without forcing unsupported IPA values.

## Follow-up cycle — Extended-C unsupported-status contract

- Test workflow for commit `5ad517106dd159232dca0c4d5eae227aa871abc9` completed successfully: [39483567569](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/39483567569). All listed steps passed, including `pytest`, build, Node tests and Playwright browser tests.
- Pages workflow for that commit remained in progress at last poll: [39483567533](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/39483567533). Deployment is not yet recorded as successful.
- Added a second regression to `tests/test_unicode.py` on commit `b93e30cb59e563782216e9b86895fa5bb7f08ab1`: U+116D0 must be recognized as Myanmar script but parsed as `unsupported_or_malformed`, with top-level uncertainty and the original grapheme preserved. This guards the distinction between broad Unicode script detection and actual Burmese inventory support.
- CI for `b93e30c` has not yet been polled; this change is pending remote verification.
- Next engineering milestone remains the shared adversarial fixture corpus and differential tests between Python and browser engines. Avoid inventing IPA expectations for fixtures unless a source-backed gold analysis exists.

## Follow-up cycle — CI caught a test-fixture escaping error

- Investigated failing Python CI on `ddad3bc4`: `pytest` reported 1 failed / 17 passed. The new test passed the literal ten-character string `\\U000116D0` rather than the actual supplementary Myanmar code point; this was a test construction bug, not evidence that the parser failed to preserve the character.
- Corrected the test in commit `0f5a7217973bb908e4186ce0516b534ba237be0c` to use `character = chr(0x116D0)`, and assert that the parser preserves that actual character. This avoids Python-source escaping ambiguity.
- The corrected commit's CI is pending and must be polled. The earlier Extended-C parser contract is not considered verified until this corrected test passes.
- CI runs for `b93e30cb` and `ddad3bc4` failed at `pytest` for the same escaping issue. The Pages run for `ddad3bc4` succeeded, but that does not override the failing test workflow.


## Follow-up cycle — shared Unicode contract fixture (2026-10-20)

- The corrected Extended-C parser test and handoff commit `1c81088356907c8f6665dcc32d17b00a9a2a49bc` passed the test workflow: [39484295230](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/39484295230). This confirms the parser contract test is now green; it does not establish support for Extended-C pronunciation.
- Added `tests/fixtures/shared_unicode_contract.json` with a versioned, source-neutral contract for U+116D0: Myanmar-script recognition is broad, while Burmese inventory analysis remains explicitly unsupported. The fixture stores separate Python and browser expectations because their APIs and analysis depth currently differ.
- Added `tests/test_shared_unicode_contract.py` to read the JSON fixture and assert Python structural status, code point identity, and grapheme preservation.
- Updated `tests/browser/converter.spec.js` to consume the same fixture and assert browser `UNSUPPORTED` status without ordinary passthrough diagnostics. Updated `tests/adversarial/README.md` to document the fixture contract and prohibit unsupported IPA gold labels.
- These changes are sequential commits: fixture `cd7204ee`, Python consumer `021ab06b`, browser consumer `c598c69d`, fixture documentation `2fbb39df`.
- CI for the browser-consumer commit is running as [39484565457](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/39484565457); Pages is queued. Poll both before marking this milestone verified. Later commits may supersede these run results.
- Scope limitation: this is a shared regression contract, not yet a full differential test of linguistic outputs. It deliberately does not prescribe IPA or Ukrainian transcription for U+116D0. Next: expand fixture categories only where expectations are defensible, then add more robust API-level contract comparisons between the Python parser and browser engine.


### Verification update and corpus expansion — 2026-10-20

- CI and Pages both succeeded for commit `289765d9`: [tests 39484629387](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/39484629387), [Pages 39484629321](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/39484629321). The first shared-fixture implementation is verified on that commit.
- Expanded `tests/fixtures/shared_unicode_contract.json` in commit `990a150a3305ddb75f32259e6b5c32e5cef10b99` with U+A9E0 (`ꩠ`), complementing U+116D0. Both are broad Myanmar-script code points that must remain explicitly unsupported by the current Burmese analysis inventory. The existing browser suite already has direct coverage for U+A9E0; the new shared fixture now ties it to the Python parser test as well.
- CI for `990a150a` has not yet been polled. Do not call the expansion verified until the latest workflow completes successfully.
- This fixture corpus currently covers Unicode support-boundary contracts, not complete phonological differential testing. Next priority is to add a small, carefully scoped structural corpus for malformed virama and canonical normalization, with only expectations supported by the parser's documented structural model; then investigate shared browser/Python result schema without fabricating identical outputs where implementations are intentionally different.


### Fixture correction — Unicode block label/code point mismatch

- CI for expanded fixture commit `990a150a` caught a real test-data error: the visible character `ꩠ` normalizes to / is represented as U+AA60 in the Python parser, not U+A9E0. The failure was in the fixture's asserted code point, not in parser support detection: [CI run 39484941062](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/39484941062) reported 18 passed, 1 failed.
- Corrected the fixture case to `myanmar-extended-b-aa60` with expected `U+AA60` in commit `4c9ba6f36abbc61780f8253a2c39526567da474a`. The case remains explicitly unsupported by the current Burmese inventory. Do not claim this correction is verified until CI on the corrected commit succeeds.
- This illustrates why fixture code points are asserted from actual code points, not inferred from a glyph's appearance or a previous test's label.



## Evidence-gated phonology and external G2P cycle — 2026-10-20

### Files added
- CITATION.cff: citation metadata for the research prototype; license is NOASSERTION pending an owner decision.
- docs/audits/current/PHONOLOGY-COVERAGE-AUDIT-2026-10-20.md: layer-by-layer implementation status and measurable coverage limits.
- docs/audits/current/G2P-ENGINE-AND-LICENSING-AUDIT-2026-10-20.md: Epitran and myG2P assessment and a reproducible benchmark protocol.
- THIRD_PARTY_NOTICES.md: separates project license status from third-party code/data/model rights.
- data/burmese/phonology_corpus.csv: six structural probe rows; all are explicitly STRUCTURAL_ONLY and have no IPA or Ukrainian gold label.
- README.md: links the audits and states that word-level IPA and Ukrainian name accuracy are not measured.

### Current layer inventory
- Unicode normalization: partial; Python supports NFC/NFD/NFKC/NFKD while browser uses NFC. Cross-runtime canonical-equivalence tests remain needed.
- Myanmar block recognition: shared structural/status contract tests cover unknown code points in extended blocks; this is not phonology.
- Segmentation, consonants, kinzi, medials, vowels and codas: partial; structural parser and browser engine are separate implementations.
- Tone/register/phonation: documented competing analyses only; no complete runtime derivation verified.
- Allophony: some browser contextual rules, not a complete evidence-traced rule engine.
- IPA: partial seed mapper in Python and a separate richer browser derivation; no independent gold corpus and no measured agreement.
- IPA-to-Ukrainian: table-driven partial policy with uncertainty states; many choices remain project hypotheses, not official norms.
- Uncertainty handling: partial; align status contracts and test that no unsupported case receives a confident-looking string.

### External engine decision
Epitran lists mya-Mymr but classifies Burmese as limited support due to orthographic ambiguity. It is retained as a candidate control/baseline, not accepted as primary G2P. The package-code metadata reports MIT-Modern-Variant, but mapping/data provenance still needs component-level review. myG2P declares CC BY-NC-SA 4.0 for its pronunciation dictionary; do not bundle or copy its entries without a separate compatibility/rights review. No external engine has been benchmarked against a verified independent corpus in this cycle.

### License decision
GitHub reports no detected license and there is no root LICENSE file. This cycle intentionally did not choose a license on behalf of the project owner. CITATION.cff uses NOASSERTION. The next release gate is an explicit maintainer decision on source-code licensing and a separate corpus/data policy.

### Corpus measurement
Six seed rows exist but all are structural probes, not phonological gold entries. Verified independently adjudicated lexical IPA gold entries: 0. Word-level IPA accuracy, Ukrainian name-level accuracy and browser/Python agreement: not measured. Do not interpret "not measured" as 0% accuracy.

### CI
The earlier commit 2e1729d5 passed tests and Pages:
- tests: https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/39485011447
- Pages: https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/39485011474

New audit files triggered several workflows because each file was committed independently. At the time of this handoff update, the latest README commit 4ba1b812 had queued tests run https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/39487858083 and Pages run https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/39487858082. Poll the latest runs before claiming the audit-file set passes CI.

### Next work
1. Poll the latest tests and Pages deployment for the final commit; fix any failures rather than treating queued runs as success.
2. Obtain exact source page/table/entry locators and build the first independently adjudicated lexical IPA gold entries; do not fill blank seed IPA fields from intuition.
3. Run the optional Epitran benchmark in a separate, pinned environment and preserve raw outputs plus artifact hashes; current repository CI does not install Epitran.
4. Establish layer-specific statuses and differential tests; do not force Python and browser into identical outputs where their intended contracts differ.
5. Decide project code/corpus licensing with the maintainer before adding third-party dictionary data or a root LICENSE.


### Canonical normalization regression and CI correction — 2026-10-20

- Added a Python regression in `tests/test_unicode.py` for canonical equivalence U+1026 versus U+1025 U+102E; it checks normalization and segmentation equality only, not a phonetic claim.
- Added a Playwright regression in `tests/browser/converter.spec.js` comparing browser syllable and IPA displays for the two canonical spellings.
- The first browser assertion used Playwright `toHaveText` against a value captured with `innerText`. CI exposed whitespace normalization by the matcher, not a phonology mismatch. The test now compares exact `innerText` values.
- Fix commit: `46a57a4b7cf37aa39fa5cafaacf7589c1927698a`.
- CI for that commit: tests workflow passed, including pytest, npm build, npm unit tests and all 40 Playwright tests: https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/39494898579. Pages build/browser checks passed; deployment was still in progress at the time of this note: https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/39494898537.
- The test demonstrates equivalence of the current browser display for this one canonical pair only. It does not establish lexical IPA accuracy, complete Burmese normalization coverage, or full Python/browser phonological agreement.

### Evidence and corpus guardrail

- `data/burmese/phonology_corpus.csv` contains six structural regression probes, not six gold IPA entries. Their IPA and Ukrainian target fields remain blank intentionally.
- The current audited count of independently adjudicated lexical IPA gold entries remains **0 verified**. Word-level IPA accuracy, Ukrainian name-level accuracy and full cross-runtime phonological agreement remain unmeasured.
- Epitran `mya-Mymr` is a candidate baseline only: upstream describes Burmese support as limited due to orthographic ambiguity. Any benchmark must pin versions, record exact raw outputs and use independently adjudicated source-located targets.
- Do not copy/bundle `myG2P` dictionary entries without a licensing/compatibility review; its repository declares CC BY-NC-SA 4.0. Keep engine code, mapping files and lexical data licenses separate.
- Project license remains unresolved; `CITATION.cff` uses `NOASSERTION` rather than guessing an owner decision.

### Epitran inspection and benchmark harness — 2026-10-20

- Inspected Epitran v1.35.0's release-tagged `mya-Mymr` map, preprocessor and postprocessor files. The map is a compact orthography/chunk substitution table; the preprocessor is empty; postprocessing handles medial insertion and selected schwa deletion but does not reconstruct tone. This is static inspection, not an executed engine benchmark.
- Added `scripts/benchmark_g2p.py`, an optional local runner that imports Epitran only when invoked, preserves raw outputs, records package/corpus/mapping hashes when available, and leaves accuracy `null` when there are no verified gold rows.
- Benchmark scoring requires `GOLD_VERIFIED`, non-empty expected IPA, a source ID present in `data/burmese/sources.csv`, a precise non-pending source locator, and non-empty IPA convention, scope, analysis level, reviewer and uncertainty notes. Structural-only probes cannot be counted as accuracy examples.
- Added contract tests for structural-only non-scoring, source-located gold scoring, and corpus status integrity.
- Related changes include the G2P audit, README usage instructions, `scripts/benchmark_g2p.py`, and `tests/test_contracts.py`. The runner has not yet been executed against an installed Epitran environment.
- CI for the source-registry guard commit `e257cc89` was still running at the time this handoff was prepared: tests https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/39495318894; Pages https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/39495318893. An earlier benchmark-runner test run on `6d73bf23` passed, but it predates the source-registry guard and is not a substitute for the latest run.



### Continuation execution — 2026-10-21

- Dedicated branch: `feat/burmese-phonology-coverage-gates-2026-10-21`, based on `main` at `81ad16ff252c0e8c59d3e5118b58216e5bad70bf`. The branch is carried by draft PR [#4](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/4); it has not been merged. Existing branches `final-hardening`, `fix/adversarial-burmese-phonology`, and `service-ready` were inspected and left untouched.
- Added `docs/audits/current/EXECUTION-STATUS-MATRIX-2026-10-21.md` as the canonical status ledger and `tests/test_ipa_status_contract.py` to keep parse success separate from phonological certainty.
- Extended `data/burmese/phonology_corpus.csv` with explicit `ipa_convention`, `scope`, `analysis_level`, `reviewer`, and `uncertainty_notes` columns. All six rows remain `STRUCTURAL_ONLY`; their new metadata fields remain blank intentionally.
- Tightened `scripts/benchmark_g2p.py`: a `GOLD_VERIFIED` label is insufficient by itself; rows missing any adjudication metadata are excluded from scoring. Raw outputs and metadata are retained in the benchmark report.
- Added `tests/test_benchmark_g2p.py` for three cases: all current structural probes remain unscored, incomplete adjudication metadata remains unscored, and a fully documented synthetic unit-test fixture can be scored. The synthetic fixture is not Burmese linguistic evidence and is not part of the corpus.
- Preserved and verified the existing browser test that consumes `tests/fixtures/shared_unicode_contract.json` and checks that recognized Myanmar-script characters outside the supported Burmese inventory are marked `UNSUPPORTED`, not passed through as ordinary foreign text. The complete existing browser suite was restored after an intermediate edit accidentally omitted its final tests; no existing browser regressions are intentionally removed.
- Verified CI run #259 at implementation commit `1045735c244e96c898c3a675f15ad68f6b79151a`: `pip install -e ".[test]"`, `pytest` (**32 passed**), `npm install`, `npm run build`, canonical web-data validation, generated-data drift check, Playwright installation, and `npm run test:browser` (**40 passed**) all succeeded. Run: https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/39571014041.
- Added `tests/test_schema_validation.py` and made CI install the `.[test]` extra. CI now checks the schema definitions, validates representative parser outputs, runs web-data validation/build, and verifies that regenerating `src/web/generated/data.js` leaves no diff. These checks passed in run #251; schema validation still does not cover every source/claim registry row. The optional Epitran benchmark remains unrun, and no Epitran accuracy or phonological accuracy is claimed.
- Gold-corpus status remains **0 verified lexical IPA entries**. The next linguistic acceptance gate is exact source locators plus independent adjudication for each candidate entry; do not promote `ကေ`, `ကော်`, `ကြည်`, `စွယ်`, `မြန်`, or `ယူ` from structural probes without that evidence. Root code/corpus licensing remains an owner decision.


### Website publication update

- The homepage now prominently identifies the converter as a research preview and warns that there are no independently verified lexical IPA gold entries, so output may be incomplete or hypothetical.
- `system.html#validation-status` now publishes the current validation state: 0 verified lexical IPA gold entries, 6 structural-only probes, and the last verified CI suite counts (32 Python tests and 40 browser tests). It links to the execution matrix.
- Added a browser regression that checks the public warning, corpus counts, and matrix link. These changes are on the same feature branch and will be published to GitHub Pages after the reviewed PR is merged and the Pages workflow succeeds.
- The public site is intentionally described as a research prototype, not a validated transcription standard. The linguistic acceptance blocker remains independent adjudication of source-located lexical IPA examples.


## Handoff update — pinned Epitran smoke workflow (2026-10-24)

- Branch: `ci/optional-epitran-smoke-2026-10-24`.
- Added `.github/workflows/optional-epitran-benchmark.yml`: installs `epitran==1.35.3` only in an isolated GitHub Actions job, runs `scripts/benchmark_g2p.py`, and uploads `artifacts/burmese-epitran-raw-output.json` for 30 days.
- Existing strict score gate is retained: current corpus rows are STRUCTURAL_ONLY; no gold row means accuracy, exact-match count and denominator remain null/zero as appropriate. Epitran remains a candidate baseline only, especially given limited Burmese support and absent tone reconstruction.
- Update the execution matrix in place; task status is IN_PROGRESS pending workflow run and artifact inspection. Gold-corpus work remains BLOCKED until exact source locators and independent adjudication exist. Do not copy myG2P data.


## Handoff update — Epitran smoke verified; scoring still blocked (2026-10-24)

- First workflow [40092549134](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40092549134) exposed a real harness bug: local `import importlib.resources` shadowed the module used for `importlib.metadata.version`, causing `UnboundLocalError` after Epitran ran. Fixed by `from importlib import resources`; added a regression test.
- Successful rerun: [40092717790](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40092717790). Epitran 1.35.3 / Python 3.12.15; 6 raw outputs, 0 runtime errors; corpus SHA-256 `bc7d4f138581b7cfd48594b41891a26ec45123ea4488af977b48567201f0b19b`; mapping SHA-256 `de8660a0cdccb4192993d423342ad775a59ade19b8081829eb70da18f291dfe4`; artifact SHA-256 `1ca54b638897f41f124147df0744f9929e651757b720552082d701748794e475`.
- Raw candidate outputs: `ကေ → ke`; `ကော် → kaʊʔ`; `ကြည် → t͡ɕi`; `စွယ် → səwɛ`; `မြန် → məjaɴ`; `ယူ → ju`. All six rows remain STRUCTURAL_ONLY. Report confirms `eligible_verified_gold_count=0`, `exact_match_count=null`, `exact_match_accuracy=null`.
- Raw-output smoke is DONE_VERIFIED; linguistic scoring remains BLOCKED by exact source locators and independent adjudication. No engine promoted to production and no myG2P entries copied.


## Final checkpoint — Burmese Epitran smoke and test suite (2026-10-24)

Code branch merged to main at `b71e2075b1e7dcebd17b54164bc017eb99eececd`; the last code-tested head was `fa5a5e7dbb292b88d05bc8cadb3e35ac2809c08d`. Verification run 40093021155 passed: pytest, npm build, generated-data drift validation, npm tests, and Playwright browser tests. Optional Epitran run 40093021146 passed using Epitran 1.35.3 and Python 3.12.15.

The six structural probes produced raw candidate outputs ke, kaʊʔ, t͡ɕi, səwɛ, məjaɴ, ju. Corpus SHA-256 bc7d4f138581b7cfd48594b41891a26ec45123ea4488af977b48567201f0b19b; mapping SHA-256 de8660a0cdccb4192993d423342ad775a59ade19b8081829eb70da18f291dfe4; empty preprocessor SHA-256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855; postprocessor SHA-256 0eac185c50b19b7c2682d1395afad97a7662a5ff22e2344195eb0d3ffcbed7af; artifact ZIP SHA-256 6abad56759caa47868dee8af5e82068c143f810336454099ba9c149dc74e8f09. Gold count is zero and accuracy is null. This remains a raw-output smoke run only; no production dependency was added.


## Final merge checkpoint — Burmese Epitran raw-output harness (2026-10-24)

- PR [#9](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/9) merged to main at `b71e2075b1e7dcebd17b54164bc017eb99eececd`.
- Code-tested head `fa5a5e7dbb292b88d05bc8cadb3e35ac2809c08d`: full test/build/browser suite [40093021155](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40093021155) passed; pinned Epitran run [40093021146](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40093021146) passed and artifact inspected.
- Artifact SHA-256 `6abad56759caa47868dee8af5e82068c143f810336454099ba9c149dc74e8f09`; Epitran 1.35.3, Python 3.12.15; corpus SHA-256 `bc7d4f138581b7cfd48594b41891a26ec45123ea4488af977b48567201f0b19b`; mapping SHA-256 `de8660a0cdccb4192993d423342ad775a59ade19b8081829eb70da18f291dfe4`; preprocessor empty hash `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`; postprocessor hash `0eac185c50b19b7c2682d1395afad97a7662a5ff22e2344195eb0d3ffcbed7af`.
- Six structural probes, zero runtime errors, verified gold count zero, exact-match count and accuracy null. External Epitran remains a candidate-only comparator; no data was copied from myG2P and no production dependency was added.


Authoritative readiness checkpoint — 2026-10-24 12:38 UTC

- Current main HEAD: b7a44e6e0ff7ec0010d58c30c2ceb0101e72761b.
- Current-main test run 40093806758 and deployment 40093806746 passed.
- The Epitran 1.35.3 smoke is repeatable but unscored: six structural probes, zero runtime errors, independent gold count 0, accuracy null. Artifact SHA-256 6abad56759caa47868dee8af5e82068c143f810336454099ba9c149dc74e8f09.
- Remaining blocker: source-adjudicated lexical corpus and tone-aware evaluation. No Epitran production dependency; no gold IPA inferred from grapheme mapping.

## Authoritative current-head checkpoint — 2026-10-25

This note supersedes earlier handoff statements that current-main checks or the Epitran smoke were still pending.

- Current `main`: `32f6f3da9328aa96e746d63b63912c4e64793646`.
- Main tests [40128844973](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40128844973), Pages deployment [40128844976](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40128844976), and optional Epitran smoke [40128845097](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40128845097) all completed successfully.
- This verifies software checks and candidate raw-output execution, not phonological accuracy. Six structural probes; independent gold count 0; accuracy null. The separate source-adjudicated corpus, tone/phonation and contextual phonology work remains open. Do not copy unlicensed external corpora or enable Epitran in production.

## Final current-main verification and smoke checkpoint — 2026-10-25

- Workflow-trigger fix PR #24 merged as `c012023e5ae4fdd4257d2c59b0cbbbb369021f8b`. It removes evidence-only registry/benchmark-doc changes from automatic Epitran smoke triggers while retaining manual dispatch and executable input/source/script changes.
- Post-merge current-main tests and deployment are still being verified separately; do not claim them green until their push runs finish.
- Current-main optional Epitran smoke [40134067758](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40134067758) passed. Inspected artifact [12576415800](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40134067758/artifacts/12576415800), ZIP SHA-256 `6ff7fd5d70f386d76eefb37d50d2718d9de3f4e410749cf94848af9afeab788c`; Epitran 1.35.3 / Python 3.12.15; 6 outputs, 0 runtime errors. Corpus/mapping/pre/post hashes are recorded in the registry. Gold count remains 0 and accuracy null.
- This is raw-output smoke evidence only. Phonological coverage, tone-aware evaluation, source-located lexical gold, Python/browser parity and owner licensing decisions remain open.


## IPA withholding for unresolved coda/prosody — 2026-10-25

- PR #26: https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/26
- The IPA adapter now withholds a syllable-level IPA result when parsed coda/asat or prosodic marks lack an evidence-backed surface realization, rather than silently dropping that material. Regression tests cover a dangling virama, unresolved asat coda and unresolved prosodic mark.
- Workflow for the original test-only commit [40192527691](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40192527691) passed. The follow-up implementation/test commit `495d34517c29540982791653f5e4b35bc2a1a856` had workflow `40192661638` still in progress at this checkpoint; do not mark this follow-up verified until that run completes successfully.
- This is conservative correctness hardening, not a claim of complete Burmese phonology. Independent gold count remains 0; contextual vowel realization, tone/phonation and source-adjudicated lexical data remain open.


## Anusvara IPA-withholding correction — 2026-10-25

- Branch: `fix/burmese-withhold-unresolved-anusvara-20261025`; PR [#28](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/28).
- Defect: `VOWEL_SIGNS` parses U+1036 ANUSVARA as an orthographic vowel sign, while `ipa.py` used an empty-string placeholder for it and filtered empty mapped values. Consequently `to_ipa("ကံ")` returned `k`, silently deleting unresolved nasal/coda material.
- Test-first evidence: [run 40195598572](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40195598572) failed on the new regression as expected: actual syllable IPA was `k` instead of `None`.
- Fix: both the Python IPA adapter and browser `deriveIpa()` now withhold the whole syllable whenever an anusvara sign is present, until its contextual nasal/coda realization has an evidence-backed rule. The browser regression also verifies `#ipa` shows the unresolved placeholder, Ukrainian output remains unavailable, and aggregate status is `NOT_ESTABLISHED`. Neither runtime guesses a nasal consonant or claims a new IPA mapping.
- Verification: post-fix Python-only run [40195614032](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40195614032) passed. After adding the browser guard and Playwright regression, exact branch-head run [40196136958](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40196136958) **passed** pytest, npm build, generated-web-data check, npm tests, and Playwright browser tests.
- This closes one conservative adapter defect only. Complete contextual vowels, codas, tone/phonation, Python/browser parity, independent lexical IPA gold, and accuracy measurement remain open; gold count is still 0.


## Inherent-vowel withholding correction — 2026-10-25

- Follow-up defect found while checking the Python/browser boundary: Python emitted `k?` for bare `က`, while the browser supplied an unqualified `a` and returned `ka`. The current adapter has not yet established the inherent-vowel realization for every context, so these outputs contradicted the conservative evidence gate.
- Fix: Python now returns no IPA when the parsed vowel object is absent or has no explicit signs; browser removes the unconditional open-syllable `a` fallback. Separately licensed contextual patterns remain available; this change does not erase those rules.
- Regression coverage: `tests/test_ipa_status_contract.py` asserts bare `က` has no syllable IPA, status `analysis_dependent`, and aggregate placeholder `?`; Playwright checks browser IPA is withheld, Ukrainian output is `—`, and status is `NOT_ESTABLISHED`.
- Exact-head CI is pending at [run 40196926842](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40196926842) for code commit `7cfbe105e6e26b0321bf07013748e9f1eea77f0c). Do not call the change verified until Python, generated-data, npm, and browser checks finish.
- This is a conservative adapter correction, not a claim that every Burmese inherent vowel is unresolved. Context-specific rules must be separately source-adjudicated and tested. Independent gold remains 0 and accuracy remains unmeasured.


### Follow-up: preserve contextual inherent-vowel rules

- The first attempt to remove the browser's generic inherent-vowel fallback failed existing browser regressions for `ရှ` and `မင်္ဂလာ` (run [40196926842](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40196926842)). That change was too broad: it suppressed contextual cases already represented by the engine.
- Narrowed the guard to an **isolated one-codepoint bare consonant input only**. Existing contextual fallbacks remain intact for multi-grapheme input; Python and browser both withhold the isolated bare-consonant result. This is a deliberate conservative boundary, not a general claim that inherent vowels are unresolved in all contexts.
- Exact revised code-head CI is [40197108302](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40197108302); pending at this checkpoint. Earlier failures are retained as honest regression evidence, not hidden.


## Post-merge checkpoint — 2026-10-25

- PR #28 merged to `main` as `62cb4ab49bd88736faea89f2b378d10b009ce640`.
- Exact PR-head workflow [40197390660](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40197390660) passed after the inherent-vowel guard was narrowed to isolated bare consonants; contextual fallbacks remain intact.
- This verifies the specific anusvara-loss and isolated-bare-input contracts. It does not establish the contextual vowel/coda system, tone/phonation, full Python/browser parity, or independent accuracy. Independent gold remains 0.


## Empty-input contract regression — 2026-10-25

- `parse_burmese` previously treated empty input as successful because `all([])` is true. It now returns explicit `empty_input` for empty or whitespace-only strings and does not synthesize grapheme/syllable records.
- Regression tests cover `""`, ordinary spaces, and tab/newline-only input. The phonological IPA status remains unchanged for non-empty input.


- Post-merge evidence: PR #30 merged as `6d1ecc79d8dff72cd8a6476bd832a5047515c720`; exact-head CI [40209303104](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40209303104) passed. The fix corrects only the empty-input API status and does not change phonological output for non-empty inputs.


## Boundary-aware bare consonants and Unicode control rejection — 2026-10-25

- The first browser run for the boundary-aware bare-consonant guard failed only because the assertion expected the English string `not established` while the UI correctly displays Ukrainian `не встановлено`. Updated the test to match the user-facing language; no runtime behavior changed for that assertion.
- Also fixed a Python/browser gap: DEL/C1 controls were treated as ordinary non-Myanmar text in the browser and copied through, while Python marked them unsupported. Browser segmentation now isolates C0/C1 controls except tab/LF/CR and routes them through the unsupported-input status path.
- Shared Unicode fixture cases cover U+007F and U+009F and are consumed by Python and Playwright tests. This is input integrity/parity, not phonological gold.
- Exact-head CI [40211417858](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40211417858) passed Python tests, web data validation/build, generated-data drift and Playwright browser tests. This was a standard CI run, not an external Epitran smoke.


## Burmese source-to-rule evidence traceability gate — 2026-10-25

- PR [#37](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/37) merged as `7afa5fd727051f9904a83d817761434c3fad1c4a`.
- Added `CLM-PHON-001` for Mooney & Repetti-Ludlow (2021) and extended `data/burmese/phonological_rules.csv` with `claim_id`, `source_locator`, `scope`, and `test_reference`. The existing `NO_DIRECT_TONE_VOWEL_RULE` remains `analysis_dependent`; the claim is scoped to the vowel alternations analyzed in that paper and is not a universal prohibition on tone-segment interactions.
- Added `tests/test_source_rule_evidence.py`, which verifies unique rule IDs, registered source/claim references, source-ID agreement, a non-empty locator and scope, valid evidence status, and existence of a referenced test file.
- Exact-head full test workflow [40220190045](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40220190045) passed. This is provenance/contract evidence, not a phonological accuracy benchmark. Independent adjudicated Burmese IPA gold remains 0.
- Matrix status: source → claim → rule → test traceability is `DONE_VERIFIED` for the current rule rows. The broader tone/register/phonation model, vowel/coda coverage and independent lexical gold corpus remain unresolved.


## Unicode-backed misplaced-virama evidence link — 2026-10-25

- Added `CLM-ORTH-001` to `data/burmese/source_claims.csv`, scoped to modern Burmese orthographic structure and U+1039, using Unicode 18.0.0 §16.3.1 / Table 16-4. The claim is structural; it does not assert IPA for the affected forms.
- Added `MALFORMED_VIRAMA_WITHHOLD_IPA` to `data/burmese/phonological_rules.csv` as a traceable guard: U+1039 not immediately followed by a base consonant in the parsed conjunct must remain invalid and must not be silently discarded into plausible IPA/Ukrainian output.
- Extended `tests/test_source_rule_evidence.py` to assert source/claim/rule/test linkage and distinguish the orthographic source from phonetic evidence.
- Exact-head CI is pending. No local test execution is claimed. Acceptance: all schema/source-rule tests, Python tests, build and browser tests pass on this exact branch head.
- This documents an existing malformed-input guard; it adds no phonetic realization and no independent Burmese IPA gold. Independent gold remains 0.


## Romanization → IPA → Ukrainian result order — 2026-10-29

- Open draft PR [#47](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/47) adds a separate Burmese romanization result before IPA and Ukrainian practical transcription.
- Engine: vendored Mya2Rom 0.4.4, profile `MLCTS2` (modified MLC/SEALang transcription), licensed CC-BY-SA-4.0 with upstream license and attribution notice preserved. The upstream project documents limitations for stacked forms, some asat forms, sandhi, alternate pronunciations, and Pali/Sanskrit-derived words. The output is not a pronunciation gold standard.
- Exact-head CI for `e79c03aa97f7a7e171e8477e6488c7007d45b69c`: [tests run 40780283987](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40780283987) **passed**, including existing Python/web checks and Playwright browser tests. Added browser regression checks the documented `မြို့ → mjou.` output and the visible Romanization → IPA → Ukrainian order.
- Status: UI/engine integration **PARTIAL / CI-PASS**. Existing Burmese IPA and Ukrainian candidate limitations are unchanged; romanization is an independent output and does not repair the unresolved lexical IPA gold gap.
- Next acceptance gates: broaden source-backed MLCTS2 fixtures, manually inspect punctuation/mixed-script behavior and copy controls, review share-alike attribution obligations, and retain the research-grade warning. Keep PR draft pending owner review.


## Publication checkpoint — 2026-10-29

This checkpoint supersedes earlier notes in this handoff saying the romanization PR was open/draft.

- PR #47 was merged to main as 977548d3044ff0645ec80e96886f59983243b4b8.
- Exact post-merge tests [40782829530](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40782829530) passed, including npm build/tests and Playwright browser regression.
- Exact post-merge GitHub Pages deployment [40782829421](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40782829421) passed and reported URL: https://clippyfirst.github.io/Burmese-Ukrainian-Phonetic-System-/
- Published output order: Burmese romanization (MLCTS2) → IPA → Ukrainian practical transcription. Mya2Rom profile and phonological coverage limitations remain as documented above.
- Remaining acceptance gates include more sourced MLCTS2 fixtures, manual punctuation/mixed-script/copy QA, and licensing review. Publication does not mean linguistic completeness.


## Cross-language Ukrainian target policy checkpoint — 2026-10-30

The shared target conventions are now explicit in the central Ukrainian Phonetic Inventory and implemented in the Burmese practical layer:

- aspiration is marked after the corresponding Ukrainian consonant with ASCII apostrophe: к', т', п', с', ч';
- /h/ → г, /ɡ/ → ґ, genuine /x/ → х;
- Burmese /tɕ/ → ч and /dʑ/ → дж;
- /ʔ/ is not aspiration and never triggers the apostrophe marker;
- /θ~ð/ remains a conservative, explicitly ANALYSIS_DEPENDENT candidate, not a claimed exact Ukrainian equivalent.

The exact PR #49 head `e43c4e0121d9f29bc942e5f470d795c114c2085e` passed the full workflow [41075332863](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41075332863): Python tests, generated browser data, build, Node tests and Playwright. Current continuation branch is `fix/shared-ukrainian-phonetics-2026-10-30`; PR #49 is draft. PR #48 remains untouched.

This is a target orthography policy update only. It does not increase the count of independently adjudicated Burmese IPA gold examples (still 0), does not establish accuracy, and does not close the previously listed phonology, tone/register, corpus or licensing tasks. Keep the research-grade limitation visible.


## Final main / Pages checkpoint — 2026-10-31

- Final main commit: fff943db823ae5ca0f4fed50b572cc75cb743f84.
- PR #54: MLCTS profile and onset matrix; PR #55: two separate method tabs; PR #56: production asset copy, multi-page build and preview-based browser tests.
- PR #48 was closed as superseded by #56; its old branch was left intact. PR #53 styling work remains open and untouched.
- Main verification [41231199684](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41231199684) passed: pytest 63 + 29 subtests; Node 3/3; Playwright 48 against the built artifact.
- Pages deployment [41231199596](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41231199596) succeeded: https://clippyfirst.github.io/Burmese-Ukrainian-Phonetic-System-/ .
- Final statuses: MYA-ROM-PROFILE-001 DONE_VERIFIED; MYA-ROM-MATRIX-ONSET-001 DONE_VERIFIED; MYA-ROM-MATRIX-001 PARTIAL; MYA-ROM-UA-001 TODO; MYA-PAGES-ARTIFACT-001 DONE_VERIFIED; MYA-PHONETIC-COVERAGE PARTIAL/BLOCKED pending independent lexical gold and expert adjudication.
- The romanization tab's Ukrainian result is intentionally PARTIAL. Do not claim full romanization coverage until a complete source → MLCTS → Ukrainian syllable matrix and adapter pass exact coverage tests.


## Browser output integrity regression — 2026-10-31

- PR [#64](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/64) merged as `d0b7f6351a4151b974ec9ee379f81f7a06da9613`.
- Root cause: `convert()` concatenated `s.uk?.text || ""`; a Myanmar segment with no established Ukrainian candidate therefore vanished from the aggregate output. The browser reproduced this with `ကာ ꩠ` → `ка ` while the second unit was explicitly UNSUPPORTED.
- Fix: the browser output now preserves unresolved/unsupported source units as `⟦source⟧`; the status rank also withholds partially mapped syllables instead of emitting a misleading partial candidate. The contextual initial `/j/` + vowel rule is treated as one target unit so the existing `/juː/ → ю` behavior remains valid.
- The user-supplied Burmese greeting sentence is now a Playwright regression. It reconstructs the normalized source exactly from rendered analysis rows; it does not assert unreviewed IPA or Ukrainian gold. Unsupported target units remain marked.
- Exact PR-head workflow [41238825573](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41238825573) passed pytest 64 + 29 subtests, Node 4/4, Vite build, generated-data drift check and Playwright 50/50 against the built artifact.
- Status: output-integrity and sentence-source-reconstruction tasks DONE_VERIFIED; full sentence-level phonetic accuracy remains BLOCKED/EVIDENCE_LIMITED by absent independent lexical IPA gold and incomplete target mapping. The MLC primary-source blocker and MLCTS-to-Ukrainian adapter TODO are unchanged.
- Pages deployment [41238926334](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41238926334) completed successfully and published `d0b7f6351a4151b974ec9ee379f81f7a06da9613` at https://clippyfirst.github.io/Burmese-Ukrainian-Phonetic-System-/. Main workflow [41238926148](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41238926148) passed after merge.


## IPA gold corpus implementation checkpoint — 2026-11-01

### Current task ledger

| Task | Status | Evidence / remaining acceptance |
|---|---|---|
| IPA-GOLD-SCHEMA-001 | DONE_VERIFIED | Four versioned JSON Schemas; empty JSONL templates; validator and regression tests in exact-head CI |
| IPA-GOLD-DOUBLE-ANNOTATION-001 | PARTIAL | Enforces two distinct annotators and third independent adjudicator; actual blind collection needs qualified human annotators and controlled intake |
| IPA-GOLD-ADJUDICATION-001 | PARTIAL | Agreement/resolved/unresolved semantics and rationale validation implemented; no real adjudicated rows exist |
| IPA-GOLD-SPLIT-001 | DONE_VERIFIED | Deterministic SHA-256 split assignment, preserves frozen assignments, prevents lexeme-group leakage; current manifest empty |
| IPA-GOLD-EXPORT-001 | DONE_VERIFIED | Exports only adjudicated, redistributable rows into existing benchmark TSV; current export has header only |
| IPA-TYPED-BENCHMARK-001 | DONE_VERIFIED | PHONEMIC / PHONETIC_BROAD / PHONETIC_NARROW retained; type mismatch cannot count as exact match |
| IPA-GOLD-RELEASE-GATE-001 | PARTIAL | Tag/manual workflow requires 100/25/25 adjudicated split rows and rights; owner must require the check in release rulesets/procedure |
| BURMESE-ORTHO-KINZI-MEDIAL-001 | PARTIAL | Unicode 17 sequence order and kinzi/medial inventory documented; full orthography-to-phonology mapping still requires adversarial coverage |
| BURMESE-VOWEL-CODA-001 | PARTIAL | Green (1995) and Mooney & Repetti-Ludlow (2021) source conflicts/questions mapped; vowel × coda × sonority realization incomplete |
| BURMESE-TONE-PHONATION-001 | TODO | Expert adjudication needed to separate tone, phonation, segmental glottal closure and checked-syllable representation |
| BURMESE-UKRAINIAN-IPA-ADAPTER-001 | PARTIAL | Existing target layer retained; typed surface IPA and expert-reviewed mappings remain incomplete |
| BURMESE-PYTHON-BROWSER-PHONOLOGY-PARITY-001 | TODO | Existing source-preservation parity does not establish phonological output parity; requires shared expert-backed fixtures |

### Evidence boundary

The four JSONL files are empty templates. `gold.tsv` is header-only; independent expert gold=0 and accuracy=null. Green (1995) explicitly notes competing Burmese tone labels and predictable vowel duration; Mooney & Repetti-Ludlow (2021) argue some vowel alternations are sonority-conditioned rather than tone-conditioned. Neither source is automatically a project gold label. No IPA labels were added.

See [IPA gold protocol](docs/ipa-gold-corpus.md) and [Burmese phonology research workpack](docs/audits/current/PHONOLOGY-RESEARCH-WORKPACK-2026-11-01.md).

### Additional rights and export controls

| Task | Status | Acceptance / remaining work |
|---|---|---|
| IPA-GOLD-RIGHTS-001 | DONE_VERIFIED (mechanism) | Approved license registry, per-record rights evidence, rejection of unregistered/non-redistributable licenses; legal verification of future source-specific records remains required |
| IPA-GOLD-PROVENANCE-EXPORT-001 | DONE_VERIFIED | Gold TSV and benchmark rows retain source ID, license ID and rights-evidence locator |
| IPA-GOLD-BLIND-INTAKE-001 | BLOCKED | Requires external controlled intake; public GitHub history cannot provide blind annotation |

The rights registry does not itself grant permission. Each real source still needs its exact license/permission verified by a responsible curator, and share-alike/attribution terms must be honored in distribution.


## Current continuation pointer — 2026-11-03

The canonical current handoff is [docs/MASTER-EXECUTION-PLAN-AND-CHAT-HANDOFF.md](../../MASTER-EXECUTION-PLAN-AND-CHAT-HANDOFF.md); the current evidence register is [LINGUISTIC-COMPLETION-REGISTER-2026-11-01.md](LINGUISTIC-COMPLETION-REGISTER-2026-11-01.md), and the execution ledger is [EXECUTION-STATUS-MATRIX-2026-10-21.md](EXECUTION-STATUS-MATRIX-2026-10-21.md). New source-level corrections: Hlaing & Mikami's 99.93% is orthographic syllabification, not G2P/IPA; Mooney & Repetti-Ludlow present a one-speaker competing tone/vowel analysis; SLR80 is a 20-female-speaker Yangon orthographic speech corpus with CC BY-SA 4.0 data, not IPA gold. Independent expert gold remains 0 and accuracy null. See the current handoff for detailed source, license and acceptance notes.


## 2026-11-11 continuation pointer
The canonical Ukrainian practical transcription implementation and current task ledger are recorded in `docs/MASTER-EXECUTION-PLAN-AND-CHAT-HANDOFF.md` under “2026-11-11 continuation — Ukrainian practical transcription”. The execution matrix and linguistic completion register were updated in this same branch. Current draft PR: [#133](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/133).


## Complete Myanmar grapheme-accounting sweep — 2026-11-12

- PR [#134](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/134) merged as `374e1a883ffc2aea5c729377e5aabf22778cbffd`.
- Added an exhaustive runtime sweep over every assigned Unicode letter and combining mark (general categories L/M) in Myanmar U+1000–109F, Extended-A U+A9E0–A9FF, Extended-B U+AA60–AA7F, and Extended-C U+116D0–116FF. Each tested code point must survive parsing with its exact U+ identifier.
- Added a negative control for Khamti U+AA60: it is recognized as Myanmar-block text but remains outside the selected Burmese/Yangon phonological inventory and receives no synthetic IPA.
- Exact PR-head verification: tests [43184645239](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43184645239) SUCCESS on branch head `7bf3ea3ad3e9ed471a6d077b7c5574d264688eaf`.
- **Status:** structural/input accounting for the tested Unicode L/M set is DONE_VERIFIED. It is not 100% Burmese phonological coverage, 100% IPA coverage, or pronunciation accuracy. The shared Myanmar script also encodes languages outside Burmese; those must remain outside the Yangon profile unless separately supported. Medial × vowel × coda × tone/register evidence and independent adjudicated gold remain PARTIAL/BLOCKED. Post-merge main tests/deployment were still running at this documentation checkpoint; no post-merge result is claimed.


## Burmese provisional onset registry reconciliation — 2026-11-12

- PR [#136](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/136) merged as `9931acf8c4b8b9a16d210e44eca47f1319f04be2`.
- The Python provisional onset map had omitted U+1009 `ဉ`, although the canonical `data/burmese/ipa_onsets.csv` already registered it as an analysis-dependent /ɲ/ candidate and the generated browser inventory already exposed it.
- Added `ဉ → ɲ` to the Python onset-hint table and regression coverage for the separate provisional preview. Canonical IPA remains withheld for an isolated bare consonant.
- Exact PR-head workflow [43185426033](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43185426033) SUCCESS: Python, package/build, generated-data freshness, Node and built-site Chromium checks all passed on `387c535228618a4912b78ca16c6f74bda41a1cef`.
- **Remaining parity discrepancy:** the canonical CSV currently records `ရ → r`, while the Python candidate map uses `ɹ`. Both are analysis-dependent; Unicode encoding evidence alone cannot adjudicate the phonetic value. Do not silently choose one. Record as PARTIAL pending Yangon-profile phonological evidence and an explicit shared Python/browser policy.
- This change closes one missing provisional hint only. It does not establish word-level pronunciation, complete onset phonology, or independent IPA accuracy. Independent adjudicated Yangon-profile gold remains 0. Post-merge main tests/deployment are being observed separately.



## MLCTS Latin → Ukrainian target matrix completion — 2026-11-12

- Base `main` at start: `47b7502ccfe26888ce788b6d2247e361b890a37b`; task branch: `feat/burmese-romanization-ukrainian-matrix-completion-2026-11-12`.
- Completed target candidates for all 35 onset rows in `data/burmese/romanization_ukrainian.csv`, including previously blank `g/gh/c/hc/j/jh/dh/bh` and an explicit `∅` token for the zero-onset carrier.
- Completed target candidates for all 94 vendor-derived rime keys in `data/burmese/romanization_rimes_inventory.csv`. Longest-match units `ng/ny/ai/au/ui` are preserved; `:` becomes `ː`, `.` becomes `·`, and apostrophe becomes `ʼ`.
- Both Burmese crosswalk CSVs now separate `ukrainian_status=PROPOSED` (the project target rendering) from `romanization_evidence_status=EVIDENCE_LIMITED` (the vendor-derived MLCTS source inventory). This prevents a full target column from being misread as primary-source verification of the underlying MLCTS rows.
- Expanded Python and browser tests to verify all 35 onset rows and all 94 rime renderings, including digraphs and notation markers. Updated `docs/romanization-to-ukrainian-matrix.md` and this handoff.
- `MYA-ROM-UA-TARGET-001` is DONE_VERIFIED on exact-head test run [43221074232](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43221074232): 187 Python tests + 66 subtests, 54 Node tests, build, generated-data freshness and built-site Playwright all passed. The runtime adapter `MYA-ROM-UA-001` remains TODO. Full MLC primary-source verification, complete medial/kinzi/asat/numeral/punctuation inventory and syllable-level source-aware rendering remain open. No IPA, tone, phonation or lexical pronunciation claim changed.
- No local checkout/runtime was available through this connector session. The target-matrix gate is verified at code/data commit `8babb8c319929b96130058c100979c33856369ab`; the follow-up handoff/status documentation commits do not change code or matrix data.


## Post-merge mainline verification — MLCTS Ukrainian target matrix — 2026-11-12

- PR #138 merged into `main` as `1d7045d9695d571017633a2e294b718a13ee5bce`.
- Mainline test run [43221871111](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43221871111) and Pages deployment [43221870932](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43221870932) both SUCCESS on the merge commit.
- Exact feature-head tests [43221074232](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43221074232) passed: 187 Python tests + 66 subtests, 54 Node tests, build, generated-data freshness and built-site Playwright.
- `MYA-ROM-UA-TARGET-001` is DONE_VERIFIED. `MYA-ROM-UA-001` remains TODO (runtime MLCTS-to-Ukrainian adapter); `MYA-ROM-MATRIX-001` remains PARTIAL because the 94 rimes are vendor-derived and the complete source orthographic inventory/primary MLC verification is outstanding. No IPA or pronunciation claim is implied.


## MLCTS romanization → Ukrainian runtime adapter — 2026-11-12

- Started from `main` `91efc36c33fae9d78b663aa35acd91ea801a9998`; implementation branch `feat/romanization-to-ukrainian-runtime-2026-11-12`; PR [#141](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/141).
- Added `src/web/romanization-ukrainian.js` and wired the romanization result into the existing “За романізацією” panel. Each Myanmar cluster is romanized with Mya2Rom's `mlcts` profile, then rendered using longest-match onset + supported medials + exact rime. This path does not call `renderUkrainian` or any IPA adapter.
- `:` is retained as `ː`, `.` as `·`, and apostrophe as `ʼ`. Non-Myanmar text, spaces, numerals and punctuation are preserved. Unsupported MLCTS strings are bracketed instead of guessed.
- Regression coverage checks every 94 inventoried rime, all onset rows with a test rime, medial handling, notation markers, unsupported forms and mixed text; browser coverage checks the visible mode and output.
- **Evidence boundary:** 94 rimes are vendor-derived from Mya2Rom and remain `EVIDENCE_LIMITED`; full source orthographic inventory and all medial/kinzi/asat forms are not claimed complete. `MYA-ROM-UA-001` is PARTIAL; `MYA-ROM-MATRIX-001` remains PARTIAL. No pronunciation/IPA claim is implied.
- Exact-head [tests 43226578745](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43226578745) and push [43226566617](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43226566617) SUCCESS on code head `890ae6edf98f1480efcdf2d693690bdd61369a16`: 187 Python tests + 66 subtests, 18 Node tests, 55 Playwright tests, build and generated-data freshness.



Exact-head [tests 43226578745](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43226578745) and push [43226566617](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43226566617) SUCCESS on code head `890ae6edf98f1480efcdf2d693690bdd61369a16`: 187 Python tests + 66 subtests, 18 Node tests, 55 Playwright tests, build and generated-data freshness.


Latest final exact-head verification after adding explicit withholding for Myanmar code points outside the romanization support inventory: [tests 43227199213](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43227199213) SUCCESS on `4a2cb24ae9af2bc5e4d9341de65d0a55e07b6e09`: 187 Python tests + 66 subtests, 19 Node tests, 55 Playwright browser tests, production build and generated-data freshness. Unsupported Myanmar code points are now explicitly bracketed in the Ukrainian romanization output.


## MLCTS Ukrainian runtime adapter — mainline post-merge verification — 2026-11-12

- PR [#141](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/141) merged as `3fa33864b774c716da5bf6c9778a963148fb9974`.
- Mainline tests [43227806284](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43227806284) and Pages deployment [43227806266](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43227806266) both SUCCESS.
- Mainline test evidence: 187 Python tests + 66 subtests, 19 Node tests, 55 Playwright browser tests, production build and generated-data freshness all passed.
- Acceptance remains PARTIAL: current Mya2Rom-derived rime inventory is EVIDENCE_LIMITED, and unrepresented legal syllable structures remain visibly unsupported rather than guessed.




## Browser issue reported for the example `ကာ မြန်မာ` — 2026-11-13

- Reproduced the presentation defect in `src/web/app.js`: whitespace was represented as a preserved non-Myanmar segment and its array index was reused as the displayed syllable number. Thus the visible Myanmar syllables were numbered 01, 03, 04 rather than 01, 02, 03; the whitespace-only row appeared almost blank.
- PR [#146](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/146) changes numbering to count Myanmar syllable rows only. Whitespace remains in the structural list for exact source reconstruction and is explicitly labelled as a preserved separator. A browser regression covers the exact input and asserts unchanged IPA/target output.
- PR #146 merged as `85dab8bdd08576c1cd112552f68092182bd9a8fa`; branch `fix/whitespace-segment-numbering-2026-11-13`.
- Exact merged-head CI [43318947338](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43318947338) SUCCESS: 187 Python tests + 66 subtests, 19 Node tests, 56 Chromium Playwright tests, build, generated-data freshness and independent IPA-gold corpus structure validation.
- One earlier run [43318664262](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43318664262) failed only the new browser assertion because the whitespace-detection regex was over-escaped; the regex was corrected, then the exact final head passed. Do not count the earlier failed run as a final-state failure.
- Linguistic status is unchanged: `မြန်` contains the medial-ra/rime combination that the current Yangon IPA rule inventory does not establish. Canonical IPA remains `?`, Ukrainian practical output retains `⟦မြန်⟧`. This is intentional abstention, not a parser crash. Do not map it by orthographic guess; acceptance requires a source-backed positional rule and independent adjudication.
- At this documentation update, Pages deployment run [43319186954](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43319186954) is still in progress; verify its final status before claiming the website has deployed this fix.
- Current merged main SHA: `85dab8bdd08576c1cd112552f68092182bd9a8fa`. No local test execution is claimed; verification is hosted GitHub Actions.


## Burmese medial and G2P evidence research — 2026-11-13

- Base main: dc90463bdd734867308f03cb627eb8941efc19d6; branch: research/burmese-medials-g2p-evidence-2026-11-13.
- Completed three Undermind deep searches: Yangon medial realization; Burmese pronunciation lexicons/corpus provenance; Burmese syllable structure/G2P benchmark methodology. Full text extracted for Watkins (2001), Thu et al. (2016), Oo et al. (2020) and Mooney & Repetti-Ludlow (2021). Additional metadata reviewed for Yanson (2015), Nishi (1998), Hlaing (2018/2019/2020), Repetti-Ludlow (2023), UCSY-SC1 (2019) and related work.
- Added a source-linked medial evidence matrix and a research report. Unicode 18 / WG2 N2827 are orthographic sources; Ishida 2026 is a descriptive orthography/phonology source; Watkins is one-speaker phonetic evidence; Wiktionary /mjàɴ/ is a lexical lead only.
- Important correction: English Wiktionary lists မြန် /mjàɴ/ and a longer compound contains /mjàɴmà/. This supersedes the earlier statement “no word-level attestation found.” It does not provide independently adjudicated Yangon audio, so no runtime mapping was enabled.
- Implementation audit: Python _ipa withholds any coda and has no medial rule path. Browser parseCluster blocks every medial via unsupportedStructure; a contextual deriveIpa function exists behind this guard and is dormant. Do not remove the guard without shared cross-runtime evidence fixtures.
- Resource/licensing: myG2P 2.0 is CC BY-NC-SA 4.0 and its Myanmar README excludes commercial use absent permission; the 2016 MLC source dictionary's rights are separate. SLR80 audio/transcripts are CC BY-SA 4.0 and not IPA-labelled. Oo et al.'s Thrax grammar URL is identified, but its license remains unverified.
- New tests lock the lexical candidate's current withheld status and validate source/claim/rule traceability. These are evidence-governance tests, not pronunciation-accuracy tests.
- Remaining acceptance: independent Yangon expert/audio adjudication; phonemic-vs-phonetic IPA contract; complete onset × medial × rime × tone/register matrix; license clearance; Python/browser shared fixtures.
- Project remains PARTIAL PROTOTYPE, not linguistically release-ready.


## Burmese medials: cross-source G2P and syllable-structure reconciliation — 2026-11-13

- Expanded the research using the existing draft PR #129 rather than duplicating or merging its broad hybrid-engine work. PR #129 remains open, draft, divergent (53 commits ahead / 17 behind current main) and non-mergeable; its external hybrid implementation was not ported.
- Verified the exact Google Language Resources commit a90601024f07ab7e96c911243324e0adeb16da96. Both root LICENSE and my/burmese.grm header declare Apache-2.0. The grammar maps -y/-r to /j/, -w to /w/, reorders -h before other medials and contains onset/rime-conditioned exceptions. This corrects the earlier “license pending” status; LREC 2020 paper license and in-house speech corpus rights remain separate.
- Exact PR-head Google WFST run 43084508359 built and returned six structural-only outputs. The fifth input, မြန် (struct-005), returned “m j àɴ”. Artifact SHA-256 c43dc9afc74c49189330c1e704e12b352c9e9d02b58072d5a37a8d7b1a03ebba. No expected IPA or independent gold existed; output is computational corroboration only.
- Green (2002) supplies a phonological cross-check: C(G)V((V)C), examples /mjè:/ and /mjɛʔ/, placeless /N/ coda realized through preceding-vowel nasalization, and three tones (low/high/creaky) in nasal rhymes. This means the terminal N in /mjàɴ/ should not automatically be rendered as an independent surface [ɴ].
- Tin Htay Hlaing (2014) provides the exact seven two-/three-medial codepoint combinations and an orthographic FST benchmark (11,732 words / 32,283 syllables; initial 99.93% word accuracy). It is structural, not G2P; the thesis has a codepoint/label typo in its final RA+WA+HA row, now explicitly documented.
- Tone evidence remains disputed: Green/LREC use four categories; Duan & Zhu (2025) propose eight split across modal and lower/breathy registers. Full Duan & Zhu empirical tables were not extracted; no tone model was changed.
- Runtime remains unchanged. Python/browser parity, profile-matched expert audio adjudication, tone/rime convention and independent gold remain acceptance blockers. The lexical and WFST candidates stay WITHHELD.


## Python/browser asat-coda segmentation parity — 2026-11-13

- First exact-head CI run 43324492175 exposed five failures: two new IPA tests correctly uncovered Python splitting မြန် into မြ + န် (and မြန်မာ into three records); three failures were evidence-matrix CSV alignment/assertion defects.
- Root cause: browser segmenter already treats a base consonant followed by U+103A as a final/coda; Python segmenter did not. Python parser also lacked explicit C+ASAT coda parsing.
- Fixed Python segmentation and coda parsing to match browser behavior; added parser and Playwright regressions for မြန်, မြန်မာ and ကတ်. Corrected the CSV row alignment and combination-row assertion.
- IPA remains withheld. This is a structural parity fix, not a phonological mapping.
- CI rerun pending on updated PR #147 head.


## External comparator disagreement and CRF sample — 2026-11-13

- Epitran 1.35.3 raw output for မြန် is məjaɴ; pinned Google Thrax raw output is m j àɴ; Wiktionary lists /mjàɴ/. Both engines were run on structural-only probes with zero gold and null accuracy. No winner is selected.
- Pinned CRFsuite v2 was run on 100 evenly spaced myG2P v2.0 source rows: 84/100 source-concordant; YA 10/14, RA 17/20, WA 13/15, HA 7/8 (overlapping). The exact target မြန် is absent; possible training overlap; syllable boundaries supplied; zero gold and null accuracy.
- Artifacts are recorded in sources.csv and medial_evidence_matrix.csv with SHA-256 hashes. They are diagnostics only and do not authorize runtime mappings.


## Exact-head research and parser verification — 2026-11-13

- Latest code-bearing head 5eff1f3d052e775026ffff0fa0b3edd00512224d; required CI [43325991671](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43325991671) SUCCESS; optional Epitran/CRF run [43325991496](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43325991496) SUCCESS.
- Python coda segmentation parity fix and all regression tests passed. Browser/Node/build/generated-data checks passed.
- Exact Epitran artifact SHA-256 cb9cbb1c08047b2082f21f3c29d01d8054eaf37fc462abf55a3336ad265d7c1f; CRF artifact SHA-256 d0df5c6527a757ee3c8be5259578ec08abdd3b219bf317d3de7364a47bdb6125.
- No runtime medial IPA rules enabled; gold 0, accuracy null; project remains PARTIAL PROTOTYPE.


## Nasal coda and IPA schema boundary — 2026-11-13

- Added source-backed phonotactic records for Green's placeless /N/ coda and nasal-rhyme tone restrictions.
- The Ukrainian target rule /ɴ/ → нг is explicitly conditional on the selected IPA analysis producing /ɴ/; it does not automatically apply to abstract /N/ or nasalized vowels.
- The IPA gold schema preserves nasalization in the literal IPA value but has no dedicated typed nasalization field. No schema change was made; consider an optional field only after the expert-approved convention sheet.


## UCSY-SC1 rights note — 2026-11-13

The paper documents a potentially useful 42 h 39 min / 307-speaker audio corpus, but it is not IPA gold. The publisher author-details page lists CC BY-SA 4.0 while the PDF footer says “All rights reserved”; the underlying corpus audio has no separately verified license or public download permission. Keep this source BLOCKED / RIGHTS-GATED until both article and corpus terms are confirmed.


## Final one-pass verification — 2026-11-13

- Base/default-branch starting commit: dc90463bdd734867308f03cb627eb8941efc19d6.
- Latest code/data-bearing research head: 826601139fd73a5152b6b37a5ed3574f3fca18a5.
- Dedicated branch: research/burmese-medials-g2p-evidence-2026-11-13.
- Draft PR: #147. It is intentionally not merged while independent linguistic adjudication remains absent.
- Required exact-head CI 43327571175 SUCCESS: 201 Python tests + 66 subtests; independent IPA gold schema validation; npm build; generated web-data freshness; 19 Node tests; 58 Chromium/Playwright tests.
- Optional raw comparator/CRF workflow 43327570809 SUCCESS. Outputs remain non-gold and accuracy remains null.
- Intermediate CI failures were fixed and rerun: 43324492175 exposed Python coda segmentation and matrix CSV issues; 43326933757 exposed a temporary practical_rules.csv path-mapping overwrite during documentation work. The table was restored from main, the conditional /ɴ/ note reapplied, and the final required CI passed.
- No runtime medial IPA rule was enabled. The structural coda fix is verified; phonological coverage remains PARTIAL.
- Independent expert-adjudicated IPA gold for the medial/coda cells: 0. Empirical accuracy: null.
- PR #129 remains open/draft and untouched as a code branch (53 commits ahead / 17 behind current main, non-mergeable); its source-backed research findings were reconciled into this branch, but its broad hybrid-engine code was not ported.
- Release assessment: PARTIAL PROTOTYPE, not linguistically release-ready. Research dossier is ready for specialist review and data-rights resolution.


## Mya2Rom mode contract — 2026-11-13

- Mya2Rom 0.4.4 exposes ipa, mlcts, mlcts2, simple and simple2; MLCTS is orthographic, MLCTS2 is more phonetic romanization but not standardized IPA.
- The project browser adapter explicitly calls mya2rom(unit.raw, "mlcts", ...). A regression test now locks this mode.
- Keep Latin→Ukrainian transliteration separate from source phonology → IPA → Ukrainian adaptation. The upstream README documents stacking, ASAT, schwa, voicing-sandhi and alternate-pronunciation limitations; its IPA convention uses /N/ instead of nasalized vowels.


## Final exact-head verification — 2026-11-13

- Starting default-branch commit: dc90463bdd734867308f03cb627eb8941efc19d6.
- Latest code/data-bearing research head: fef242e4d4cc978823e4133f65abe48224355c13.
- Dedicated branch: research/burmese-medials-g2p-evidence-2026-11-13; draft PR #147 is open and not merged.
- Required exact-head CI 43328423650 SUCCESS: 201 Python tests + 66 subtests; independent IPA gold schema validation; npm build; generated web-data freshness; 20 Node tests; 58 Chromium/Playwright tests. The new Node regression asserts that the romanization adapter explicitly requests MLCTS, not MLCTS2 or IPA.
- Optional raw comparator/CRF workflow 43328423664 SUCCESS. These artifacts remain non-gold; no accuracy is reported.
- Intermediate CI failures were fixed and rerun: 43324492175 exposed Python coda segmentation and matrix CSV issues; 43326933757 exposed a temporary practical_rules.csv path-mapping overwrite during documentation work. The table was restored from main, the conditional /ɴ/ note reapplied, and final exact-head CI passed.
- Structural coda parsing is verified: မြန် is one syllable; မြန်မာ is two; ကတ် retains final consonant + ASAT. Browser/Python tests pass.
- No runtime medial IPA rule was enabled. Independent expert-adjudicated IPA gold for the medial/coda cells remains 0; empirical accuracy remains null.
- PR #129 remains open/draft and untouched as a code branch (53 commits ahead / 17 behind current main, non-mergeable); its source-backed research findings were reconciled here, but its broad hybrid-engine code was not ported.
- UCSY-SC1 is a rights-gated audio lead: publisher page lists CC BY-SA 4.0, PDF footer says “All rights reserved”, and the corpus audio has no separately verified license.
- Release assessment: PARTIAL PROTOTYPE, not linguistically release-ready. The research dossier is ready for specialist review and data-rights resolution.


## Final exact-head continuation — 2026-11-13 (supersedes earlier snapshots)

- Starting default-branch commit: `dc90463bdd734867308f03cb627eb8941efc19d6`; `main` remains unchanged.
- Final dedicated branch: `research/burmese-medials-g2p-evidence-2026-11-13`.
- Latest verified code/data head: `601cf85a5c740627848f9eff1fa1f0911cf03796`; the final handoff-only commit follows it and is recorded in PR #147.
- PR #147: OPEN / DRAFT / mergeable; ahead of `main` (0 behind; exact ahead count is maintained by PR #147); 29 files changed. No merge or release performed.
- PR #129: OPEN / DRAFT, untouched; 53 commits ahead and 17 behind `main`, diverged and non-mergeable. Its broad hybrid-engine code was not ported; no branch was deleted or rewritten.

### Work completed in this continuation

- Retrieved the complete text-only John Okell corpus through the Zenodo direct endpoint. The retrieved byte sequence is 8,809,265 bytes; its MD5 matches Zenodo's published checksum `f020d7bbcf9857631094a8861143d18f`; SHA-256 is `6bbafd699c587876317f6e0535b9dd8f9ec87c15efe4b7e65a8c7362ebcdbf4c`.
- Profiled 19,565 CRLF-terminated lines (19,566 split segments including the final empty segment), 67 numbered heading lines, 21 BOM markers, one NUL at line 9,300, non-NFC text, zero U+FFFD, 73 unique Myanmar code points, 295 repeated nonblank line forms / 1,008 excess occurrences and 23 repeated paragraph forms. Repeated titles, headers and divider motifs are not duplicate-document evidence.
- Added `data/burmese/okell_text_corpus_orthographic_profile.csv` with 4 medial codepoint counts and 5 target-substring counts. It is explicitly ORTHOGRAPHIC_ONLY; no tokenization, syllabification, IPA or pronunciation inference is asserted.
- Updated source registry and claims, corpus triage, research report, completion register and status matrix. Added regression coverage for checksum, text-quality boundary and orthographic-only counts.
- Current registries: 59 sources, 83 claims, 45 medial-evidence rows, 30 phonological rules, 7 source-phonemic sandhi examples and 9 orthographic-profile rows.
- No audio was accessed, acquired, inspected, processed or used. No new medial or contextual voicing rule was enabled.

### Exact-head verification

- Required CI push run `43449980180` SUCCESS and PR run `43449989336` SUCCESS.
- Python: 222 passed; 66 subtests passed.
- IPA-gold schema validator executed successfully but reports 0 records, 0 annotations, 0 adjudicated records and `NOT_READY_NO_ADJUDICATED_GOLD`; this is not gold-set readiness.
- npm production build: PASS; generated web-data freshness: PASS; Node: 20 passed; Playwright/Chromium: 58 passed.
- Optional diagnostics `43449989348` SUCCESS. CRF: 100 predictions, 84 source-concordant rows, gold_count=0, accuracy=null, `NOT_SCORED_POSSIBLE_TRAINING_OVERLAP`. Epitran 1.35.3: raw-output-only artifact, SHA-256 `8dc22b82c588af9575a0f398e69cabe21f9d5b22937b94f882632624caa53a99`, artifact ID `14048474215`. No accuracy claim is made.

### Remaining blockers and acceptance

- Okell (1969) full grammar and Nishi (1976) *Medials in Burmese*: bibliography confirmed, full texts not retrieved; no claims attributed directly. Nishi 1999 reprint is catalogued but NDL access is limited; Okell is behind limited preview/paywall routes.
- Hill (2019), chapter 2: official Cambridge chapter metadata confirmed, but full chapter PDF unavailable through the research workspace; no new phonological claims taken from the publisher abstract.
- Okell corpus: byte identity verified, but segment-level provenance, document boundaries, repeated passage classification and localized legacy encoding/glyph corruption remain PARTIAL. Do not normalize/deduplicate the source automatically.
- SEAlang: actual dictionary records/export schema and corpus rows remain unresolved; IPA interface evidence is not an IPA gold corpus.
- Independent adjudicated IPA gold remains 0; empirical accuracy remains null. Acceptance requires source-located examples, two independent annotators, a separate adjudicator, frozen splits and full IPA metadata.
- Tone (four vs eight/register) and abstract /N/ vs surface nasalization remain unresolved; MLCTS 94 rime entries still need primary-source verification.
- Myanglish third-column provenance remains uncertain; myX orthography corpus remains quarantined pending full 4,800-row target-span/duplicate audit.
- Public metadata rights conflict for the Okell corpus remains recorded (Zenodo blank; ELG lists CC BY 4.0). Project-owner research/ingestion permission is confirmed; downstream redistribution still requires its own rights/attribution review.

### Final assessment

**PARTIAL PROTOTYPE — NOT LINGUISTICALLY RELEASE-READY.** The research dossier is suitable for specialist review, but modern Yangon IPA gold, corpus provenance/quality clearance, unresolved phonological models and source-level adjudication are still absent.
## Публікація GitHub Pages і live smoke test — 2026-11-15

- DONE_VERIFIED — merge/publish: PR #147 об'єднано методом squash у main; merge commit 69cb277ea1d9209432d91adbed250625b14f3ee4.
- DONE_VERIFIED — deployment: GitHub Actions workflow Deploy site to GitHub Pages, run https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43742948563, event push, head_sha=69cb277ea1d9209432d91adbed250625b14f3ee4, conclusion success.
- DONE_VERIFIED — public smoke test: https://clippyfirst.github.io/Burmese-Ukrainian-Phonetic-System-/ віддає оновлений інтерфейс. У браузері введено မြန်မာ; MLCTS показав mran ma, романізаційна матриця — мранма; фонетичний режим показав ?ma та ⟦မြန်⟧ма, позначивши перший сегмент як NOT_ESTABLISHED / ANALYSIS_DEPENDENT. Структурний trace показав မြန် і မာ. Консольних помилок і page exceptions у smoke test не виявлено.
- Висновок про коректність: smoke test підтверджує роботу публічного UI та контрольовану відмову від непідтвердженої вимови, але не є лінгвістичною валідацією. Незалежний ад’юдикований IPA gold corpus: 0 записів; емпірична IPA/українська точність лишається null.
- PARTIAL — linguistic coverage: повна модель голосних, checked syllables/coda, тон/регістр/фонація, медалі/кінзі/кон’юнкти та незалежна лексична валідація залишаються незавершеними або доказово обмеженими.
- TODO — release hygiene: ручний screen-reader/contrast/focus QA та перевірка на фізичному мобільному пристрої ще не підтверджені.
- BLOCKER: без незалежно ад’юдикованих, джерельно атрибутованих IPA gold записів не можна заявляти виміряну точність або називати рушій лінгвістично завершеним.
## Runtime provenance clarification and republished methodology — 2026-11-15

- DONE_VERIFIED — architecture inspection: live browser phonetic mode uses repository JavaScript structural parsing + deterministic evidence-gated Burmese-to-IPA rules + project Ukrainian IPA adapter; it is not a third-party G2P ensemble.
- DONE_VERIFIED — romanization provenance: separate browser MLCTS mode calls vendored Mya2Rom 0.4.4 (CC BY-SA 4.0) and then the project's MLCTS-to-Ukrainian adapter. Its rime inventory remains EVIDENCE_LIMITED; this route is orthographic romanization, not IPA.
- DONE_VERIFIED — research-only comparators: Python HybridBurmeseEngine is an optional wrapper. Google Burmese WFST, myG2P, Epitran, CRF and CLI providers require explicit injection; outputs remain diagnostic candidates and are not promoted or voted into canonical IPA. They are not public-site runtime dependencies.
- DONE_VERIFIED — documentation/UI: README, methodology page, deterministic-engine contract and hybrid-engine note now describe the split accurately. PR #149 merged as 3abfe992eac8d38932ce0f5aff1bd7161589292e.
- DONE_VERIFIED — CI and Pages: workflow 43747683399 SUCCESS; Pages workflow 43747683385 SUCCESS including browser suite, deployment and deployed-site/runtime-asset smoke test. Public methodology page was fetched and verified with the new sections.
- PARTIAL — implementation parity: browser and Python deterministic engines are separate implementations. Shared structural contracts are tested, but full phonological parity remains unproven.
- BLOCKED / evidence-limited — linguistic accuracy: independent adjudicated Yangon-profile IPA gold remains 0; empirical accuracy remains null. Do not promote proposed phonetic rules based on structural smoke tests or third-party raw outputs.
- No runtime phonological mappings or Ukrainian transcription rules were changed in this work.

## GitHub Pages browser hybrid ports — 2026-11-15 (verification pending)

- PARTIAL — browser hybrid orchestration: `src/web/hybrid-engine.js` now runs project rules, a browser Epitran Burmese port and a local Google WFST provider; it preserves canonical project output and exposes external candidates, agreement/divergence and Ukrainian-adapter previews without automatic promotion.
- PARTIAL — Epitran browser port: `src/web/epitran-mya.js` ports the pinned `mya-Mymr` mapping, greedy matching and postprocessing, with MIT notice and six pinned structural smoke-output fixtures. This is not the complete Python/PanPhon package.
- PARTIAL — Google WFST browser port: `src/web/wfst-runtime.js` implements weighted OpenFst traversal (epsilon arcs, negative weights and space-delimited output symbols); `src/web/google-wfst-input.js` ports the external UnicodeLabelMaker codepoint alphabet from `my/codepoint.syms`. The compiled FST contains the internal `UTF8_TO_GRAPHEME` transducer. The Pages workflow builds the pinned Google model and exports a static JSON graph; CLI-to-browser parity smoke is wired into the build.
- DONE_VERIFIED — source/licensing trace: Epitran MIT mapping provenance and Google Language Resources Apache-2.0 license are included; Google, OpenFst and Thrax source revisions are pinned. myG2P is deliberately not bundled because its dictionary is CC BY-NC-SA 4.0; no commercial redistribution permission is assumed.
- PARTIAL — tests: Node unit tests, Python model-export parser tests and browser tests were added for provider execution, candidate withholding, local-only requests, WFST weights and run-level alignment. They are not marked passed until the exact branch CI completes.
- BLOCKED / evidence-limited — linguistic accuracy: independent profile-matched IPA gold remains 0; accuracy remains null. External candidates are diagnostic only and are not promoted to canonical IPA or Ukrainian output.
- DEFERRED — CRF and Goruut browser ports: no model/license/quality basis justifies bundling them in this static-site pass; their Python research comparators remain separate.
- Existing open PR #129 is not merged or modified by this work; it remains a separate research Python wrapper. No existing phonological rules were replaced.
- Next acceptance gate: exact-head CI and Pages build must generate a nonempty WFST model, pass Node/Python/Playwright checks, deploy successfully, and pass deployed same-origin model smoke. Only then may the runtime integration tasks be marked DONE_VERIFIED.

- CI correction record: initial Pages PR run 43752398240 failed before model export because Bazelisk selected Bazel 9.3.2, which enabled Bzlmod and hid the legacy `@openfst` WORKSPACE repository. The build step now pins Bazel 7.4.1 and disables Bzlmod explicitly; rerun is pending. This is a build-tool compatibility issue, not a linguistic or model-quality result.

- Second CI correction record: run 43752563844 confirmed Bazel 7.4.1, but `--noenable_bzlmod` was placed as a startup option and Bazel rejected it. The flag is now moved after the `build` command (`bazel build --noenable_bzlmod ...`). Third exact-head run is pending.

- Browser regression correction: the first hybrid UI test run on 74bf1ea passed 69/70 Playwright tests; the only failure was an existing romanization test counting a now-hidden phonetic hybrid-panel heading. The selector now scopes to visible article headings (`article:visible`); all other Node/Python/Playwright cases in that run passed. Exact rerun is pending.

- Third Pages build finding: Bazel 7.4.1 with WORKSPACE mode loaded the legacy OpenFst source, but its 2017 `unique_ptr` implementation fails under the runner's GCC 15. The Pages build runner is now pinned to Ubuntu 22.04/GCC 11, a compatible toolchain; the next model-build attempt is pending.

- Browser test selector refinement: the romanization test intentionally inspects hidden panels' text to verify their independent output. `:visible` was therefore too restrictive; the final selector excludes only the new hybrid panel while preserving the pre-existing all-panel contract. Rerun pending.

- Fourth Pages build finding: the pinned OpenFst 1.7.2 `fstinfo` output reports state/arc counts but does not print the start state. The exporter now reads the exact `FstHeader` binary fields (magic, type, arc type, start state, state/arc counts) and cross-checks them against `fstinfo` and `fstprint`; this avoids assuming start state 0. Header parser tests added; rerun pending.

- Fifth Pages export correction: OpenFst's binary header can leave `numstates`/`numarcs` unset (zero) while `fstinfo` computes them. The exporter now reads the exact start state from the header, uses `fstinfo` counts only when header counts are zero, cross-checks any nonzero header counts, and validates `fstprint` arc/final state IDs. Rerun pending.

- Google input/output contract correction after source inspection: `utils/thrax_g2p.cc` defaults `--input_labels=UNICODE` and constructs `UnicodeLabelMaker`, so the exported G2P FST's external input alphabet is Unicode codepoints named by `my/codepoint.syms`; `my/grapheme.syms` is internal to the grammar. The browser input map and Pages `fstprint --isymbols` now use `codepoint.syms`. `OneString` uses a space-delimited output symbol table, so the browser WFST now preserves spaces between IPA symbols and the hybrid aligns syllables after trimming the `.` boundary. A build-time parity script compares browser output exactly with `thrax_g2p` on four structural probes; this is implementation parity only, not pronunciation accuracy.

- Parity gate tightened: the build-time CLI comparison now requires exactly the four named Burmese probes in the expected order, so an upstream CLI error or silently omitted row cannot produce a false green parity result.

- Source-table completeness correction: a direct read of the pinned Google `my/codepoint.syms` showed Myanmar entries beyond U+1059 (U+105A–U+109F, U+A9E0–U+A9FF, U+AA60–U+AA7F), whose labels are uppercase hexadecimal codepoints. The browser input adapter now reproduces these labels, a build-time validator checks every Myanmar entry in the pinned source table, and the built-browser test requires a real `GOOGLE_WFST` candidate when the generated model is available. This validates alphabet parity, not linguistic coverage or IPA accuracy. Exact-head CI pending.

- Verified model-build milestone on exact prior port revision `0252c37c7f4e5654fc92a7c634f3e65246c5ca3f`: Pages build run `43754829552` SUCCESS; exporter produced a real graph (start state 130, 195 states, 2,966 arcs, 20 finals, 191,704-byte JSON); browser-vs-upstream `thrax_g2p` parity passed 4/4 probes; built browser suite passed 70/70; Pages artifact uploaded. Deployment was correctly skipped because this was a pull-request event. This proves the model can be built and packaged, not pronunciation accuracy.
- Current exact-head extension `e0e2c37b36f1882a3403947b8d00fbcb4815d410` extends the codepoint port to all Myanmar ranges present in the pinned `my/codepoint.syms`, adds a build-time full-table validator, and strengthens the browser test to require a live Google candidate when the model is available. Status remains PARTIAL pending exact-head CI/Pages build.

- Test-fixture correction: the first extended-alphabet unit run correctly accepted U+109E as a hexadecimal symbol because it is present in Google's pinned `codepoint.syms`; the old negative test incorrectly called it unsupported. The negative fixture now uses U+10A0 (outside the Myanmar ranges and pinned table). This is a test expectation correction, not a runtime mapping defect; rerun pending.

- Full alphabet/model build evidence on commit `e0e2c37b36f1882a3403947b8d00fbcb4815d410`: pinned Google symbol-table invariant tests PASS; browser alphabet validator PASS for all 224 Myanmar entries in `my/codepoint.syms`; static model export PASS (start 130, 195 states, 2,966 arcs, 20 finals, 191,704 bytes); browser-vs-CLI parity PASS 4/4; Vite production build PASS. The Pages workflow then stopped at the Node test suite because the negative test incorrectly used U+109E, which is in the pinned symbol table. The fixture was corrected to U+10A0. Latest exact commit `23804a1be4c82b2167edd4b726958ae17972d900` now passes 312 Python tests, 68 subtests, 38 Node tests, and 70 Playwright tests; two dependency scans reported 0 vulnerabilities. Latest exact-head Pages build remains pending.

- Google language-profile qualification: the pinned upstream repository README identifies `my` only as “Burmese / Myanmar” and does not document a dialect profile. The generated model provenance now records `dialect_profile: null`; documentation explicitly avoids claiming Yangon-specific coverage. Its outputs remain diagnostic candidates, and profile-matched independent IPA gold remains 0.


## Final handoff — GitHub Pages hybrid port completed (2026-11-15)

- Starting `main`: `9bf77cc9fc35a6231a17de7a59e9006f958b9951`.
- Implementation branch: `feat/github-pages-hybrid-browser-ports-2026-11-15`.
- PR #151 merged by squash; implementation commit on `main`: `fa39452804257b0997a2ce37bd3d915ac56f4555`.
- Main test workflow: `43756709423` SUCCESS — 312 Python tests + 68 subtests, 38 Node tests, 70 Playwright tests; 0 npm vulnerabilities.
- Main Pages workflow: `43756709415` SUCCESS — pinned Google WFST built and exported; 224/224 input symbols validated; upstream CLI parity 4/4; browser integration 70/70; Pages deployment and same-origin runtime-asset smoke test passed.
- Deployed URL: https://clippyfirst.github.io/Burmese-Ukrainian-Phonetic-System-/
- Main remaining blocker: independent, source-attributed, dialect/profile-matched IPA gold corpus is still empty (0 adjudicated entries); do not report empirical accuracy or promote external candidates. Google upstream dialect profile is unspecified. myG2P remains excluded for CC BY-NC-SA licensing; CRF/Goruut remain deferred.
- Remaining manual QA: screen reader, keyboard/focus/contrast review, and physical mobile-device check.
- PR #129 remains open/draft and unchanged.
- Next genuine project task: assemble and independently adjudicate a small Yangon-profile IPA gold set with provenance, tone/phonation/syllable-boundary annotation and reviewer agreement; then run comparative evaluation before any candidate promotion.


### Commands and checks actually executed

- `bazel build --noenable_bzlmod -c opt //my:g2p @openfst//:fstprint @openfst//:fstinfo` — PASS on the Pages build runner.
- `bazel test --noenable_bzlmod -c opt //my:ipa_phonemes_are_uniquely_decodable //my:phoneme_syms_is_current //my:phoneme_tsv_is_current` — PASS.
- `node scripts/validate_google_input_symbols.mjs language-resources/my/codepoint.syms` — PASS, 224/224 Myanmar codepoint labels.
- `python scripts/export_google_wfst_model.py --fst-print artifacts/G2P.fst.txt --fst-info artifacts/G2P.fst.info --fst-binary language-resources/bazel-bin/my/G2P.fst --input-symbols language-resources/my/codepoint.syms --output-symbols language-resources/bazel-bin/my/ipa_phoneme.syms --output public/models/google-burmese-wfst.json --source-commit a90601024f07ab7e96c911243324e0adeb16da96 --openfst-commit 22867ee7b483598a729abe125da2517584a5d010 --thrax-commit c65fb3d51f9bd0299503f3289a124f52c3431eeb` — PASS, generated 191,796-byte model.
- `node scripts/verify_google_wfst_model_parity.mjs artifacts/google-wfst-reference.tsv` — PASS, 4/4 upstream CLI probes.
- `pytest` — PASS, 312 tests + 68 subtests; `npm ci`, `npm run build`, `npm test`, `npx playwright install --with-deps chromium`, `npm run test:browser:built` — PASS on main commit `fa39452804257b0997a2ce37bd3d915ac56f4555`.
- Pages deploy workflow additionally executed same-origin `curl`/asset smoke checks for `/`, `/system.html`, built JS/CSS, Mya2Rom vendor assets and `/models/google-burmese-wfst.json`; all passed.


## 2026-11-15 · GitHub Pages hybrid browser port

- **DONE_VERIFIED (delivery/integration):** PR #151 merged; current deployed main commit `75afaa8b216a7718bdf71ea9d865cb135cac20ec`; Pages workflow [43757659164](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43757659164) SUCCESS. No backend/API was introduced.
- **DONE_VERIFIED (Google WFST build/export):** pinned Google language-resources Burmese Thrax/OpenFst graph exported as a static same-origin JSON asset: start state 130, 195 states, 2,966 arcs, 20 finals, 191,796 JSON bytes. The deployment smoke test fetched this asset and asserted `available === true` and `arc_count > 0`.
- **DONE_VERIFIED (implementation parity, narrow smoke set):** browser WFST interpreter matched upstream `thrax_g2p` CLI exactly on four fixed strings (`ကေ`, `ကော်`, `မြန်`, `ယူ`). This is implementation parity, not independent pronunciation validation.
- **DONE_VERIFIED (browser integration):** local Epitran 1.35.3 mapping port, deterministic project rules, and Google WFST run in the hybrid UI; provider candidates and Ukrainian adaptations are displayed separately as PROVISIONAL and are not promoted into canonical output.
- **DONE_VERIFIED (CI):** Python and Node test steps, production build, and Playwright built-site suite completed successfully; Playwright reported 70 passed. Deploy job successfully fetched pages, JS/CSS, Mya2Rom assets and the WFST model.
- **Still BLOCKED/PARTIAL:** independent profile-matched IPA gold remains 0; dialect profile of upstream Google model is unspecified; Epitran is a narrow mapping/postprocessor port, not full Python/PanPhon; Python/browser parity against independent gold is not established; manual screen-reader/real-device accessibility QA remains outstanding.
- **Release classification:** deployed research prototype / partial linguistic system. The site is live with a real hybrid browser engine, but it is not a linguistically validated or accuracy-certified transcription engine.


## 2026-11-15 — end-to-end IPA-first hybrid correction

Starting default-branch commit: `8aa91f3aa289b18fccd4dee338849b843441c1fc`.
Work branch: `fix/ipa-first-hybrid-pipeline-2026-11-15`.

### Verified code finding

The previous browser render path called `analyzeHybrid()` but continued to render `convert()`'s pre-hybrid `r.ipa` and `r.uk`. Per-segment diagnostics showed provider candidates, but the orchestrator's selected result was not the source of the main IPA/Ukrainian fields. This was an integration defect, not merely missing linguistic gold.

### Changes on this branch

- `src/web/hybrid-engine.js`: canonical selected IPA is represented as a typed `IPA_CANDIDATE`; the selected IPA is sent through `renderUkrainian()`; IPA and Ukrainian adaptation statuses are separate; unresolved inputs are withheld; external candidates remain provisional and are never voted/promoted.
- `src/web/app.js`: main output, statuses and per-syllable display now consume the hybrid result; no longer render the old pre-hybrid output as canonical.
- `tests/web/hybrid-engine.test.mjs`: added tests for the IPA → Ukrainian adapter boundary, unresolved withholding, tone-only differences and unverified dialect profile.
- `docs/hybrid-engines.md`: records the architecture, scope and research constraints.

### Research interpretation

The 2020 Burmese speech corpus paper describes a Yangon-recorded speech corpus with word-level transcription, but not a phoneme-labelled gold lexicon [Oo20]. Its Google Thrax grammar is an IPA-producing FST and has a defined tone-related vowel inventory; the corpus and grammar must not be conflated. Watkins 2001 describes one Rangoon consultant and four non-reduced tone categories whose correlates include pitch, phonation and length [Wat01]. Hla14's 99.93% figure concerns orthographic syllable segmentation, not phonetic G2P [Hla14]. Thu16's reported MLC dictionary G2P experiments do not grant redistribution rights to the underlying lexical entries [Thu16].

### Verification record

- GitHub default branch at start: `8aa91f3aa289b18fccd4dee338849b843441c1fc`.
- Feature branch created from `main`.
- Code/test files updated through GitHub Contents API. Exact-head workflow and runtime tests have not yet been observed; do not mark this work DONE_VERIFIED until CI completes.
- Local tests were not run because this connector session exposes repository read/write operations but no local checkout/command runner.
- Remaining genuine blockers: independent profile-matched IPA adjudication (0 records), provider dialect equivalence, full phonological coverage and any source/license permissions not explicitly established.


### 2026-11-15 — prosody/profile gate

The first IPA-first patch exposed a further semantic issue: a deterministic string such as `ka` can represent only the segmental skeleton while Burmese lexical tone/phonation/quantity remain unresolved. Canonical IPA selection now requires all three: (1) established project segmental IPA, (2) explicit established prosody status, and (3) an explicit profile ID. The browser parser currently supplies no profile-matched lexical tone annotation, so its simple `ka` result is retained as `SEGMENTAL_ONLY` and displayed in the main fields only as a provisional IPA/UA candidate; the full canonical-pronunciation claim is withheld.

This is supported by the scope-limited phonetic evidence: Watkins (2001) describes four non-reduced tone categories for one Rangoon consultant with pitch, phonation and length correlates [Wat01]; Oo et al. (2020) describe tone-related vowel distinctions in the Google Burmese G2P grammar [Oo20]. No lexical gold or dialect equivalence is inferred from either paper.


## 2026-11-15 — consolidated IPA-first browser correction

Feature branch: fix/ipa-first-hybrid-pipeline-2026-11-15 (PR #154, Draft). Starting main SHA: 8aa91f3aa289b18fccd4dee338849b843441c1fc.

The actual UI bug was that the browser called analyzeHybrid() but still rendered the older convert() fields. The branch changes the UI to render hybrid.ipa and hybrid.uk, removes parser-side sy.uk and the duplicate pre-hybrid IPA/Ukrainian aggregate, and makes the hybrid orchestrator the only main phonetic output path. Selected typed IPA is sent through the shared Ukrainian adapter. External provider candidates retain provenance and remain provisional; no voting or fallback.

A second safety issue was identified: simple internal strings such as ka may be segmental-only and lack established tone/phonation/quantity and profile information. Canonical selection now requires established segmental status, explicit prosodyStatus and a non-empty profileId; otherwise the project string is retained as a SEGMENTAL_ONLY candidate and displayed as a provisional IPA/Ukrainian preview; the full canonical-pronunciation claim is withheld. The UI explains this and shows the provisional Ukrainian candidate via the IPA adapter.

Tone-aware comparison distinguishes exact agreement, segmental agreement with a tone/prosody difference, and segmental divergence. Raw IPA retains tone marks; the segmental comparison key removes only selected tone diacritics and does not erase length or aspiration. Comparison remains diagnostic because provider dialect profiles are not proven equivalent.

New research records: Gruber 2011 (10 Rangoon-origin listeners, one stimulus speaker; cue integration), Tian 2018 (context-conditioned grammatical induced creaky tone), Dellwo & Jenny 2020 (standard/southern cue-weighting difference, 10 speakers each; abstract only). Added three source claims and three withheld rows to the rime/prosody evidence dataset (18 total). Mooney & Repetti-Ludlow 2021 remains a tone-independent vowel/coda alternation analysis, not a tone decoder. No runtime rules or IPA gold rows were fabricated.

Research search completed: https://app.undermind.ai/projects/c8f82304-2600-4e9c-b038-5e6ce16c84f2?path=%2Fanalysis%2FBurmese%20lexical%20tone%20inference%20and%20profile%20matched%20IPA%20validation. Its summary is metadata/abstract based; the project also inspected full PDFs for Watkins 2001, Oo et al. 2020, Gruber 2011 and Mooney & Repetti-Ludlow 2021. Tian 2018 and Dellwo & Jenny 2020 remain abstract/metadata evidence only.

Verification: Python tests, npm tests, build, generated-data freshness and built-browser Playwright were run in GitHub Actions on successive branch heads. Some earlier heads failed because the new acceptance tests were being migrated and because the main UI still used the pre-hybrid fields; those failures were fixed. Exact latest-head green status must be rechecked before marking DONE_VERIFIED. No local checkout/command runner was available. PR #154 is Draft and not merged; the public GitHub Pages site still runs the deployed main version until merge and deployment.


### Segmental preview display refinement — 2026-11-15

A further parity refinement keeps the existing Python behavior: segmental-only project IPA (e.g. ka) is visible as a PARTIAL/PROVISIONAL candidate, and its Ukrainian form is generated from that IPA through the shared adapter. It is not labeled canonical/full IPA. The UI's separate status fields report IPA ANALYSIS_DEPENDENT and Ukrainian PROVISIONAL. Inputs with no segmental candidate (e.g. မြန်) remain withheld. This is preferable to blanking all useful candidates and remains evidence-honest.


### Python API parity refinement — 2026-11-15

The Python RuleBasedBurmeseEngine now emits additive typed candidate/completeness metadata aligned with the browser: segmental-only IPA remains visible as a candidate, prosody status is not established, profile is scoped but not independently adjudicated, and canonical IPA/Ukrainian fields remain null. The existing `ipa` and `ukrainian` values are preserved for compatibility but explicitly tagged as candidates. Mixed-input segmental previews use PROVISIONAL_SEGMENTAL_ONLY rather than SUPPORTED_PATH. Tests were added; exact-head CI pending.


Registry checkpoint from current branch: `data/burmese/sources.csv` has 101 data rows; `data/burmese/source_claims.csv` has 221 data rows; `data/burmese/rime_prosody_evidence.csv` has 18 data rows. The 3 new tone/context/dialect evidence rows are all WITHHELD.


## Final verification checkpoint — 2026-11-15

- Starting default-branch SHA: `8aa91f3aa289b18fccd4dee338849b843441c1fc`.
- Feature branch: `fix/ipa-first-hybrid-pipeline-2026-11-15`.
- Code/test head validated: `e321e72b610bbe4516570411821702d5597cca9a`.
- Documentation ledger commit: `d7cdc8a378aad160cd2a1512d382c44971a3b90a` (docs-only after the tested code head).
- GitHub Actions [test run 43768906066](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43768906066): SUCCESS — 315 Python tests + 68 subtests; 47 Node tests; production build; generated/web data validation; 70 Playwright built-browser tests; npm audit 0 vulnerabilities.
- Optional pinned Google FST raw-output run [43768905998](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43768905998): SUCCESS, 6/6 raw outputs, 0 runtime errors, 3 upstream symbol tests pass, independent_gold_count=0, accuracy=null. Artifact [14183556539](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43768905998/artifacts/14183556539).
- PR #154 merged by squash into main commit `4927150f5ece769370726cd4d693135ff58a04a2`; GitHub Pages deployment [43769387460](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43769387460) SUCCESS. Smoke test fetched /, system.html, JS/CSS, Mya2Rom assets and Google WFST JSON and verified model availability/non-zero arcs. Public site: https://clippyfirst.github.io/Burmese-Ukrainian-Phonetic-System-/.
- PR #129 remains open and untouched. It is a stale divergent research/benchmark branch; the current change was built from current main and selectively reused no PR #129 commits.
- Final classification: implementation correction verified; repository remains a partial linguistic prototype, not linguistically release-ready. The independent profile-matched lexical IPA gold set remains 0 adjudicated records; tone/context/dialect evidence rows are recorded but withheld; manual screen-reader/real-device accessibility QA remains outstanding.


## Final state after merge — 2026-11-15

Starting main SHA: `8aa91f3aa289b18fccd4dee338849b843441c1fc`. Feature branch `fix/ipa-first-hybrid-pipeline-2026-11-15` merged as PR #154; final main SHA `4927150f5ece769370726cd4d693135ff58a04a2`. Pages deployment run 43769387460 succeeded and smoke-tested the exact public site and runtime assets. PR #129 remains open and untouched: it is a stale divergent research/benchmark branch and was not merged blindly; no commits were needed from it for this correction. No user branches were deleted and no release was published.

Implementation verified: hybrid orchestrator owns browser output; no parallel parser-side Ukrainian result; selected/provisional IPA passes through one Ukrainian adapter; segmental-only candidates remain explicitly provisional; uncertain/unsupported clusters cannot leak partial internal IPA; Python API exposes matching additive candidate/completeness metadata; provider provenance and tone-aware comparison preserved. Evidence registries contain 101 sources, 221 claims and 18 rime/prosody rows (new tone/context/dialect evidence all WITHHELD).

Remaining blockers: 0 independent profile-matched lexical IPA gold; Google/Epitran dialect equivalence not independently established; lexical and grammatical tone/phonation/quantity, medials, kinzi, conjunct and coda coverage remain incomplete; manual accessibility QA remains outstanding. The repository is a deployed research prototype/partial linguistic system, not linguistically release-ready.

### 2026-11-16 · Visible provider-specific provisional previews

- PR #156 merged as `6a804901bf1f55fce3559696f73ce9ccc5373642`; source branch `feat/visible-provisional-provider-previews-2026-11-16`.
- Added a dedicated, visibly labelled PROVISIONAL preview section below canonical Ukrainian output. It assembles provider-specific IPA→Ukrainian candidate adaptations for project segmental rules, Epitran and Google WFST, preserving spaces/non-Myanmar text and marking segments without a candidate as `⟦…⟧`.
- Canonical IPA/Ukrainian fields are unchanged. External providers do not vote or become canonical; preview is diagnostic and explicitly not confirmed transcription.
- CI [43833796332](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43833796332) SUCCESS on feature head: 315 Python tests + 68 subtests, 70 built-browser Playwright tests, production build, generated data validation, npm tests and npm audit 0 vulnerabilities. A first test attempt failed only because an assertion expected wording different from the UI copy; corrected and reran the full workflow successfully.
- PR check [43833807816](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43833807816) SUCCESS. Main merge commit: `6a804901bf1f55fce3559696f73ce9ccc5373642`.
- Deployment [43834003555](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43834003555) for the first merge commit was cancelled while PR validation occupied the shared `pages` concurrency group. PR #157 fixed this by isolating each PR queue from the production main queue. Verification: main deployment [43834457247](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43834457247) completed SUCCESS with build, model generation, parity checks, tests, deploy and deployed-site smoke test all passing.
- Linguistic blockers remain: independent profile-matched IPA gold count 0; no accuracy score; provider dialect equivalence, tone/phonation/quantity and complex medials/kinzi/conjunct/coda coverage incomplete. Classification remains deployed research prototype, not linguistically release-ready.


### 2026-11-16 · Final Pages verification after queue-isolation fix

- PR #157 merged as `7548ffed7b264af836e1fbf124cdcff8d093a8c7`; main branch now contains the provider-preview UI and Pages concurrency isolation.
- Main test workflow [43834457242](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43834457242) SUCCESS. Python: 315 passed + 68 subtests; Node tests passed; production build and generated-data freshness passed; 70 built-browser Playwright tests passed; npm audit found 0 vulnerabilities.
- Production Pages workflow [43834457247](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43834457247) SUCCESS on exact main SHA `7548ffed7b264af836e1fbf124cdcff8d093a8c7`. Pinned Google WFST build, symbol-table invariants, input alphabet check, browser/upstream `thrax_g2p` parity, site build, all tests, deployment and live HTTP smoke test passed.
- Smoke test URL: https://clippyfirst.github.io/Burmese-Ukrainian-Phonetic-System-/. It fetched home, `system.html`, built JS/CSS, Mya2Rom JS/romanisations and Google WFST JSON; model `available=true` and `arc_count>0` assertions passed.
- The PR/main workflow overlap now runs concurrently under separate Pages concurrency groups; main deployment no longer waits behind PR preview builds. The cancelled earlier main run 43834003555 is superseded by the successful run 43834457247.
- Public homepage status date updated to 16.11.2026 and now explains the separately labelled provider previews.
- Readiness remains PARTIAL LINGUISTIC PROTOTYPE. Independent profile-matched IPA gold count is 0; accuracy is not measured; provider dialect equivalence and tone/phonation/quantity/medial/kinzi/conjunct/coda coverage remain incomplete. No linguistic release-readiness claim.

### 2026-11-16 · PR #159 — canonical output withholding for provisional segmental candidates

- **DONE_VERIFIED (implementation and PR validation):** PR [#159](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/159) merged by squash into `main` as `6986d4caf1f17f0b74bf7b921789cd4f016ef67e`; reviewed feature head was `bede352ce5ae1565dc7d45b4914cdda881c808ad`. The fix removes the fallback that copied segmental-only IPA and provisional Ukrainian adaptations into canonical `ipa`/`uk`. Canonical IPA now requires a selected profile/prosody-complete IPA; unresolved output is `?`. Canonical Ukrainian output requires a selected adaptation; unresolved Burmese remains bracketed. Candidate previews stay in the separate PROVISIONAL diagnostics UI.
- **DONE_VERIFIED (PR CI):** test workflow [43846969019](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43846969019) and PR Pages build workflow [43846969175](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43846969175) both SUCCESS on the exact feature head. The Pages build included pinned Google WFST construction, IPA symbol-table and input-alphabet invariants, upstream `thrax_g2p` parity, production build, unit tests and `npm run test:browser:built`; artifact upload succeeded. Browser suite: 70 passed on the PR validation workflow.
- **Acceptance behavior:** for `ကာ` with segmental-only `ka`, canonical fields withhold the unsupported claim (`ipa: ?`, `uk: ⟦ကာ⟧`); a separately labelled provisional preview may still show the candidate. Browser expectations were updated for `ကာ`, `ကေ`, `ကမ`, mixed text and punctuation.
- **DONE_VERIFIED (live public UI regression check):** after the successful main deployment, a real browser session on the public Pages URL entered `ကာ`, `ကေ`, `ကမ`, `မြန်`, `မာ`, and `မြန်မာ`. Observed canonical pairs were respectively `? / ⟦ကာ⟧`, `? / ⟦ကေ⟧`, `?? / ⟦က⟧⟦မ⟧`, `? / ⟦မြန်⟧`, `? / ⟦မာ⟧`, and `?? / ⟦မြန်⟧⟦မာ⟧`. Provider-specific previews remained separately labelled PROVISIONAL. The browser confirmed the intended separation in the live UI; these are contract/regression checks, not pronunciation-accuracy judgments.
- **DONE_VERIFIED (post-merge main CI and deployment):** exact main SHA `6986d4caf1f17f0b74bf7b921789cd4f016ef67e`. Main test workflow [43854422673](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43854422673) SUCCESS: 315 Python tests + 68 subtests, Node tests, build, generated-data freshness, npm audit (0 vulnerabilities), and 70 built-browser Playwright tests passed. Production Pages workflow [43854422771](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43854422771) SUCCESS: pinned Google WFST build/export, IPA symbol-table invariants, complete Burmese input-alphabet check, browser/upstream `thrax_g2p` parity, production build, tests, Pages artifact, deployment, and live HTTP smoke test all passed. The smoke test fetched `/`, `system.html`, built JS/CSS, Mya2Rom assets and `/models/google-burmese-wfst.json`, asserting `available === true` and `arc_count > 0`. Public site: https://clippyfirst.github.io/Burmese-Ukrainian-Phonetic-System-/.
- **Preserved:** PR #129 remains open and untouched because it is a stale divergent research/benchmark branch, not a dependency of this output-contract correction. PRs #147 and #155 remain merged.
- **Linguistic status unchanged:** independent profile-matched IPA gold count remains 0; accuracy is unmeasured. This fixes canonical-output honesty, not phonological coverage or linguistic accuracy. Readiness remains a deployed partial linguistic/research prototype, not linguistically release-ready.


### 2026-11-16 · PR #160 documentation merge and PR #129 reconciliation

- **DONE_VERIFIED:** documentation PR [#160](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/160) merged by squash as `80bcbc21978d0503b4fcc9585d00786de434af07`, based on main `6986d4caf1f17f0b74bf7b921789cd4f016ef67e`. It updates this execution matrix and the master handoff in place with the PR #159 canonical-output correction, exact CI/deployment evidence and live browser regression observations.
- **DONE_VERIFIED (post-merge main test workflow):** [43864791708](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43864791708) completed SUCCESS on exact main SHA `80bcbc21978d0503b4fcc9585d00786de434af07`; all 18 job steps passed. The full test job includes Python, Node, build, generated-data checks, npm audit and built-browser Playwright.
- **DONE_VERIFIED (post-merge production Pages workflow):** [43864791835](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43864791835) completed SUCCESS on the same SHA; build and deploy jobs both passed. Pinned Google WFST/OpenFst build, IPA symbol-table invariants, Burmese input alphabet validation, upstream `thrax_g2p` parity, production build, full tests and 70 built-browser Playwright tests passed. Pages artifact ID `14225011705` uploaded successfully. Deployment of exact commit `80bcbc21978d0503b4fcc9585d00786de434af07` was reported successful; live HTTP smoke fetched `/`, `/system.html`, built JS/CSS, Mya2Rom assets and `/models/google-burmese-wfst.json`, asserting `available=true` and `arc_count>0`. Public site: https://clippyfirst.github.io/Burmese-Ukrainian-Phonetic-System-/.
- **PR #129 reconciliation (reviewed, not merged):** [PR #129](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/129) remains open with head `d0be0c316fe59f64f1b2f71e484c10d1356dbf3b`, based on obsolete main `fab39881259df94be93634088a75667a13059cfc`; GitHub currently reports `mergeable=false`, `mergeable_state=dirty`. Its own description reports 53 commits ahead / 0 behind relative to that old base, not the current main. The branch's Google WFST benchmark script and optional benchmark workflow are byte-identical to current main; its hybrid engine, IPA adapter, tests, hybrid docs and external-renderer registry differ from current main's later evolved versions. The corresponding hybrid/benchmark functionality is already present on current main and was subsequently extended; merging the stale branch would reintroduce older snapshots and conflicts. **Decision: leave PR #129 and its branch untouched**; do not merge, close, or cherry-pick without a new scoped requirement. The research facts and constraints remain represented in current main's source registry, benchmark reports and hybrid implementation.
- **Task ledger:** PR #160 documentation update — DONE_VERIFIED; exact-main test CI — DONE_VERIFIED; exact-main Pages/deployment — IN_PROGRESS; PR #129 — DEFERRED/left open because stale and conflicting, no unique missing feature yet established.
- **Readiness:** deployed research prototype / partial linguistic system. Independent profile-matched IPA gold remains 0 and accuracy unmeasured; phonological coverage and manual accessibility QA remain incomplete. Independent IPA annotation stays DEFERRED per project-owner direction recorded 2026-11-14.

- **DONE_VERIFIED (limited live keyboard/accessibility smoke):** a browser-only manual pass on the public site at `https://clippyfirst.github.io/Burmese-Ukrainian-Phonetic-System-/` inspected the accessibility tree and keyboard focus order. The skip link is first and targets `main#main-content[tabindex="-1"]`; the Burmese textarea has the accessible name “Введіть бірманський текст” via a visually hidden `label` and carries `lang="my"`; navigation, sample/clear, method-switch and copy controls expose text names; results and research status expose named regions. No unreachable control or obvious focus-order break was observed in this pass. This is a limited browser keyboard/DOM accessibility smoke, not a screen-reader session, contrast audit, real-device touch-target test, or WCAG conformance assessment. **Remaining manual QA stays TODO** for screen readers, actual mobile devices, zoom/reflow and comprehensive contrast/state review.


### 2026-11-16 · Accessibility contrast correction and post-merge verification

- **DONE_VERIFIED:** documentation PR [#161](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/161) merged as `da0196ac8ceed6a6222c1d9d94a9ab50e8bb7504`. It records PR #160, stale PR #129 reconciliation, and the limited live keyboard/accessibility smoke (skip link, textarea accessible name and `lang="my"`, named controls/regions, focus reachability). It does not claim a screen-reader test or full WCAG conformance.
- **DONE_VERIFIED:** live homepage contrast spot-check found the Burmese textarea placeholder `#aaa69d` on white at **2.43:1**, below the 3:1 WCAG AA large-text threshold. PR [#162](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/162) changed it to `var(--muted)` (`#62666b`) with `opacity:1`; measured contrast is approximately **5.78:1**. A built-browser regression test now calculates the rendered pseudo-element/background ratio and requires `>=4.5:1`.
- **Verification of PR #162:** exact-head test workflow [43865918112](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43865918112) and Pages build workflow [43865945633](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43865945633) both SUCCESS; 315 Python tests + 68 subtests, 71 built-browser Playwright tests, Node tests, build, generated-data checks and npm audit (0 vulnerabilities). One intermediate push run failed because the test's CSS RGB parser used an incorrectly escaped digit regex; corrected on the final head and exact-head CI passed.
- **DONE_VERIFIED (post-merge main):** PR #162 squash merge / current main SHA `51268ab92468cc29a60ab27eacbfaad64b42184d`. Main test workflow [43866687391](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43866687391) SUCCESS: 315 Python tests + 68 subtests, 71 Playwright tests, Node tests, build, generated-data freshness and npm audit (0 vulnerabilities). Production Pages workflow [43866687424](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43866687424) SUCCESS: pinned Google WFST build, symbol-table/input-alphabet invariants, upstream `thrax_g2p` parity, build/tests, 71 Playwright tests, Pages artifact `14226731346`, deployment and live HTTP smoke for homepage, methodology page, JS/CSS, Mya2Rom assets and Google WFST JSON (`available=true`, `arc_count>0`).
- **Accessibility ledger:** DONE_VERIFIED — limited live keyboard/DOM accessibility smoke and homepage placeholder contrast correction with regression test. TODO — full manual screen-reader testing, physical mobile-device/touch-target review, zoom/reflow and comprehensive contrast/state audit. No WCAG conformance claim. A further methodology-page contrast spot-check could not be run in this session because the connected browser service exhausted its daily credits; no results are inferred for that page.
- **PR #129:** remains open and untouched; stale divergent research branch is not merged. Independent IPA annotation remains DEFERRED per project-owner direction; profile-matched IPA gold remains 0 and accuracy unmeasured. Repository readiness remains deployed partial linguistic/research prototype, not linguistically release-ready.


## 2026-11-16 — exact-main continuation checkpoint after PR #163

- Current `main` HEAD: `0f752b172b7c3bcc7f6b88c0204b7f27c9d9b10e`. PRs #160–#163 are merged. Exact-main test workflow [43868521807](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43868521807) and production Pages workflow [43868521797](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43868521797) both completed SUCCESS on this SHA. The test job passed corpus-structure validation, Python, npm audit/install, build, generated-data freshness, Node tests and built-browser Playwright; Pages build/deploy, Google WFST invariants/parity, artifact and deployed-site smoke all passed.
- PR #129 remains OPEN / DRAFT / non-mergeable. Fresh comparison against current main: DIVERGED, 53 ahead / 34 behind, merge base `fab39881259df94be93634088a75667a13059cfc`, 21 changed files. Prior reconciliation found no unique missing runtime feature; its old hybrid/benchmark snapshot must not be merged or cherry-picked blindly. Leave untouched.
- Issue #85 remains the human IPA pilot gate. Convention approval, two independent annotators, third adjudicator, curator, blind intake and 30 rights-cleared source-located lexeme groups are not complete; no one has been contacted or recruited. Independent annotation remains DEFERRED per owner direction.
- Ledger: DONE_VERIFIED — exact-main CI and Pages deployment; PARTIAL — phonological coverage, MLCTS primary-source verification, parity against independent gold and accessibility; TODO — full manual screen-reader/device/zoom/reflow/contrast-state QA; BLOCKED — primary MLC notation/entry evidence and reuse rights; DEFERRED — independent IPA annotation and stale PR #129 integration.
- Independent adjudicated IPA gold remains 0; accuracy remains null. This is a deployed partial research prototype, not linguistically release-ready or WCAG-certified. No runtime, linguistic data, release or production setting changed.


## 2026-11-16 — final exact-main verification after PR #164

- **Current default branch:** `main`; exact HEAD `372727de8ea2a2a61570c8dc880433e325230683`. PR [#164](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/164) merged the documentation reconciliation as this commit. No runtime, linguistic-data, IPA-label, Ukrainian-mapping, licensing, or release change was made by PR #164.
- **DONE_VERIFIED — exact-main engineering CI:** [test workflow 43887822173](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43887822173) completed SUCCESS on the exact SHA. Inspected job log: **315 Python tests + 68 subtests**, Node tests, production build, generated-data freshness, npm tests, **71 built-browser Playwright tests**, and both npm audit checks (**0 vulnerabilities**) passed. All 18 configured job steps succeeded.
- **DONE_VERIFIED — exact-main Pages deployment:** [Pages workflow 43887822197](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43887822197) completed SUCCESS on the exact SHA. All 24 build-job steps and all 4 deploy-job steps succeeded. This includes pinned Google Burmese WFST/OpenFst build, IPA symbol-table invariants, complete browser input-alphabet check, upstream `thrax_g2p` parity, production build/tests, artifact upload, deployment and live smoke test. The smoke test fetched homepage, `system.html`, built JS/CSS, Mya2Rom assets and Google WFST JSON, then verified `available=true` and `arc_count>0`.
- **Public deployment:** https://clippyfirst.github.io/Burmese-Ukrainian-Phonetic-System-/ — exact deployment version `372727de8ea2a2a61570c8dc880433e325230683` reported successful.
- **PR reconciliation:** only open PR is [#129](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/129), still a stale divergent draft. It remains untouched: its benchmark/hybrid functionality is already represented and evolved on current main; its old snapshot is not to be merged or cherry-picked blindly.
- **Research/accessibility boundary unchanged:** independent profile-matched adjudicated IPA gold remains **0**; empirical accuracy remains **null / NOT MEASURED**. Phonological coverage and primary MLC/MLCTS evidence remain incomplete; full manual screen-reader, physical-device/touch-target, zoom/reflow and comprehensive contrast/state QA remain TODO. Independent IPA annotation remains DEFERRED per owner direction; issue #85's human prerequisites are unmet.
- **Task ledger:** DONE_VERIFIED — exact-main CI, Pages deployment and live smoke for this SHA; PARTIAL — Yangon phonological coverage, MLCTS source conformity and parity against independent gold; BLOCKED — primary MLC notation/entry evidence and item-level reuse rights; TODO — remaining manual accessibility QA; DEFERRED — independent IPA annotation and stale PR #129 integration.
- **Readiness:** deployed engineering/research prototype, **not linguistically release-ready** and not WCAG-conformance-certified. Hosted GitHub Actions are the verification evidence; no local checkout/test execution is claimed.


## 2026-11-16 — exact-main continuation after PR #165

- **Baseline:** default branch `main`, starting HEAD `f7f7d41a116c265481bdc17c225a763becab6013`. PR [#165](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/165) merged the prior documentation checkpoint; no code or linguistic data changed in that merge.
- **DONE_VERIFIED — exact-main engineering CI:** [workflow 43911104561](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43911104561) SUCCESS on exact SHA `f7f7d41a116c265481bdc17c225a763becab6013`. Job log confirms **315 Python tests + 68 subtests passed**, **71 built-browser Playwright tests passed**, npm build and unit tests passed, generated web data was current, and both npm audit checks reported **0 vulnerabilities**. All configured test-job steps completed successfully.
- **DONE_VERIFIED — exact-main Pages deployment:** [workflow 43911104576](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43911104576) SUCCESS on the same SHA. The build job completed all 24 steps: pinned Google Burmese WFST/OpenFst build, symbol-table invariants, complete input-alphabet validation, browser/upstream `thrax_g2p` parity, production build, Node/browser tests and artifact upload. The deploy job completed all 4 steps, including deployment and live HTTP smoke for homepage, `system.html`, JS/CSS, Mya2Rom assets and Google WFST JSON (`available=true`, `arc_count>0`).
- **Public deployment:** https://clippyfirst.github.io/Burmese-Ukrainian-Phonetic-System-/ — Pages workflow reports successful deployment for exact SHA `f7f7d41a116c265481bdc17c225a763becab6013`.
- **PR/branch reconciliation:** recent PRs #146–#165 are merged. The only open PR remains [#129](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/129), OPEN / DRAFT / non-mergeable. Fresh comparison with current main: **DIVERGED, 53 commits ahead / 36 behind**, merge base `fab39881259df94be93634088a75667a13059cfc`, 21 changed files. Its benchmark/hybrid work is already represented and further evolved on main; do not merge or cherry-pick its stale snapshot. Leave PR and branch untouched.
- **Open human dependency:** [issue #85](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/issues/85) remains open. The versioned IPA convention, two qualified independent annotators, third adjudicator, curator, blind intake, 30 source-located rights-cleared lexeme groups and double annotation are not complete. No one has been contacted or recruited. Independent annotation remains **DEFERRED** under owner direction.
- **Research and rights status:** independent profile-matched adjudicated IPA gold = **0**; empirical accuracy = **null / NOT MEASURED**. Yangon phonological coverage and cross-runtime parity against independent gold remain **PARTIAL**. Exact-IPA lookup through the Ukrainian inventory adapter is **PARTIAL**; feature-distance ranking remains **BLOCKED** because the canonical target inventory is private, the current adapter requires a local inventory checkout, and the Burmese source IPA layer has no evidence-backed feature-vector adapter. Acceptance requires a versioned consumable target-inventory contract plus sourced/tested source-IPA vectors and deterministic ranking. Primary MLC notation/entry evidence and item-level reuse-rights verification remain **BLOCKED**. Full manual screen-reader, physical-device/touch-target, zoom/reflow and comprehensive contrast/state QA remain **TODO**. No WCAG conformance claim.
- **Local execution limitation:** this session could not clone the public repository because the container could not resolve `github.com` (DNS/network failure). No local test command is claimed. The exact-main hosted GitHub Actions above are verified evidence for `f7f7d41a116c265481bdc17c225a763becab6013`; they are not local execution.
- **Task ledger:** DONE_VERIFIED — exact-main hosted engineering CI, Pages deployment and deployed-asset smoke; PARTIAL — Yangon phonological coverage, MLCTS primary-source conformity and independent-gold parity; BLOCKED — primary MLC notation/entry evidence and rights verification; TODO — remaining manual accessibility QA; DEFERRED — independent IPA annotation/pilot and stale PR #129 integration.
- **Readiness:** deployed engineering/research prototype; **not linguistically release-ready** and not WCAG-conformance-certified. No runtime, linguistic registry, IPA labels, Ukrainian mappings, gold data, license decision, release, or production setting changed in this checkpoint.


## PR #171 exact-head reconciliation — 2026-11-18 (cde73025)

- **DONE_VERIFIED — Pages workflow [44310064259](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44310064259):** exact HEAD `cde73025a6e3ad6d0407f9051b6313e3ec4f7282`; build job SUCCESS, deploy job SKIPPED for pull-request event. This is not a production deployment.
- **DONE_VERIFIED — Python/package stage in Tests [44310064262](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44310064262):** independent IPA gold-corpus structure validation, Python editable install, wheel registry verification, pytest (**322 passed, 68 subtests passed**) and `npm ci` all passed.
- **BLOCKED — mandatory Tests workflow [44310064262]:** failed at `Fail on high-severity npm advisories` for GHSA-fc5q-39xc-vjpf / CVE-2026-112366 affecting transitive `picomatch@4.0.7`. The subsequent production build, generated-data check, Node tests, Playwright install and built-site browser tests were SKIPPED in this Tests job. Pages success is independent evidence and does not waive this required gate.
- **Upstream security recheck:** public npm metadata still identifies `picomatch@4.0.7` as the latest release; GitHub's advisory affects versions through 4.0.7 and gives no fixed version. No unreviewed override, downgrade, fork or audit suppression was adopted. References: [npm package](https://www.npmjs.com/package/picomatch), [GitHub advisory](https://github.com/advisories/GHSA-fc5q-39xc-vjpf), [OSV record](https://osv.dev/vulnerability/GHSA-fc5q-39xc-vjpf).
- **Integration reconciliation:** PR #171 is the preferred single review candidate combining the 23-file IPA-first implementation/support port with PR #168's finals CSV schema repair and canonical execution documents (26 changed files). PRs #169/#170 are earlier alternative integration paths; both remain open for comparison and must not be merged independently while #171 is reviewed. PR #171 remains stacked on #168. No branches were deleted, rewritten or retargeted; no merge, release or production deployment occurred.
- **Task ledger:** DONE_VERIFIED — finals CSV schema/test repair; Python IPA pipeline/wheel registry checks; exact-head Pages build and browser path. BLOCKED — mandatory high-severity npm audit and required Tests workflow. PARTIAL — Burmese phonological coverage and primary-source conformity. BLOCKED — adjudicated Yangon-profile IPA gold remains 0, so empirical accuracy is unmeasured; MLC/MLCTS item-level evidence and reuse rights remain incomplete. TODO — manual accessibility QA. DEFERRED — independent IPA annotation per owner direction.
- **Readiness:** engineering/research prototype; not release-ready. Security acceptance requires a maintainer-reviewed compatible fix or independently reviewed replacement, adversarial and compatibility tests, a clean high-severity audit, and all exact-head required CI passing. Linguistic release acceptance separately requires independently adjudicated profile-matched IPA gold, evidence-backed coverage and documented source rights.


## Historical research-branch reconciliation — 2026-11-18

- **DONE_VERIFIED — no missing source-claim port from `research/burmese-engine-benchmark-expansion-2026-11-11`:** its `data/burmese/source_claims.csv` contains 15 data rows; all 15 IDs are already present in current `main`, whose register has 221 rows. The branch is substantially stale; no claim rows were missing from main.
- **DONE_VERIFIED — benchmark implementation already in main:** `scripts/benchmark_google_fst.py` and `.github/workflows/optional-epitran-benchmark.yml` have identical blob SHAs on that research branch and main. No code port is needed.
- **Evidence-only WSSANLP resource:** `W16-3702` is already in `data/burmese/sources.csv`. ACL Anthology verifies the paper and its abstract; the proceedings paper describes 25,300 MLC dictionary words split into 25,000 training words, three 100-word open test sets and a separate 100-word closed test. The paper reports seven G2P approaches and PER/manual error review. Its romanized phone notation is not this project's IPA gold, and the paper citation does not establish redistribution rights for the underlying dictionary. Do not treat it as an adjudicated gold set. Sources: https://aclanthology.org/W16-3702/ and https://aclanthology.org/W16-37.pdf.
- **OpenSLR SLR80 intentionally not promoted:** the current `OPENSLR80` source row explicitly marks it historical metadata only and excluded from active text-only research by owner direction; no audio is to be acquired, processed, annotated or used for G2P/IPA acceptance. The old branch's renderer-registry entry proposing future expert audio review conflicts with that scope and is not ported. Official OpenSLR metadata and the LREC paper describe audio plus orthographic transcripts, not IPA labels; the corpus license is CC BY-SA 4.0. Sources: https://www.openslr.org/80/ and https://lrec-conf.org/proceedings/lrec2020/pdf/2020.lrec-1.777.pdf.
- **DONE_VERIFIED — older adapter branch reconciled:** `src/burmese_ukrainian/practical.py`, `src/web/ukrainian-adapter.js`, and `data/burmese/ukrainian_practical.csv` on `feat/burmese-ukrainian-practical-adapter-verified-final-2026-11-11` have identical blob SHAs to main. No port needed.
- **STALE branch not reused:** `feat/burmese-romanization-ukrainian-matrix-completion-2026-11-12` has older `romanization_ukrainian.csv` and `romanization_rimes_inventory.csv` blobs than main; its versions were not copied over newer mainline evidence.
- **Disposition:** retain the benchmark branch for historical reference; no cherry-pick or new runtime behavior justified by this comparison. No branch deleted or rewritten.


## Latest exact-head check after branch reconciliation — 2026-11-18 (`48efdae`)

- Tests PR run [44316293992](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44316293992): **FAILURE** at mandatory high-severity npm audit for GHSA-fc5q-39xc-vjpf / `picomatch@4.0.7`. Corpus-structure validation, Python install, wheel registry verification, pytest, and npm ci succeeded. Build, generated-data, Node and Playwright steps were skipped. No new code or linguistic regression is indicated by this documentation-only change.
- Pages PR run [44316292337](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44316292337): still **IN_PROGRESS** at last poll; WFST build step was running. Do not report success or deployment until the run completes.
- Latest branch HEAD at this checkpoint: `3001ae821abb6f1622b36230aa17fc8e39fb6bec` (matrix update); PR #171 remains draft and stacked on #168. `main` remains unchanged at `f7f7d41a116c265481bdc17c225a763becab6013`.


## Exact-head CI result — 2026-11-18 (`b7c8fe4d`)

- **DONE_VERIFIED — Pages workflow [44316607402](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44316607402): SUCCESS** on exact PR HEAD `b7c8fe4d46f50705ff5bcd46f42452fefe66b789`. This is a PR build; no production deployment is claimed.
- **BLOCKED — Tests workflow [44316607249](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44316607249): FAILURE** on that same exact HEAD. Corpus structure validation, editable Python install, wheel registry verification, pytest, and `npm ci` passed. The required `npm audit --audit-level=high` then failed with four high-severity findings in the dependency tree rooted at transitive `picomatch@4.0.7`, advisory GHSA-fc5q-39xc-vjpf (ReDoS via repeated extglobs). npm recommends a forced Vite downgrade (`vite@6.2.7`), which is a breaking change; it was not applied. Build, generated-data, Node and Playwright steps were skipped in this job.
- Duplicate push-triggered Tests run [44316601896](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44316601896) failed at the same audit gate; it is not a separate code regression.
- **Interpretation:** Python package/registry tests passed on the exact tip and Pages build/browser workflow passed on the exact tip. The mandatory Tests workflow remains blocked solely at the security audit step; skipped downstream steps are not represented as passed by this Tests run.
- No audit suppression, `--force` downgrade, override, fork or unreviewed dependency patch was applied. PR #171 remains OPEN and DRAFT, stacked on #168. Main remains unchanged; no merge, release or production deployment occurred.
- **Readiness:** research/engineering prototype, not release-ready. Security gate requires a maintainer-reviewed compatible fix or independently reviewed replacement, adversarial/compatibility tests, a clean high-severity audit and a successful exact-head required Tests workflow. Linguistic acceptance remains separately blocked by zero adjudicated Yangon-profile IPA gold, incomplete item-level source/reuse evidence and partial phonological coverage.


## Exact final CI outcome — 2026-11-18 (`374128a7`)

- **DONE_VERIFIED — Pages PR run [44320245648](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44320245648): SUCCESS** on exact HEAD `374128a7f4f0f1d6ed6a64efe6122ddfee9c328f`. WFST/OpenFst build, IPA symbol-table and browser input-alphabet invariants, static model export, upstream parity, production build, Node tests, Chromium/Playwright built-site tests and artifact upload passed. Deploy was skipped for the PR event; no production deployment.
- **BLOCKED — Tests PR run [44320245620](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44320245620): FAILURE** on that exact HEAD. Corpus structure validation, Python install, wheel registry verification, pytest (322 passed; 68 subtests passed), and `npm ci` passed. Mandatory high-severity npm audit failed on GHSA-fc5q-39xc-vjpf / transitive `picomatch@4.0.7`; later build/generated-data/Node/Playwright steps were skipped in this workflow.
- Duplicate push Tests [44320232869](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44320232869) failed at the same audit gate.
- This exact-head evidence closes the earlier pending Pages checkpoint. PR #171 remains open/draft; #168/#169/#170 remain open alternatives; main unchanged. No merges, branch deletion, release or deployment.


## Upstream picomatch remediation triage — 2026-11-18

- **PR #238 is not an acceptable complete fix:** it has three approvals, but reviewer reproductions on the proposed head `44f192261f312ddf236cb7bdc05d8f22663f98f9` still show exponential behavior for `+(*)`, `*(*)`, and `+(a*)`; independent follow-up also timed out `+(*)`. Its approvals do not resolve the reproduced residual cases. Source: https://github.com/micromatch/picomatch/pull/238.
- **PR #273 is a promising but unverified candidate, not a released fix:** it rewrites star-literal repeated extglobs and adds eight focused tests. Its author reports 2,006 passing tests, lint clean, and 6,039,264 finite pattern/string equivalence pairs with zero differences. However, as of this check it has zero submitted reviews, zero GitHub check runs, no CI status checks, and remains open/unmerged. These are author-reported results, not independently reproduced evidence. Source: https://github.com/micromatch/picomatch/pull/273.
- Latest upstream release remains `4.0.7` (2026-08-24); no subsequent fixed release was found in the GitHub releases list. The security advisory remains unresolved in the dependency graph.
- **Disposition: BLOCKED; no dependency change.** Do not import either PR as a patch, override, fork or lockfile rewrite yet. Acceptance requires maintainer-reviewed/merged upstream remediation or a separately reviewed compatible replacement, independently run adversarial tests for the known residual cases and semantic-equivalence/compatibility coverage, then clean high-severity audit and exact-head required CI.
- Repository exposure remains bounded by the lockfile's dev-only dependency classification, but this does not waive the required audit gate or establish safety if untrusted glob patterns reach build tooling.

## 2026-11-18 continuation — exact integration-tip CI closeout (`ddad7f5e`)

- Current integration branch `integration/burmese-ipa-finals-2026-11-18`, exact HEAD `ddad7f5e08c674966c7f0b2431859878710da719`; main remains `f7f7d41a116c265481bdc17c225a763becab6013`.
- Pages PR run [44336176912](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44336176912) completed SUCCESS on the exact HEAD. WFST/OpenFst build, IPA symbol table and browser alphabet checks, static export, upstream `thrax_g2p` parity, npm build/unit tests, Chromium install, built-site Playwright and Pages artifact upload passed. Deploy was skipped for the PR event; no production deployment is claimed.
- Tests PR run [44336176587](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44336176587) completed FAILURE on the same exact HEAD at mandatory `npm audit --audit-level=high` for GHSA-fc5q-39xc-vjpf / transitive `picomatch@4.0.7`. Corpus validation, Python editable install, wheel registry verification, pytest and `npm ci` passed before the audit; subsequent build/generated-data/Node/Playwright steps were skipped in this job. Pages success independently establishes those build/browser checks on the same SHA but does not clear the required audit gate.
- PR #171 body now reflects both exact-head outcomes. PR #171 remains OPEN/DRAFT/mergeable, stacked on #168. No merge, dependency workaround, release or production deployment. Main unchanged.
- Remaining blockers: reviewed/released picomatch remediation plus adversarial/compatibility tests and clean required audit; independently adjudicated Yangon-profile IPA gold (0 records, accuracy unmeasured); incomplete tone/register/medial/rime/coda evidence and primary MLC/MLCTS item-level source/reuse rights; manual screen-reader/physical-device/zoom/reflow/contrast QA. Independent IPA annotation remains DEFERRED per owner scope.
- Readiness: engineering/research prototype, not release-ready.

## Exact documentation-tip CI closeout — 2026-11-18 (`a0202336e9f88f96039d957bb21b92f0ccdaf93b`)

- Pages [44339640438](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44339640438) **SUCCESS** on exact SHA: pinned WFST/OpenFst, IPA symbol-table and browser alphabet checks, static export, upstream parity, production build, Node tests, Chromium/Playwright and Pages artifact upload passed. Deploy skipped for PR event; no production deployment.
- Tests [44339640388](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44339640388) **FAILURE** on same SHA at required high-severity npm audit (four high findings, including GHSA-fc5q-39xc-vjpf / transitive `picomatch`). Corpus validation, Python install, wheel verification, pytest (322 + 68 subtests) and `npm ci` passed; later build/generated-data/Node/Playwright steps skipped in that job.
- PR #171 body reconciled. It remains OPEN/DRAFT/unmerged. No override, forced downgrade, fork, patch or audit suppression. Security and linguistic acceptance remain incomplete; research/engineering prototype, not release-ready. Documentation-only descendants do not alter runtime/data/linguistic rules.

## 2026-11-18 — additional MLC dictionary access route (metadata only)

- Added CiNii Books NCID BA24767941 as `CINII_MLC1993_DICT_HOLDINGS` in the source registry and claim `CLM-MLC-DICT-1993-CINII-HOLDINGS-001`. CiNii identifies the 1993 MLC Myanmar-English Dictionary (xxiii, 635, iii pages) and lists seven Japanese library holdings: Osaka University, Kyoto University, GRIPS, Tokyo University of Foreign Studies, Nagaoka University of Technology, IDE-JETRO and Hitotsubashi University. Source: https://ci.nii.ac.jp/ncid/BA24767941.
- **Evidence boundary:** catalogue metadata only. No physical/digital copy was accessed; no entry, transcription key, MLCTS/IPA column or reusable content inspected. Do not treat this as phonological evidence or change runtime. It is a concrete retrieval route for future primary-source review, not closure of the MLC source-content/rights blocker.

## Optional raw-output diagnostics — 2026-11-18 (PR head `7f551df93b53fe775bd9a10d75445653eca827b9`)

- **DONE_VERIFIED — optional workflow [44353665567](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44353665567): SUCCESS** across all three jobs. Artifacts: Epitran raw output (SHA-256 `1092f31196c9580a55f0f54af7f05749089493f5897aa33dd3bb995d9d708feb`), Google WFST raw output (`a31955361f80647b034bcc723ad2f4fa2993ba150eab9be85abd2a42eae6a4eb`), and CRF raw output (`0662459bcfc147175b12170de4da9c6b208d3f6bc329ce42ad5d042cfc92bd46`).
- Epitran 1.35.3 returned six outputs for six **STRUCTURAL_ONLY** probes; eligible verified gold = 0 and accuracy = null.
- Pinned Google Burmese Thrax/OpenFst returned six outputs for six structural-only probes with zero runtime errors; independent gold = 0 and accuracy = null. This confirms build/execution only, not IPA or dialect accuracy.
- Pinned CRFsuite v2 returned predictions for 100 deterministic source-attested myG2P rows; 84 were source-concordant. Gold = 0 and accuracy = null. The probe supplies syllable boundaries, exact model training membership is unknown, and train/test overlap is possible; concordance is diagnostic only. myG2P is CC BY-NC-SA 4.0 and used test-only; no data/model entries copied into repository runtime or gold.
- **Interpretation:** all three optional diagnostics executed successfully, but none supplies independent validation or supports an accuracy claim. Keep linguistic acceptance BLOCKED/PARTIAL.

## Exact PR-head CI closeout — 2026-11-18 (`7f551df93b53fe775bd9a10d75445653eca827b9`)

- **DONE_VERIFIED — Pages [44353665074](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44353665074): SUCCESS** on exact PR head. WFST/OpenFst build, IPA symbol-table and browser alphabet checks, static export, upstream parity, production build, Node tests, Chromium/Playwright and Pages artifact upload passed; deploy skipped for PR event.
- **BLOCKED — Tests [44353666294](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44353666294): FAILURE** at mandatory high-severity npm audit after corpus validation, Python install, wheel verification, pytest (322 + 68 subtests) and `npm ci` passed. Build/generated-data/Node/Playwright steps skipped in this job.
- Optional raw-output diagnostics [44353665567](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44353665567) succeeded, with independent gold = 0 and accuracy null for Epitran, Google WFST and CRF. No accuracy claim.

## Exact-head CI and diagnostic closeout — 2026-11-18 (`8f0f7961b41b5c894e046dcc79b603be0e165b28`)

- **DONE_VERIFIED — required Tests workflow [44376444433](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44376444433): SUCCESS on exact PR HEAD.** All 31 job steps completed successfully. Corpus structure validation, editable Python install, wheel registry verification, pytest (**322 passed, 68 subtests passed**), `npm ci`, both high-severity npm audit invocations (**0 vulnerabilities**), production build, generated-web-data freshness, Node tests, Chromium installation and built-site Playwright (**73 passed**) all passed.
- **DONE_VERIFIED — Pages build [44376444483](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44376444483): SUCCESS on the same exact HEAD.** Pinned Google Burmese WFST/OpenFst build, IPA symbol-table invariants, browser input alphabet parity, static browser model export, upstream `thrax_g2p` parity, production build, Node tests, Chromium/Playwright, Pages configuration and artifact upload all passed. Deploy job was skipped because this is a PR event; no production deployment is claimed.
- **DONE_VERIFIED — optional raw-output diagnostics [44376444492](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44376444492): SUCCESS across Epitran/raw-output, CRFsuite baseline and Google WFST raw-output jobs.** This verifies reproducible diagnostic execution only. The diagnostic protocol remains non-gold; no independent Yangon IPA gold has been added, and no accuracy claim is supported by these runs.
- The prior GHSA-fc5q-39xc-vjpf audit failure is superseded for this HEAD by successful required audit runs reporting zero vulnerabilities. No dependency override, downgrade, vendored patch or audit suppression was applied.
- **Task ledger:** required CI, package/corpus checks, npm audit, build, generated-data check, Node and browser tests, Pages artifact build, and optional diagnostic execution are DONE_VERIFIED on exact HEAD. Linguistic acceptance remains PARTIAL/BLOCKED: independently adjudicated Yangon IPA gold = 0; accuracy unmeasured; primary MLC/MLCTS evidence and reuse rights incomplete; phonological coverage incomplete; manual accessibility QA TODO; independent annotation DEFERRED.
- PR #171 remains OPEN/DRAFT/unmerged. No production deployment, release, merge, force-push or branch deletion occurred. **Readiness remains engineering/research prototype, not linguistically release-ready or WCAG-conformance-certified.**


## Exact documentation-tip CI closeout — 2026-11-18 (`98e2b301fe1aa12d6f2b930fb9d9908317738040`)

The latest documentation-only integration tip has now completed all four applicable CI runs. Run metadata confirms every run's `head_sha` is exactly `98e2b301fe1aa12d6f2b930fb9d9908317738040`.

- **DONE_VERIFIED — PR Tests [44378628219](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44378628219): SUCCESS.** All 31 job steps passed: independent IPA corpus-structure validation, editable Python install, wheel registry verification, pytest (**322 passed, 68 subtests passed**), `npm ci`, high-severity npm audit, production build, generated-web-data freshness, Node tests, Chromium installation and built-site Playwright (**73 passed**).
- **DONE_VERIFIED — push Tests [44378609571](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44378609571): SUCCESS** on the same exact SHA; all configured test/audit/build/browser steps passed.
- **DONE_VERIFIED — Pages build [44378628098](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44378628098): SUCCESS.** Pinned Google Burmese WFST/OpenFst build, IPA symbol-table invariants, browser input alphabet parity, static browser model export, upstream `thrax_g2p` parity, production build, Node tests, Chromium/Playwright and Pages artifact upload passed. The deploy job was skipped for this PR event; this is not a production deployment.
- **DONE_VERIFIED — optional diagnostics [44378628110](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44378628110): SUCCESS** across raw-output, CRFsuite and Google WFST jobs. These are reproducibility/raw-output diagnostics only, not independent gold or accuracy evidence.
- GitHub run metadata confirms all four run IDs above target exact `head_sha` `98e2b301fe1aa12d6f2b930fb9d9908317738040`. The canonical branch head at this verification was the same SHA.
- **Task ledger:** required Tests, push Tests, package/corpus validation, security audit, build, generated-data check, Node/browser tests, Pages artifact build and optional diagnostic execution are DONE_VERIFIED on this exact tip. Linguistic acceptance remains PARTIAL/BLOCKED: independently adjudicated Yangon IPA gold = 0; accuracy unmeasured; primary MLC/MLCTS evidence and reuse rights incomplete; phonological coverage partial; manual accessibility QA TODO; independent annotation DEFERRED.
- PR #171 remains OPEN/DRAFT/unmerged. No merge, production deployment, release, force-push or branch deletion occurred. **Readiness remains engineering/research prototype, not linguistically release-ready or WCAG-conformance-certified.**


## API layer-status contract — 2026-11-18

- **BUR-012 — DONE_VERIFIED.** Added `graphemic_status` / `graphemicStatus` and `phonology_status` / `phonologyStatus` alongside the existing independent IPA and Ukrainian status fields. The Python aggregate excludes non-Myanmar passthrough runs, matching the browser's Myanmar-unit boundary.
- Added `schemas/analysis-layer-status.schema.json` with runtime-specific status enums and schema validation in `tests/test_schema_validation.py`. Python and browser tests cover established segmental output, a structurally valid but phonologically partial medial case, unsupported structure, empty input and mixed-script passthrough.
- Implementation commit: `c607cca53d63f3d4fd606e328010b25eef0b601d`. Exact PR Tests [44389661155](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44389661155) and push Tests [44389647797](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44389647797) succeeded: **324 pytest + 68 subtests, 73 built-site Playwright tests**, npm audit 0 vulnerabilities, build and generated-data checks passed. Optional diagnostics [44389661175](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44389661175) succeeded in all three jobs; raw-output only, not gold.
- The layer-status contract does not add any phonological rule or IPA gold. Independently adjudicated Yangon IPA gold remains 0; accuracy remains unmeasured; source rights, full phonological coverage and manual accessibility QA remain open.


## Structural, UI and exact-head CI closeout — 2026-11-18

- **DONE_VERIFIED — BUR-010:** bounded Unicode normalization/segmentation contract; tests cover canonical equivalence, Myanmar block/inventory boundaries, mixed scripts, digits/punctuation, CRLF, zero-width and C0/C1 controls, malformed virama, reordered marks and lossless assigned-letter/mark accounting.
- **DONE_VERIFIED — BUR-011:** structural parser contract; tests cover four medials, five pairs, two triples, kinzi-final nasal and syllable boundaries, subjoined consonants, coda attachment, legal mark order and malformed virama. These are structural expectations, not IPA gold.
- **DONE_VERIFIED — BUR-012:** separate Python/browser graphemic, source-phonology, IPA and Ukrainian-adaptation status fields, with runtime-specific JSON Schema and tests.
- **DONE_VERIFIED — BUR-016:** README and browser research notice describe the limited research-prototype scope; UI now displays each layer status and tests verify a segmental-only candidate remains analysis-dependent/provisional.
- Exact code/UI head: `ea37329ae4a3ba59442a3a61e56210e7b971e8b2`.
  - PR Tests [44392021017](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44392021017): SUCCESS — **325 pytest, 68 subtests, 74 Playwright**, production build, generated-data freshness, Node tests, npm audit 0 vulnerabilities.
  - Push Tests [44392004315](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44392004315): SUCCESS on the same exact SHA.
  - Pages build [44392020805](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44392020805): SUCCESS — pinned Google Burmese WFST/OpenFst, IPA symbol-table invariants, browser input alphabet parity, static model export, upstream `thrax_g2p` parity, build, Node/browser tests and Pages artifact upload. Deploy job skipped for PR event; no production deployment.
  - Optional diagnostics [44392020840](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44392020840): SUCCESS across raw-output, CRF and Google WFST jobs; diagnostic reproducibility only, not accuracy.
- Remaining blockers: independent adjudicated Yangon IPA gold = 0; accuracy unmeasured; MLC/MLCTS primary source and reuse rights incomplete; full vowels/medials/codas/tone/phonation/quantity/profile coverage partial; manual accessibility QA TODO; independent audio annotation DEFERRED by owner direction.
- PR #171 remains OPEN/DRAFT/unmerged. No release, force-push, branch deletion or production deployment occurred.


## Exact-head implementation and CI closeout — 2026-11-18 (`42c53bb1cab2b2e17baea5ee6abc2365917fe75f`)

- **DONE_VERIFIED — BUR-012 independent analysis-layer status contract:** Python exposes `graphemic_status` and `phonology_status`; browser exposes `graphemicStatus` and `phonologyStatus`. Existing IPA and Ukrainian adaptation statuses remain independent. Runtime-specific JSON Schema, enum alignment, Python/browser tests, and mixed-script Myanmar-unit scoping are implemented. This is status/uncertainty metadata, not new phonological coverage.
- **DONE_VERIFIED — research UI status presentation:** browser UI displays the independent layer statuses; regression tests cover the provisional/segmental-only case. README and architecture documentation explicitly preserve the distinction between segmental candidates and canonical full-profile pronunciation.
- **DONE_VERIFIED — PR Tests [44392937073](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44392937073): SUCCESS on exact HEAD.** Python: **325 passed, 68 subtests passed**; npm audit: **0 vulnerabilities**; production build, generated-web-data freshness, Node tests, and built-site Playwright: **74 passed**. Corpus/schema validation, editable install and wheel registry verification also passed.
- **DONE_VERIFIED — push Tests [44392923302](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44392923302): SUCCESS** on the same exact HEAD, with the same Python/browser counts and zero npm vulnerabilities.
- **DONE_VERIFIED — Pages artifact build [44392936981](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44392936981): SUCCESS.** Pinned Google Burmese WFST/OpenFst build, IPA symbol-table invariants, browser alphabet parity, static model export, upstream `thrax_g2p` parity, production build, Node/browser tests, Pages configuration and artifact upload passed. Deploy job was **SKIPPED** for this PR event; no production deployment is claimed.
- **DONE_VERIFIED — optional raw-output diagnostics [44392937034](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44392937034): SUCCESS** across Google WFST raw-output, CRF baseline and raw-output comparator jobs. These remain reproducibility diagnostics, not independent gold evaluation or accuracy evidence.
- GitHub confirms the branch is **137 commits ahead, 0 behind** `main`; PR #171 is **OPEN/DRAFT/unmerged**, mergeable, and based on `a4f730157c837354fbfb8cbadab8b08279e1fc5e`. No merge, force-push, branch deletion, release or production deployment occurred.
- **Remaining acceptance blockers:** independently adjudicated Yangon IPA gold = 0; accuracy unmeasured; primary MLC/MLCTS source evidence and reuse rights incomplete; full vowels, medials, codas, tone, phonation, quantity and profile coverage remain partial; manual assistive-technology/keyboard/zoom/reflow/mobile accessibility QA remains TODO; independent annotation remains deferred pending qualified annotators and rights-cleared data.
- **Readiness:** engineering CI is DONE_VERIFIED on exact HEAD; the repository remains a research/engineering prototype, **not linguistically release-ready and not WCAG-conformance-certified**. Diagnostic outputs must not be presented as accuracy scores.


## Final exact-head CI verification — 2026-11-18 (`86c5f4f90689882a8ebcb537bfae27d1fe7d206b`)

- **DONE_VERIFIED — PR Tests [44393965534](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44393965534): SUCCESS** on exact HEAD. Logs confirm **325 pytest + 68 subtests**, **74 built-site Playwright tests**, both npm audit invocations reporting **0 vulnerabilities**, production build, generated-web-data freshness, Node tests, corpus/schema validation, editable install and wheel registry verification.
- **DONE_VERIFIED — push Tests [44393948559](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44393948559): SUCCESS** on the same exact HEAD. Logs independently confirm 325 pytest + 68 subtests, 74 Playwright and zero npm vulnerabilities.
- **DONE_VERIFIED — GitHub Pages artifact build [44393965346](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44393965346): SUCCESS** on exact HEAD. Pinned Google Burmese WFST/OpenFst build completed; IPA unique-decodability, phoneme symbol-table currentness and TSV currentness checks passed; static browser export, parity checks, production build and artifact upload succeeded. The deploy job was skipped for this PR event; **no production deployment is claimed**.
- **DONE_VERIFIED — optional diagnostics [44393965297](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44393965297): SUCCESS** on exact HEAD. Epitran raw-output, CRF baseline and Google WFST raw-output jobs completed and uploaded artifacts. Google WFST: 6/6 outputs, 0 runtime errors, independent gold count 0, accuracy null. CRF: 100 rows, 100 predictions, 84 source-concordant rows, gold count 0, accuracy null, scoring status `NOT_SCORED_POSSIBLE_TRAINING_OVERLAP`. These are diagnostic outputs only and must not be represented as accuracy evidence.
- **Task ledger:** all four configured engineering workflows are DONE_VERIFIED on exact HEAD `86c5f4f...`; the prior exact-head documentation-only commit `86c5f4f...` is the verified tip. This closeout note itself is being added as a documentation-only follow-up and will require its own CI run before its SHA is marked verified.
- **Remaining blockers unchanged:** independently adjudicated Yangon IPA gold = 0; accuracy unmeasured; primary MLC/MLCTS source evidence and reuse rights incomplete; full phonological coverage partial; manual accessibility QA TODO; independent annotation deferred pending qualified annotators and rights-cleared data.
- PR #171 remains OPEN/DRAFT/unmerged. No release, merge, force-push, branch deletion or production deployment occurred. Readiness remains research/engineering prototype, not linguistically release-ready or WCAG-conformance-certified.


## IPA gold pilot preparation — 2026-11-18

- **DONE_VERIFIED (preparatory documentation only):** added `docs/ipa-convention-sheet-draft.md`, a structured specialist decision draft derived from the existing gold-collection playbook and typed IPA schema. It makes profile, transcription kind, prosody/phonation, vowels, syllable boundaries, medials, codas, uncertainty and schema-fit decisions explicit.
- **BLOCKED — linguistic approval:** draft is intentionally not approved and supplies no IPA labels or selected disputed analyses. The pilot cannot start until the profile/convention is approved by a qualified reviewer, two independent annotators and a separate adjudicator are confirmed, source/item rights are checked, and a private blind-intake dry-run passes.
- Existing Issue [#85](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/issues/85) remains the human recruitment and pilot coordination tracker. No external contact or recruitment was performed.
- No runtime rule, dataset, gold record, benchmark score or accuracy claim was added. This work only reduces the preparation/documentation ambiguity; scientific readiness remains blocked.


## Exact final-tip CI closeout — 2026-11-18 (`ed7d5905bfcd1b21e2b19724de4468045ce79b3e`)

GitHub Actions job metadata was re-polled after the earlier pending update. All four configured workflows now have completed jobs on this exact commit:

- **DONE_VERIFIED — PR Tests [44396077489](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44396077489): SUCCESS.** Corpus structure validation, Python install, wheel registry verification, pytest, npm ci, high-severity npm audit, production build, generated-data freshness, Node tests, Chromium installation and built-site Playwright all passed. The job had no failed or skipped test steps.
- **DONE_VERIFIED — Push Tests [44396061046](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44396061046): SUCCESS** on the same exact SHA; all configured steps passed.
- **DONE_VERIFIED — Pages artifact build [44396077232](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44396077232): SUCCESS.** Pinned Google Burmese WFST/OpenFst build, IPA symbol-table invariants, browser alphabet parity, static model export, upstream `thrax_g2p` parity, production build, Node/browser tests and Pages artifact upload passed. Deploy job was **SKIPPED** for the PR event; no production deployment occurred.
- **DONE_VERIFIED — optional diagnostics [44396077439](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44396077439): SUCCESS** across raw-output comparator, CRF baseline and Google WFST raw-output jobs. These remain diagnostic outputs only, not independent gold or accuracy evidence.

The exact-head engineering CI gate is therefore green on `ed7d5905bfcd1b21e2b19724de4468045ce79b3e`. PR #171 remains OPEN/DRAFT/mergeable/unmerged; no review submissions or inline review threads were returned by GitHub at this check. No merge, release, force-push, branch deletion or production deployment occurred. Linguistic acceptance is unchanged: independently adjudicated Yangon IPA gold = 0; accuracy unmeasured; expert convention approval, qualified annotators/adjudicator/curator, rights-cleared attested items and private blind intake remain blockers; full phonological coverage and manual accessibility QA remain incomplete. Readiness remains research/engineering prototype, not linguistically release-ready or WCAG-conformance-certified.


## Exact latest-head CI closeout — 2026-11-18 (`ca138eb60bc95a2accd2d6bfa3e111b0ce905101`)

All four configured engineering workflows completed successfully on the exact integration tip:
- PR Tests [44404325558](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44404325558): SUCCESS.
- Push Tests [44404308900](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44404308900): SUCCESS.
- Pages artifact build [44404325607](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44404325607): SUCCESS, including pinned Google Burmese Thrax/OpenFst, IPA symbol-table invariants, browser alphabet parity, static export, upstream `thrax_g2p` parity, production build, Node/browser tests and artifact upload. Deploy was SKIPPED for the PR event; no production deployment.
- Optional diagnostics [44404325554](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44404325554): SUCCESS across raw-output comparator, CRF baseline and Google WFST raw-output. These remain diagnostic-only, not independent gold or accuracy evidence.

The integration branch is 148 commits ahead of `main` and 0 behind at this comparison; PR #171 remains OPEN/DRAFT/mergeable/unmerged and is stacked on `fix/finals-registry-schema-2026-11-17`. No rebase, merge, deployment, release, force-push or branch deletion occurred.

Scientific acceptance remains PARTIAL/BLOCKED: independently adjudicated Yangon-profile IPA gold = 0; accuracy unmeasured; specialist convention approval, two independent annotators, separate adjudicator, curator, 30 attested items with item-level source locators/rights, and private blind-intake dry-run remain unresolved. Full phonological coverage and manual accessibility QA are incomplete. Research/engineering prototype only; not linguistically release-ready or WCAG-conformance-certified. No runtime, corpus, gold-label or linguistic-rule changes were made in this CI closeout.


## Exact latest integration-tip CI closeout — 2026-11-18 (`afaa32a748f836f78a28b4fb287dcbe4bd8c0641`)

All four configured workflows have now completed successfully on the exact current integration head:

- **DONE_VERIFIED — PR Tests [44406181613](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44406181613): SUCCESS.** Required Python/package/corpus checks, npm install and high-severity audit, production build, generated-data freshness, Node tests and **74 built-site Playwright tests** passed.
- **DONE_VERIFIED — Push Tests [44406161737](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44406161737): SUCCESS.** All configured steps passed, including **74 built-site Playwright tests**.
- **DONE_VERIFIED — Pages artifact build [44406181681](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44406181681): SUCCESS.** Pinned Google Burmese WFST/OpenFst build, IPA symbol-table invariants, browser input alphabet parity, static browser model export, upstream `thrax_g2p` parity, production build, Node tests, Chromium/Playwright and Pages artifact upload passed. The deploy job was **SKIPPED** for the PR event; no production deployment occurred.
- **DONE_VERIFIED — optional diagnostics [44406181652](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44406181652): SUCCESS** across the pinned CRF baseline, raw-output comparator and Google WFST raw-output jobs. These are reproducibility/raw-output diagnostics only, not independent gold or accuracy evidence.

The exact-head engineering CI gate is green on `afaa32a748f836f78a28b4fb287dcbe4bd8c0641`. PR #171 remains OPEN/DRAFT/mergeable/unmerged; it is stacked on `fix/finals-registry-schema-2026-11-17`, 151 commits ahead of `main` and 0 behind at the recorded comparison. No merge, release, force-push, branch deletion or production deployment occurred.

**Linguistic acceptance remains PARTIAL/BLOCKED:** independently adjudicated Yangon-profile IPA gold = 0; accuracy unmeasured; specialist convention approval, qualified annotators/adjudicator/curator, rights-cleared attested items and private blind-intake remain unresolved; full phonological coverage and manual accessibility QA remain incomplete. The optional benchmarks do not change this evidence status. Readiness remains engineering/research prototype, not linguistically release-ready or WCAG-conformance-certified. No runtime, corpus, gold-label or linguistic-rule changes were made in this CI closeout.


## Exact CI closeout — integration tip `6c5190683bce286cfc46c52497cabdc6d7b2fa07` (2026-11-18)

All four configured workflows completed successfully on this exact SHA; run metadata confirms each `head_sha` matches:

- **DONE_VERIFIED — PR Tests [44407661913](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44407661913): SUCCESS.** Corpus structure validation, editable Python install, wheel registry verification, pytest, npm install, high-severity npm audit, production build, generated-data freshness, Node tests, Chromium installation and built-site Playwright suite all passed.
- **DONE_VERIFIED — Push Tests [44407648376](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44407648376): SUCCESS** on the same SHA; all configured steps passed, including built-site browser tests.
- **DONE_VERIFIED — Pages artifact build [44407661700](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44407661700): SUCCESS.** Pinned Google Burmese WFST/OpenFst build, IPA symbol-table invariants, browser-input alphabet parity, static browser-model export, upstream `thrax_g2p` parity, production build, Node tests, Chromium/Playwright and Pages artifact upload passed. The deploy job was **SKIPPED** for the PR event; no production deployment occurred.
- **DONE_VERIFIED — optional diagnostics [44407661678](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44407661678): SUCCESS.** Pinned Google WFST, CRF baseline and raw-output comparator jobs passed and uploaded outputs/provenance. These are reproducibility/raw-output diagnostics only, not independent gold or accuracy evidence.

The exact-head engineering CI gate is green on `6c5190683bce286cfc46c52497cabdc6d7b2fa07`. PR #171 remains OPEN/DRAFT/mergeable/unmerged, based on `fix/finals-registry-schema-2026-11-17`. This closeout changed no runtime, phonology, source data, corpus, gold labels or benchmark methodology.

**Linguistic acceptance remains PARTIAL/BLOCKED:** independently adjudicated Yangon-profile IPA gold = 0; accuracy unmeasured; specialist convention approval, qualified annotators/adjudicator/curator, rights-cleared attested pilot items and private blind intake remain unresolved; full phonological coverage and manual accessibility QA remain incomplete. No accuracy claim follows from optional raw-output diagnostics. Readiness remains engineering/research prototype, not linguistically release-ready or WCAG-conformance-certified.


## PR #129 stack reconciliation — 2026-11-19

The 2026-11-19 audit corrected an earlier changed-file-only comparison. PR #129 has 11 paths unique to its own diff relative to its old base, but those paths are already present in PR #171's base tree (#168 head a4f730157c837354fbfb8cbadab8b08279e1fc5e) and are inherited by the effective #171 tree. Verified by fetching the stack-base and #171 versions of src/burmese_ukrainian/hybrid.py and scripts/benchmark_google_fst.py; the evidence-gated provider API, Google WFST raw-output harness, registry, tests and supporting research docs are already present. Do not port this work again.

PR #129 remains OPEN/DRAFT, head d0be0c316fe59f64f1b2f71e484c10d1356dbf3b, diverged from current main and mergeable=false. Its description and comments were corrected; PR #171 also received an integration note. No merge, rebase, close, force-push or branch deletion occurred.

This reconciliation adds no new linguistic evidence. External candidates remain diagnostic-only; provider priority is not accuracy; myG2P CC BY-NC-SA 4.0 data is not bundled; Google WFST smoke has 0 independent gold and accuracy=null. No code or corpus changes were made in this review.


## Exact documentation-tip CI closeout — 2026-11-19 (`65c823c8d6a2a50f30a73bdf7fec99497a8c4fb2`)

All three configured PR workflows completed successfully on this exact HEAD:
- **DONE_VERIFIED — PR Tests [44498785399](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44498785399): SUCCESS.** Independent IPA gold corpus structure, editable install, wheel registry, pytest, npm ci, high-severity npm audit, production build, generated-data freshness, Node tests, Chromium installation and built-site Playwright all passed.
- **DONE_VERIFIED — GitHub Pages build [44498785224](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44498785224): SUCCESS.** Pinned Google Burmese WFST/OpenFst build, IPA symbol-table invariants, browser alphabet parity, static browser model export, upstream thrax_g2p parity, production build, Node tests, Chromium/Playwright and Pages artifact upload passed. Artifact github-pages: 57,959 bytes, SHA-256 38af2788bbb4ec9d051d95c29844c8e662f175e939515a393015614eb23ff261. Deploy job was SKIPPED for this PR event; no production deployment occurred.
- **DONE_VERIFIED — optional diagnostics [44498785171](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44498785171): SUCCESS** across Google WFST raw-output, Epitran comparator and CRF baseline. Artifacts: Google WFST 1,976 bytes (SHA-256 feead40a46cc3dab62ff391a8b7014e0d147acc9fd7ccf995397cb497a43b55b); CRF 12,370 bytes (SHA-256 27e3e88589a189eb0707a923cca98257cbc287d698690967ba649ff880ec248c); Epitran 1,701 bytes (SHA-256 e8ea344565058e74f968dd7107a62de7835c43ed8a9fdfbafba0c58ecd990aab). Diagnostic/raw-output only, no independent gold or accuracy evidence.

This closes CI for the documentation reconciliation HEAD only. Subsequent documentation commits require their own exact-head CI. PR #171 remains OPEN/DRAFT; no merge, release, force-push, branch deletion or production deployment.


## Exact-head CI closeout — 2026-11-19 (`3c1e74c457091b925e1fc15a9d997123e60f6773`)

All three configured PR workflows completed **SUCCESS on this exact HEAD**:
- **DONE_VERIFIED — PR Tests [44512786531](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44512786531): SUCCESS.** Python/package/wheel and corpus validation, pytest, npm install and high-severity audit, production build, generated-data freshness, Node tests, Chromium and built-site Playwright all passed.
- **DONE_VERIFIED — Pages artifact build [44512786476](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44512786476): SUCCESS.** Pinned Google Burmese WFST/OpenFst, IPA symbol-table invariants, browser alphabet parity, static model export, upstream `thrax_g2p` parity, production build, Node tests, Chromium/Playwright and artifact upload passed. Artifact `github-pages`: 57,959 bytes, SHA-256 `97eb5066cf78e002020225f4f22f55314872b2e63206cd29cd6576b50f81b526`. Deploy job was **SKIPPED** for the PR event; no production deployment occurred.
- **DONE_VERIFIED — optional diagnostics [44512786448](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44512786448): SUCCESS.** Google WFST raw-output (1,976 bytes; SHA-256 `1dab2ecfd879c0bb39d1e4e8fc01c1eabbbde1322c36d4529ed62d5fc7b35835`), CRF raw-output (12,370 bytes; SHA-256 `45621543ad79aa6feb109ae00029d1714b8bd510465a6e69f2c87f591ea3d4b4`) and Epitran raw-output (1,706 bytes; SHA-256 `e734ebed1963fc96a21b5754fd7e7b648e106d7f1e1b2b729b1bee4a62670678`) artifacts uploaded. These remain diagnostic-only; independently adjudicated Yangon IPA gold=0 and accuracy is unmeasured.

PR #171 remains OPEN/DRAFT/mergeable/unmerged. This exact-head closeout changes no runtime, source data, corpus, gold labels or benchmark methodology. Linguistic acceptance remains PARTIAL/BLOCKED: specialist convention approval, qualified annotators/adjudicator/curator, rights-cleared attested pilot items, private blind intake, full phonological coverage and manual accessibility QA remain unresolved. Readiness remains engineering/research prototype, not linguistically release-ready or WCAG-conformance-certified.


## Exact documentation-tip CI closeout — 2026-11-19 (`12f3ed423d97e1fe533425045105a12142fc66fd`)

All three configured workflows completed **SUCCESS on this exact HEAD**:
- **DONE_VERIFIED — required Tests [44518364893](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44518364893): SUCCESS.** Independent IPA gold corpus structure validation, editable Python install, wheel registry verification, pytest, `npm ci`, high-severity npm audit, production build, generated-data freshness, Node tests, Chromium installation and built-site Playwright all passed.
- **DONE_VERIFIED — Pages artifact build [44518364743](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44518364743): SUCCESS.** Pinned Google Burmese WFST/OpenFst, IPA symbol-table invariants, browser alphabet parity, static browser model export, upstream `thrax_g2p` parity, production build, Node tests, Chromium/Playwright and artifact upload passed. Artifact `github-pages`: 57,958 bytes; SHA-256 `4fc13f68bea2e175f412e3256638992a55c1c3237ec7b9960d94790436ce9b3a`. Deploy job was **SKIPPED** for the PR event; no production deployment occurred.
- **DONE_VERIFIED — optional diagnostics [44518364788](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44518364788): SUCCESS** across all three jobs (raw-output comparator, CRF baseline, Google WFST raw-output). Uploaded artifacts: comparator 1,700 bytes, SHA-256 `8645a3eb5e35204c487bd48f6d3a46540b3bfe11a86ab6aabb366ac23e9dace8`; CRF 12,370 bytes, SHA-256 `8730be5f8d8cc054627fd1c4ea0963481cd28db4011f1b3d103d0aced31c3271`; Google WFST 1,976 bytes, SHA-256 `5f95bfb8b5efc86dd19e75d0babd4ebff5a4be2fd794fd7f0e87fc612e839a82`. These remain diagnostic raw outputs only, not independent gold or accuracy evidence.

The run metadata identifies the exact same `head_sha` for all three workflows. The three documents in this section are now synchronized to this exact verified tip. PR #171 remains OPEN/DRAFT/mergeable/unmerged. No source/runtime, corpus, gold label, schema or generated artifact changed in this closeout. Independent adjudicated Yangon IPA gold=0; accuracy remains unmeasured. Specialist convention approval, qualified annotators/adjudicator/curator, item-level source rights and attested pilot items, blind-intake dry-run, full phonological coverage and manual accessibility QA remain unresolved. Readiness remains engineering/research prototype, not linguistically release-ready or WCAG-conformance-certified.


## Green (2002) primary-source verification — 2026-11-19

`docs/ipa-gold-collection-playbook.md` now records a direct check of Antony Dubach Green's October 2002 Rutgers Optimality Archive PDF. The review verified the paper's account of placeless coda /N/, preceding-vowel nasalization and approximate coronal/velar realization (the latter attributed by Green to Bennett & Lehman 1994); the /ʔ,N/ place-assimilation discussion and examples in (17); and Table (35)'s 50 major rhymes, whose nasal-rhyme columns list Low/High/Creaky but no Checked tone. The paper explicitly identifies its transcription as broad, nearly standard IPA and notes cross-author convention variation.

**Ledger:** source identification and central-claim verification = DONE_VERIFIED as a literature-audit step; complete manual transcription of all 50 table cells and independent specialist review = PARTIAL/TODO; conversion into runtime rules or gold labels = NOT AUTHORIZED. Table (35) is an inventory adapted from Thein Tun (1982), not a rights-cleared lexical item list. Green's examples are source leads, not automatically approved pilot items. /N/ must remain distinct from its context-dependent surface realization; no blanket [n]/[ŋ] mapping is justified.

No runtime, registry, corpus, schema, gold-label, or benchmark changes were made. Independent adjudicated Yangon IPA gold remains 0; accuracy remains unmeasured; expert recruitment, convention approval, item-level rights review and blind intake remain blocked. The engineering/research prototype is not linguistically release-ready.


## Green (2002) unresolved nasal-rhyme + Checked-tone input — 2026-11-19

A closer check of section 2.4 (printed pp. 12–13; PDF page 6) adds an important limit to the table (35) observation. Green says nasal-rhyme syllables do not occur with Checked tone, then explicitly considers a hypothetical input combining nasalization with the Checked tone's [+constricted glottis, −tense] feature bundle. He lists several possible outputs (including loss of the c.g. feature, change in tenseness, or deletion of nasalization) and states that there is no independent evidence to rank the relevant faithfulness constraints; the hypothetical output therefore remains unanswerable (PDF lines 234–243).

**Disposition:** record the absence of Checked in Green's nasal-rhyme inventory as a source-specific descriptive generalization only. Do not infer a repair, neutralization, deletion, or surface IPA for a hypothetical nasal+Checked combination; do not encode a runtime rule or gold label from this discussion. This uncertainty is explicit in the primary source, not merely a gap in the project's research. Specialist review and profile-matched evidence remain required.


## Exact-head four-workflow CI closeout — 2026-11-19 (`adef3fedb2e69afb9c66edc1f46c9ec3414329b7`)

All four configured workflows completed **SUCCESS on this exact integration HEAD**; each run's `head_sha` is `adef3fedb2e69afb9c66edc1f46c9ec3414329b7`:

- **DONE_VERIFIED — PR Tests [44590458324](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44590458324): SUCCESS.** Corpus structure validation, editable Python install, wheel registry verification, pytest, npm install/audit, production build, generated-data freshness, Node tests, Chromium installation and built-site Playwright all passed.
- **DONE_VERIFIED — Push Tests [44590449926](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44590449926): SUCCESS.** All configured Python/package/corpus, npm/build/data freshness, Node and browser test steps passed.
- **DONE_VERIFIED — Pages artifact build [44590458189](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44590458189): SUCCESS.** Pinned Google Burmese WFST/OpenFst build, IPA symbol-table invariants, browser input alphabet parity, static browser-model export, upstream `thrax_g2p` parity, production build, Node tests, Chromium/Playwright and Pages artifact upload passed. Artifact `github-pages`: 57,955 bytes; SHA-256 `f6b3d65f3b0d933e68715cd58e7088408e7628b829501483dff17e46f4a9098f`. Deploy job was **SKIPPED** for the PR event; no production deployment occurred.
- **DONE_VERIFIED — optional diagnostics [44590458182](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44590458182): SUCCESS** across Google WFST raw-output, CRF baseline and raw-output comparator jobs. Artifacts: Epitran 1,702 bytes (SHA-256 `1fcf373a6b54219515272f63086b8e3dc1cf32313ee843c01e2dd76827bb7790`); Google WFST 1,977 bytes (`ba72e256e766ff370a50e479ef50d69bbc7ea7f2c9a020fc2dbe2497b6436400`); CRF 12,370 bytes (`0158ab709c5d310ca8ee9c30a4ddb9bbaebdfca280e95949248e0679c83e59f5`). These remain raw-output diagnostics only, not independent gold or accuracy evidence.

The exact-head engineering CI gate is green. PR #171 remains OPEN/DRAFT/mergeable/unmerged, based on `fix/finals-registry-schema-2026-11-17`. This closeout changes no runtime, source data, corpus, gold labels, schema or benchmark methodology. Independent adjudicated Yangon IPA gold=0; accuracy remains unmeasured. Specialist convention approval, qualified annotators/adjudicator/curator, item-level source rights and attested pilot items, blind-intake dry-run, complete phonological coverage and manual accessibility QA remain unresolved. Readiness remains engineering/research prototype, not linguistically release-ready or WCAG-conformance-certified.


## Exact-head four-workflow CI closeout — 2026-11-19 (`a6288a9ed90fc432c054c0da37486d0d5596b6c7`)

All four configured workflows completed **SUCCESS on the exact same integration HEAD** `a6288a9ed90fc432c054c0da37486d0d5596b6c7`; GitHub run metadata confirms that exact `head_sha` for every run:

- **DONE_VERIFIED — PR Tests [44600685509](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44600685509): SUCCESS.** All 31 job steps passed, including independent IPA corpus-structure validation, editable Python install, wheel registry verification, pytest, npm ci, high-severity npm audit, production build, generated-web-data freshness, Node tests, Chromium installation and built-site Playwright.
- **DONE_VERIFIED — Push Tests [44600675346](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44600675346): SUCCESS.** All 31 job steps passed, including the same Python/package/corpus, npm/security, build/data freshness, Node and built-site browser gates.
- **DONE_VERIFIED — Pages artifact build [44600685884](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44600685884): SUCCESS.** Pinned Google Burmese WFST/OpenFst build, IPA symbol-table invariants, browser input-alphabet parity, static browser-model export, upstream `thrax_g2p` parity, production build, Node tests, Chromium/Playwright and Pages artifact upload all passed. Artifact `github-pages`: 57,952 bytes (artifact ID `14566699934`). The deploy job was **SKIPPED** because this was a pull-request event; no production deployment occurred.
- **DONE_VERIFIED — optional diagnostics [44600685511](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44600685511): SUCCESS** across CRF baseline, Google WFST raw-output and raw-output comparator jobs. Artifacts: Epitran 1,705 bytes; Google WFST 1,976 bytes; CRF 12,370 bytes. These are reproducibility/raw-output diagnostics only, not independent gold or accuracy evidence.

The exact-head engineering CI gate is green. PR #171 remains OPEN/DRAFT/mergeable/unmerged, based on `fix/finals-registry-schema-2026-11-17`. This closeout changes no runtime, source data, corpus, gold labels, schema or benchmark methodology. Independent adjudicated Yangon IPA gold remains 0; accuracy remains unmeasured. Specialist convention approval, qualified annotators/adjudicator/curator, item-level source rights and attested pilot items, blind-intake dry-run, complete phonological coverage and manual accessibility QA remain unresolved. Readiness remains engineering/research prototype, not linguistically release-ready or WCAG-conformance-certified.


## Reconciled IPA-first candidate — 2026-11-20

PR #171 has been retargeted to `main` and reconciled with merged PR #172 using a two-parent merge commit `9d39110ca5f7e30f6449e1975633f79f7421a429` (second parent `2544d3f8528c8ff8ac526843e3963a9fe337312e`). Exact-head PR tests, push tests, Pages artifact build and optional diagnostics all succeeded: 325 Python tests + 68 subtests, 74 Playwright tests, npm audit 0 vulnerabilities, pinned Google WFST/OpenFst and upstream Thrax parity. PR remains OPEN/DRAFT/mergeable, not merged. PRs #168/#169/#170 remain open and overlapping; no release/deployment occurred from the PR event. Independent adjudicated Yangon IPA gold=0, accuracy unmeasured; full phonological coverage, expert convention approval, source rights, independent annotation and manual accessibility remain unresolved.


## Architecture documentation reconciliation — 2026-11-20

The root `docs/ARCHITECTURE.md` on integration PR #171 now describes the registry-backed IPA-first pipeline actually implemented in that candidate. It distinguishes the Python and browser runtime modules, canonical CSV registries and generated JS artifacts, shared semantic fixtures, diagnostic-only external G2P candidates, separate MLCTS route, and the rule that only a complete profile/prosody-approved IPA result may become canonical Ukrainian output. The former pre-#171 mainline snapshot wording has been removed. Exact-head CI is pending for this documentation update.


## Final Burmese integration closeout — 2026-11-20

PR #171 is merged to main as `a7cd77c30ff039b594536f72219ccd2a497e7dfd`. Exact PR-head engineering CI and post-merge main Tests/Pages deployment/diagnostics all passed. The canonical CSV-backed IPA-first pipeline, Python/browser implementations, shared fixtures, separate MLCTS route, wheel verification, and architecture/handoff reconciliation are now on main. PRs #166–#170 were closed as superseded after comparison; branches were preserved. PR #129 remains open for its separate benchmark work. Linguistic release is still blocked by unapproved Burmese IPA convention, no independent annotators/adjudicator/curator, no private blind intake, no rights-cleared 30-item gold pilot, and incomplete tone/phonation/quantity/profile/coda coverage. Manual accessibility QA is tracked in Issue #173.


## Final mainline reconciliation — 2026-11-21 (supersedes earlier closeout checkpoints)

- Verified default branch `main` at `46c794a61fdb0d10b8329196a3b5178ad0d811ce` (commit #181). Exact-head GitHub Actions checks all completed successfully: Tests run [44833246725](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44833246725) and Pages build/deploy run [44833246844](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44833246844). The exact-head check-runs report `test`, `build`, and `deploy` as completed/success. This verifies the latest mainline engineering/build/deployment state; it does not establish phonetic accuracy or manual accessibility conformance.
- Repository-owned software, documentation, and original research-data licensing are DONE_VERIFIED: PolyForm Noncommercial 1.0.0 for original code; CC BY-NC 4.0 for original documentation and qualifying original project-authored research data. Third-party and mixed-source rights remain item-specific; unknown/conflicting rights do not authorize redistribution, and NC-only material remains excluded from the commercial/product gold export gate.
- Current open PR inventory: PR [#129](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/129) is the sole open PR found. It remains draft, unmerged, and `mergeable=false`; head `d0be0c316fe59f64f1b2f71e484c10d1356dbf3b` is stale/divergent from current main. Preserve it as historical research context; do not merge, rebase, or port its older files. The integrated stack already carries the accepted provider/benchmark functionality. No branch was deleted or rewritten.
- BUR-GOLD-PILOT-001 remains BLOCKED under Issue [#85](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/issues/85): independent adjudicated gold=0 and empirical accuracy unmeasured; versioned IPA convention approval, two qualified independent annotators, a separate adjudicator and curator, private blind intake, 30 attested lexeme groups, and per-item source-rights clearance are outstanding. No linguistic labels or rules were fabricated.
- BUR-MANUAL-A11Y-001 remains TODO under Issue [#173](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/issues/173): human keyboard, screen-reader/assistive-technology, 200%/400% zoom, reflow, contrast, touch-target and mobile evidence is still required. Automated browser checks are not a manual WCAG audit.
- Other bounded linguistic coverage gaps remain PARTIAL, including tone/phonation/quantity, medial/coda and profile-specific evidence. Existing source-rights and evidence registries remain authoritative; no blanket clearance or universal rule is inferred.
- Local checkout and local test execution were unavailable through this GitHub connector session. The statements above rely on exact-commit GitHub Actions check-run metadata, repository files, issue/PR state and branch metadata; no local test command is claimed.

Task ledger: engineering/build/deployment = DONE_VERIFIED; repository-owned code/docs/research-data license declarations = DONE_VERIFIED; third-party item-level rights = PARTIAL/BLOCKED where registered; gold pilot = BLOCKED (human/source-rights); manual accessibility = TODO (human QA); PR #129 = DEFERRED (stale historical draft). Overall status: deployed engineering/research prototype, not linguistically release-ready and not WCAG-conformance-certified.


## Human pilot operations and rights reconciliation — 2026-11-21

- Added [Burmese private blind-intake runbook](../../research/BURMESE-PRIVATE-BLIND-INTAKE-RUNBOOK-2026-11-21.md). It defines separated curator/A/B/C/reviewer duties, A-only and B-only intake, independent locks and SHA-256 manifests, post-lock adjudication, independent discrepancy audit, privacy controls and acceptance gates. This is an operational design only: no private channel was provisioned and no person was recruited.
- Added [Burmese third-party rights reconciliation](BURMESE-THIRD-PARTY-RIGHTS-RECONCILIATION-2026-11-21.md). It distinguishes OpenSLR SLR80 CC BY-SA 4.0 from a Hugging Face mirror's CC BY 4.0 metadata conflict; retains myG2P CC BY-NC-SA 4.0 restrictions; treats Wiktionary/MLC/Mya2Rom/Goruut as item- or derivative-level review cases. No new source item is cleared for gold.
- BUR-GOLD-PILOT-001 remains BLOCKED (Issue #85): approved convention, two qualified annotators, independent adjudicator, curator, private workspace, 30 attested and rights-cleared groups, and locked/adjudicated annotations remain outstanding. Gold=0; accuracy unmeasured.
- BUR-MANUAL-A11Y-001 remains TODO (Issue #173): no human keyboard, screen-reader, zoom/reflow or mobile evidence has been produced. CI is not a substitute.
- Third-party rights remain PARTIAL/BLOCKED; unknown/conflicting sources stay excluded. Do not describe this source-level reconciliation as legal clearance.
- Burmese PR #182 was merged after exact-head Tests and Pages build/deploy both succeeded. Merge commit: 86930db20a8a88f5c6d46ec0e9fe851a603e00aa. This does not close the linguistic or manual QA gates.

## 2026-12-17 — Burmese full evidence matrix continuation

- The source-scoped 37-row /15-dimension matrix, 23-row rime/prosody evidence ledger, Mooney (2021) and Ni (2025) bounded evidence notes are consolidated on a branch based directly on current main.
- Runtime remains unchanged and fail-closed: all research evidence rows are WITHHELD. No IPA, tone/phonation rule, Ukrainian mapping or accuracy score is inferred.
- MDC and VOA remain corpus candidates only with access, rights, provenance and annotation blockers. Independent adjudicated IPA gold remains 0.
- Acceptance for scientific completion remains PARTIAL/BLOCKED pending authorized speaker-linked audio and independent token annotation across medial × onset × rime × tone/phonation × prosody.


## Epitone source inspection update — 2026-12-17

- **DONE_VERIFIED — public source inspection only:** located [changelinglab/epitone](https://github.com/changelinglab/epitone), inspected main tree commit `5e424898ddebb3f59a666b7edfb593bc1060ecee`, Burmese modules, tests and MIT license. Exact module/test/license blob SHAs and source findings are recorded in `data/burmese/sources.csv`, `data/burmese/source_claims.csv` and the current G2P engine/licensing audit.
- The Burmese component is a rule-based grapheme heuristic, not a trained model. The Burmese data module cites only Wikipedia; no corpus or scholarly rule-data lineage is disclosed. Tone selection defaults to LOW and uses orthographic/coda heuristics. `BREATHY` is declared but never selected by the current `_determine_phonation()` function. Tests are software sanity checks, not independent pronunciation evaluation.
- **PARTIAL / BLOCKED for comparator validation:** PyPI sdist/wheel lack provenance attestations; direct sdist download failed, so artifact-to-Git identity is not verified. No package execution, independent gold comparison, profile matching or accuracy score was performed. Do not integrate or count as an independent consensus provider.
- Repository CI was not rerun by this source-only registry/documentation update. Existing PR #242 exact-head results apply only to the previous head; new exact-head CI is required before merge.


## Consolidated PR #241 merge closeout — 2026-12-17

Main now contains squash merge `c7ac705d2db2ad01db0d51e41a2cd07b512351f2` from PR #241. PR #242 was closed as superseded after all 20 of its changed paths were ported; its branch remains preserved. Source and claim registries contain 111 and 241 unique records; the 37 × 15 evidence matrix remains entirely `WITHHELD`, with 23 rime/prosody records. Exact-tree CI passed (410 Python + 68 subtests, 82 Chromium, npm audit 0 vulnerabilities, build and generated-data checks). The PR Pages build passed on the identical Git tree; the main-push Pages deployment was still running at handoff time. Optional Google/CRF/Epitran outputs are diagnostic only and provide no accuracy score because independent IPA gold remains 0. See the root master handoff and G2P audit for detailed hashes and remaining blockers.


## Final deployment and PR-state reconciliation — 2026-12-18

Main is 40f8a75ec2fb4e400f3946d94701c4ca0b42d719. Exact-main tests [50170646291](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50170646291) and Pages deployment [50170646234](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50170646234) are both SUCCESS; Pages build, deploy and deployed-site/runtime-assets smoke all passed. No PRs are open. Earlier statements in this file that PR #241 remains open or Pages deployment is pending are historical and superseded: PR #241 merged as c7ac705d2db2ad01db0d51e41a2cd07b512351f2; PR #242 closed as superseded after its changes were ported.

Branch comparison against current main found no missing numeric-spellout or medial implementation requiring a port: the current source tree already contains the CLDR numeric adapter and the source-traceable provisional YA/RA, HA and WA medial candidate paths. Divergent historical branches were preserved and not merged blindly.

Human acceptance remains outstanding: issue #173 manual accessibility review; issue #85 independent expert IPA pilot (explicitly deferred for the public-beta milestone). Gold=0; accuracy NOT_ASSESSED. Do not claim WCAG conformance or linguistic accuracy.


## Exact-main CI and production deployment closeout — 2026-12-18

**Verified commit:** `c9657886bc0921747d55815915f8d1695b0ccc06` (main).

- **DONE_VERIFIED — required tests:** [workflow 50174476234](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50174476234) completed SUCCESS on this exact commit. Job logs confirm 410 Python tests + 68 subtests passed; editable install and wheel build/registry verification passed; npm audit found 0 vulnerabilities; generated web data freshness passed; npm tests passed; 82 built-site Chromium/Playwright tests passed.
- **DONE_VERIFIED — Pages build and deployment:** [workflow 50174476128](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50174476128) completed SUCCESS on this exact commit. Pinned Google Burmese WFST/OpenFst build, IPA symbol-table invariants, browser input-alphabet parity, static browser model export, upstream `thrax_g2p` parity, npm build/tests, Chromium built-site tests, Pages artifact upload, deployment, and deployed-site/runtime-assets smoke test all passed.
- **No open PRs** at the latest repository inventory; no GitHub Release or tag was published.
- **Human accessibility remains TODO:** issue #173 remains open. Automated assertions do not constitute human screen-reader, physical mobile, full contrast sampling, or 200/400% zoom review. No WCAG conformance claim.
- **Linguistic research remains PARTIAL/DEFERRED/BLOCKED as registered:** Burmese evidence matrix 37 × 15, all rows WITHHELD; adjudicated IPA gold 0; accuracy NOT_ASSESSED. Issue #85 remains open; expert gold pilot deferred for public beta, required before expert-validated claims. No inference or synthetic labels added.
- **Readiness:** public beta engineering/deployment gates are DONE_VERIFIED on exact current main. Not linguistically release-ready or accuracy-validated.


## 2026-12-18 — Gruber & Feizollahi (2006) evidence registration and exact-main closeout

- **DONE_VERIFIED — bounded source registration:** PR [#243](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/pull/243) merged as `c76d10c995c8df412ce9ee05ac5d24a1346daa4c`, based on `cc679328511f1c66d1ec5aefdaa1aca81fa3b13f`. Added Gruber & Feizollahi (2006), *Pitch and voice quality in Burmese vowels* (ASA 151st Meeting; JASA 119(5), Part 2, p.3393; [DOI 10.1121/1.4786672](https://doi.org/10.1121/1.4786672)) as an abstract-only source.
- The abstract reports four speakers, 20 words spanning five vowel qualities × four source-described registers (high, low, creaky, killed), five repetitions, F0 sampling at vowel quartiles/peaks/valleys and H1-H2 spectral slope. It reports consistent register differences in pitch height/timing, but no significant spectral-slope difference. It does **not** identify dialect, lexical items, coda/medial contexts or token-level measurements.
- **Registry totals:** 112 unique source records / 242 unique claim records; 38 source-linked matrix rows across 15 dimensions; 24 rime/prosody evidence rows. Duplicate IDs = 0. All 38 matrix rows and all 24 rime/prosody rows retain `runtime_status=WITHHELD`. The new matrix row is `SOURCE_SCOPED_PARTIAL`; it is not a Yangon-specific rule, lexical IPA, four-way classifier, or resolution of the competing four-/eight-category analyses.
- **DONE_VERIFIED — exact-PR-head tests:** [50177367483](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50177367483) SUCCESS: 412 Python tests + 68 subtests, wheel build/registry verification, npm audit 0 vulnerabilities, production build, generated-data freshness, npm tests and 82 Chromium tests.
- **DONE_VERIFIED — exact-PR-head Pages build:** [50177367604](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50177367604) SUCCESS: pinned Google Burmese WFST/OpenFst build, IPA symbol-table invariants, browser input-alphabet parity, static model export, upstream Thrax parity, npm build/tests, 82 Chromium tests and Pages artifact upload. Deployment was correctly skipped for the PR event.
- **DONE_VERIFIED — exact-PR-head optional diagnostics:** [50177367492](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50177367492) SUCCESS. These are engine execution diagnostics, not pronunciation-accuracy scores.
- **DONE_VERIFIED — exact-main post-merge tests:** [50178324215](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50178324215) SUCCESS on `c76d10c995c8df412ce9ee05ac5d24a1346daa4c`: 412 Python + 68 subtests, wheel verification, npm audit 0 vulnerabilities, generated-data freshness, npm tests and 82 Chromium tests.
- **DONE_VERIFIED — exact-main Pages deployment:** [50178324268](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50178324268) SUCCESS on the same SHA: pinned Google WFST/OpenFst, IPA/browser symbol parity, Thrax parity, build, 82 browser tests, Pages deployment and deployed-site/runtime-assets smoke test. Optional diagnostics [50178324297](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50178324297) also SUCCESS.
- **Remaining acceptance gates unchanged:** issue #173 manual keyboard/screen-reader/zoom/contrast/mobile QA remains TODO/HUMAN; issue #85 expert IPA gold remains DEFERRED for beta, gold=0 and accuracy=NOT_ASSESSED. Full empirical medial × onset × rime × tone/phonation × prosody coverage remains PARTIAL/evidence-limited. SIGMORPHON organizer approval, G2P2 provenance/rights and a separately trained Burmese MekongPhon checkpoint with licensed data remain BLOCKED. Cross-Check remains an optional API, not a separately trained checkpoint or default CLI/browser path.
- **Readiness:** public-beta engineering and deployment are DONE_VERIFIED on exact main. The linguistic evidence inventory is more complete, but Burmese pronunciation accuracy remains unvalidated; no WCAG conformance or linguistically release-ready claim. No GitHub Release/tag was created. No local test commands are claimed; verification was performed by exact-head GitHub Actions.



## Final exact-main reconciliation — 2026-12-18 (PR #244)

Current `main`: `597a17d384b9e6fb44334192e0d0e4080f5af4b0`. PR [#244](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/pull/244) is merged. Exact-SHA tests [50247056523](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50247056523) and Pages build/deploy [50247056487](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50247056487) both completed SUCCESS; the latter includes the deployed-site/runtime-assets smoke test.

The canonical evidence inventory is 112 sources / 242 claims, 38 × 15 source-linked matrix rows and 24 rime/prosody records, with zero duplicate IDs. All 62 evidence rows remain `WITHHELD` for runtime use. The Gruber & Feizollahi (2006) addition is abstract-level, source-scoped partial evidence only. No runtime behavior changed in PR #244.

PR #240 and #243 are merged; PR #241 is merged and contains the consolidated #237–#239 research plus #242's ported paths; PR #242 is closed as superseded; PR #244 is merged. No PRs are open. Historical branches remain preserved.

Human/evidence gates: Issue #173 remains TODO for manual accessibility QA. Issue #85 remains DEFERRED/HUMAN-DEPENDENT; the gold files remain empty, gold=0 and accuracy NOT_ASSESSED. Full phonological cross-product remains PARTIAL. SIGMORPHON approval, G2P2 provenance/rights and a separately trained licensed Burmese MekongPhon checkpoint remain BLOCKED. Epitone remains an unintegrated, unscored heuristic candidate. No WCAG or pronunciation-accuracy claim is justified.

Readiness: verified public engineering beta / source-scoped research inventory; not linguistically validated and not accessibility-conformance certified.


## Exact mainline reconciliation — 2026-12-18 (PR #246)

- Starting main for this change: `f9794af36d710777e61a78461775a77f071003b5`. PR [#246](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/pull/246) merged the diagnostics-only Google WFST alignment display and browser assertion. Exact resulting main: [`16fe68e7a199379d6580aeb7cb15b2c41ea60365`](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/commit/16fe68e7a199379d6580aeb7cb15b2c41ea60365). The change exposes each record's Google alignment class (`SYLLABLE_ALIGNED`, `RUN_LEVEL_ONLY`, or `NOT_AVAILABLE`) in provider diagnostics; it does not alter IPA selection, confidence, Ukrainian adaptation, promotion, or linguistic claims.
- Exact-main Tests workflow [#50268188039](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50268188039): **SUCCESS**. Exact-main Pages build/deploy workflow [#50268188121](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50268188121): at the time of this record, the pinned Google Burmese WFST/OpenFst build was still in progress; no deployment success is claimed here.
- Open PRs: 0 at reconciliation. Historical branches are retained; no branch was deleted. The previously consolidated research PRs #237–#244 remain merged/superseded as recorded above.
- Engineering status: browser alignment diagnostic and its regression assertion are DONE_VERIFIED after merge and exact-main Tests success. Overall system remains a PUBLIC BETA / engineering-verified prototype, not a linguistically validated release.
- Linguistic gate: independent adjudicated IPA gold = 0; pronunciation accuracy = NOT_ASSESSED. The 38-row full phonological evidence matrix and 24 rime/prosody records remain WITHHELD for runtime use. No IPA values, tone/phonation rules, benchmark accuracy, or provider consensus were inferred from this UI change.
- Human/external gates remain open and cannot be satisfied by repository automation: Issue [#85](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/issues/85) requires an approved transcription convention, two independent annotators, adjudication/curation, blind intake and 30 rights-cleared attested lexeme groups; Issue [#173](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/issues/173) requires manual keyboard, assistive-technology, zoom/reflow, contrast, touch, reduced-motion and Unicode QA with remediation/retest. SIGMORPHON approval, exact G2P2 artifact/rights, and a licensed Burmese MekongPhon checkpoint remain BLOCKED on external evidence/permissions. Epitone remains an unintegrated, unscored heuristic candidate.
- Readiness: engineering beta is verified; research inventory is available; pronunciation accuracy and WCAG conformance are not established. No release/tag or project-license decision was made.


## Final exact-main verification — 2026-12-18 (PR #247)

**Starting main:** `16fe68e7a199379d6580aeb7cb15b2c41ea60365`.  
**Current verified main after PR #247:** `37c62159e745fbb8ed56cd63195addb8c06cf490`.

- **DONE_VERIFIED — canonical execution ledger:** PR [#247](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/pull/247) merged the exact-main reconciliation into all four canonical documents. No open PRs remain; historical branches were retained.
- **DONE_VERIFIED — exact-main test workflow:** [#50271701666](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50271701666) completed SUCCESS on `37c62159e745fbb8ed56cd63195addb8c06cf490`. IPA gold corpus structure validation, editable install, wheel IPA-registry verification, pytest, npm install/security audit, production build, generated-data drift check, npm tests, Chromium installation and built-site Playwright tests all passed.
- **DONE_VERIFIED — exact-main Pages deployment:** [#50271701825](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50271701825) completed SUCCESS on the same SHA. Pinned Google Burmese WFST/OpenFst build, IPA symbol-table invariants, browser input alphabet parity, static model export, upstream Thrax CLI parity, npm build/tests, Chromium tests, Pages artifact upload, deployment and deployed-site/runtime-assets smoke test all passed.
- **Open PRs:** 0. **Open human issues:** #85 (independent Burmese IPA gold pilot) and #173 (manual accessibility review).
- **Linguistic status unchanged:** independent adjudicated IPA gold = 0; pronunciation accuracy = NOT_ASSESSED; all 38 full phonological evidence rows and 24 rime/prosody rows remain WITHHELD for runtime use. No synthetic gold, inferred IPA, accuracy score or unsupported runtime rule was added.
- **Remaining human/external acceptance gates:** #85 requires an approved profile-specific transcription convention, two independent annotators, adjudication/curation, blind intake and 30 rights-cleared attested lexeme groups. #173 requires manual keyboard, screen-reader, zoom/reflow, contrast, touch-target, reduced-motion and Unicode QA, remediation and retest. SIGMORPHON approval, G2P2 artifact/rights verification, and a licensed Burmese MekongPhon checkpoint remain blocked on external evidence/permissions. Epitone remains an unintegrated, unscored heuristic candidate.
- **Readiness:** public engineering beta, CI and GitHub Pages deployment are DONE_VERIFIED. Research evidence inventory is available. The system is **not linguistically validated, not accuracy-scored, and not WCAG-conformance-certified**. No release/tag or project-license decision was made.

