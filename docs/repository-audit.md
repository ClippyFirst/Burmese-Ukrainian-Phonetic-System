## Current Burmese cross-check verification — 2026-12-17

- PR #241 branch `feat/mekongphon-crosscheck-confidence-gate-2026-12-17`; latest PR head `5efd4a5ca0ac3cbbbd0372846253f1a8fa2a5a6e` (documentation-only sync after code head `359cc2f1ea296d677e6b9609093d38dc0adbfa93`). PR remains open and mergeable; no reviews. No merge or production deployment.
- Burmese `CrossCheckEngine` accepts only `language="my"` and `verifier_language="my"`; it rejects `km/km`. The separate Khmer package accepts only `km/km`. Unresolved verifier candidates must carry typed IPA metadata (`notation=IPA`, supported IPA kind, COMPLETE/PARTIAL status); non-IPA metadata is rejected.
- Exact-head required CI [#50148870616 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50148870616): **392 Python tests +68 subtests**, wheel verification, npm audit (0 vulnerabilities), npm build, generated-data drift, npm tests and **82 Chromium tests**.
- Exact-head optional comparator workflow [#50148870594 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50148870594): Epitran raw-output SHA-256 `75a2a05457f17d800126373dc3e12913a6fb6381a17de10754f264e891bae612`; Google Thrax/OpenFst 6/6 structural-only outputs, 0 runtime errors, gold=0, accuracy=null, SHA-256 `d687d7a46a724406a51af4dda207cda163f6e496147356519e89485c74a7b688`; myG2P-derived CRF 100/100 outputs, 84/100 source-concordant, gold=0, accuracy=null, `NOT_SCORED_POSSIBLE_TRAINING_OVERLAP`.
- These are raw-output diagnostics, not accuracy results or a real-provider consensus run. Epitran and Google do not exactly agree on the six structural-only probes; this does not adjudicate which output is correct.
- Pages build [#50148870764 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50148870764); PR deploy job skipped. No production deployment.
- Python-only `make_consensus_backend` remains caller-configured and diagnostic: exact NFC-normalized IPA consensus from at least two distinct provider families, same-source aliases collapsed, internally conflicting families excluded, unresolved cases abstain with typed candidates/provenance. No default CLI/browser provider configuration and no separately trained Burmese checkpoint.
- SIGMORPHON 2022 training data remains BLOCKED pending organizer approval. The g2p2 0.3.0 `my` extra is a BLOCKED lead because the exact Myanmar artifact, per-language lineage and underlying data licenses are not verified; it is not counted as independent from Epitran.
- Source registry: **108 sources / 235 claims** (rows excluding headers). Independent adjudicated Burmese IPA gold remains 0; accuracy NOT_ASSESSED. This is engineering verification, not pronunciation validation or release readiness.

# Current Burmese cross-check verification — 2026-12-17

- PR #241 branch `feat/mekongphon-crosscheck-confidence-gate-2026-12-17`; latest tested PR head `f694c1622eb2e24d45a90f3bbe48b5bdabac0de5` (test-only commit after code head `359cc2f1ea296d677e6b9609093d38dc0adbfa93`). PR remains open and mergeable; no reviews. No merge or production deployment.
- Burmese `CrossCheckEngine` is now locked to `language="my"` and `verifier_language="my"`; it rejects `km/km` even when both codes match. The Khmer repository's adapter is separately locked to `km/km`. Unresolved verifier candidates must carry typed IPA metadata (`notation=IPA`, a supported IPA kind and COMPLETE/PARTIAL candidate status); non-IPA candidate metadata is rejected rather than passed through as IPA.
- Exact-head required CI [#50147572123 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50147572123): **392 Python tests +68 subtests**, wheel verification, npm audit (0 vulnerabilities), npm build, generated-data drift, npm tests and **82 Chromium tests**.
- Optional comparator workflow [#50147572200 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50147572200): Epitran raw-output report SHA-256 `1e94af67f098cf9cce482b8010dc43a3a7313f8524a7e6f2e153a12ce3a60fba`; Google Thrax/OpenFst 6/6 structural-only outputs, 0 runtime errors, gold=0, accuracy=null, report SHA-256 `a9c8c9d6ef61febb85b4495696db2216a8184ce303e54a22fc9dbb622ca8c6eb`; myG2P-derived CRF 100/100 outputs, 84/100 source-concordant, gold=0, accuracy=null, `NOT_SCORED_POSSIBLE_TRAINING_OVERLAP`.
- These are raw-output diagnostics, not accuracy results or a real-provider consensus run. Epitran and Google do not exactly agree on the six structural-only probes; this does not adjudicate which output is correct.
- Pages build [#50147572080 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50147572080); PR deploy job skipped. No production deployment.
- Python-only `make_consensus_backend` remains caller-configured and diagnostic: exact NFC-normalized IPA consensus from at least two distinct provider families, same-source aliases collapsed, internally conflicting families excluded, and unresolved cases abstain with typed candidates/provenance. No default CLI/browser provider configuration and no separately trained Burmese checkpoint.
- SIGMORPHON 2022 training data remains BLOCKED pending organizer approval. The g2p2 0.3.0 `my` extra is registered as a BLOCKED lead because the exact Myanmar artifact, per-language lineage and underlying data licenses are not verified; it is not counted as independent from Epitran.
- Source registry: **108 sources / 235 claims** (rows excluding headers). Independent adjudicated Burmese IPA gold remains 0; accuracy NOT_ASSESSED. This is engineering verification, not pronunciation validation or release readiness.

## Final Burmese cross-check verification — 2026-12-17 (supersedes earlier checkpoints)

- Branch: `feat/mekongphon-crosscheck-confidence-gate-2026-12-17`; PR [#241](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/pull/241), open and mergeable; latest PR head `08aa5759b955126a997d71615a1a5a8bcc945a7a` (documentation-only sync after code head `59280b0b42a5d63322741050664f0aa4bc9f2ce4`). No review comments or approvals. No merge or production deployment.
- Required CI on code head `59280b0b42a5d63322741050664f0aa4bc9f2ce4`: [workflow #50139075667 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50139075667): 388 Python tests +68 subtests; wheel verification; npm audit found 0 vulnerabilities; npm build; generated-data drift check; npm tests; 82 Chromium tests.
- Optional comparator workflow on code head `59280b0b42a5d63322741050664f0aa4bc9f2ce4`: [#50139075429 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50139075429). Epitran 1.35.3 raw-output report SHA-256 `adba251050b5075e0c5ad97552dc7431affe5adb5d73cf23ed8f51c88609bb68`; Google Thrax/OpenFst built from pinned source revision `a90601024f07ab7e96c911243324e0adeb16da96`, 6/6 structural-only outputs, 0 runtime errors, report SHA-256 `c2d63e112b6f26bb0d75053c944cb4d2f12e2be012792141911690131defccaa`; myG2P-derived CRF returned 100/100 outputs, 84/100 source-concordant strings, but gold=0, accuracy=null, `NOT_SCORED_POSSIBLE_TRAINING_OVERLAP`.
- Epitran and Google outputs do not exactly agree on any of the six structural probes after transport normalization. This is a diagnostic observation only; those probes are not lexical pronunciation gold and do not establish which engine is correct. No real-provider multi-engine consensus run has been scored.
- Pages build workflow on code head `59280b0b42a5d63322741050664f0aa4bc9f2ce4` [#50139075524 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50139075524) completed the build successfully; the deploy job was **skipped** because this is a pull request. Production deployment was not performed.
- The Python-only `make_consensus_backend` requires exact NFC-normalized IPA agreement from at least two distinct configured provider families. Same-source aliases count once; internally conflicting families are excluded; ties, disagreement or insufficient providers return `UNRESOLVED` with provenance. It is not a trained Burmese checkpoint, has no default provider configuration/CLI/browser wiring, and never overwrites canonical IPA or Ukrainian output.
- SIGMORPHON 2022 Burmese data remains registered as a candidate only: 800 train / 100 dev / 100 test inputs without reference IPA; 841 Shan transfer rows; 0 train/dev/test orthography overlap in inspected splits; CC BY-SA 3.0; Wiktionary/WikiPron-derived. Organizer approval is required before external-data use; no rows were copied and no model was trained.
- Independent adjudicated Burmese IPA gold remains 0. Accuracy is NOT_ASSESSED. This is engineering/API verification, not pronunciation validation or release readiness.

### Historical checkpoint — superseded by the exact-head verification above

- Final code SHA before this documentation-only update: 56e2aaa3ba2fbb7f0d371190a909be3318dab0ad.
- Exact-head tests workflow #50125653491 SUCCESS: 382 Python tests +68 subtests; wheel registry verification, npm build, generated-data drift, npm tests and Chromium browser tests (82) passed.
- Pages build/deploy workflow #50125653517 was still building the pinned Google Burmese WFST at checkpoint; this is a production build verification, not a MekongPhon model test.
- Burmese CrossCheckEngine is language-locked and confidence-gated. The Python-only `make_consensus_backend` returns a provisional IPA candidate only when at least two distinct configured provider families agree on exact NFC-normalized IPA; same-source aliases count once, internally conflicting families are excluded, and no unique consensus yields `UNRESOLVED` with provenance. This is not a trained Burmese checkpoint, has no default/CLI/browser wiring, and never overwrites canonical IPA/Ukrainian output.
- Independent adjudicated Burmese IPA gold remains 0. No pronunciation accuracy claim is made.

## 2026-12-17 — Burmese verifier attribution hardening

The generic second-pass adapter now requires explicit `verifier_id` and strict Burmese language matching. No Burmese model was relabelled. Tests #50125248649 passed on `f6f903da7af9164de983195d2c2ee2c7156e13e1` (382 Python tests +68 subtests; 82 browser tests). The actual MekongPhon model remains BLOCKED by missing independently licensed, Burmese-specific model evidence.

## 2026-12-17 — MekongPhon Cross-Check gate

Added a language-locked, primary-first cross-check wrapper and regression tests on `feat/mekongphon-crosscheck-confidence-gate-2026-12-17`. The actual Burmese MekongPhon provider is BLOCKED: no Burmese-specific checkpoint is present; the Khmer model is rejected. Existing diagnostic engines remain separate. Exact-head tests #50100143159 and Pages build/deploy #50100143151 passed on `256dd93951defeefdc471cfe0475c4c82212dd7b`.

# Repository reconstruction and audit — 2026-10-05

## Scope

This audit reconstructs the repository as it exists on the current main
history. The initial commit contained only a one-line README; the subsequent
research scaffold was built between 2026-10-02 and 2026-10-04.

## Classification

| Area | Classification | Finding | Action |
|---|---|---|---|
| README | CORE / DOCUMENTATION | Current project identity and scope | Revise only where implementation diverges |
| src/burmese_ukrainian/ | IMPLEMENTATION | Current code, but several modules are conservative scaffolds | Keep; harden contracts before adding features |
| data/burmese/ | RESEARCH EVIDENCE / SUPPORTING DATA | Source-derived inventories and comparative tables | Keep; establish authoritative roles |
| docs/ | DOCUMENTATION | Current methodology plus comparative audit | Keep; reconcile terminology |
| schemas/ | SUPPORTING DATA | Useful but previously inconsistent with runtime serialization | Corrected |
| tests/ | VALIDATION | Small regression suite; not a complete linguistic benchmark | Keep and expand |
| benchmark/ | VALIDATION | Structural seed cases only | Keep; do not call it a gold corpus |
| .github/workflows/ | ENGINEERING | CI definition exists | Keep; execution status must be verified separately |
| temporary/legacy directories | HISTORICAL / OBSOLETE | No such layer was found in the reconstructed history | No archive migration required |

## Key technical findings

1. The parser returned dataclass instances inside JSON-like dictionaries,
   while tests expected nested dictionaries.
2. The syllable schema required a top-level status that the runtime did not
   expose.
3. data/burmese/phonotactics.csv had a six-field data row against a
   five-column header.
4. src/burmese_ukrainian/ukrainian.py contained a hardcoded seed mapping
   despite the repository documenting the Ukrainian inventory as an external
   dependency.
5. The current IPA layer is explicitly partial and must not be described as a
   complete Burmese phonetic engine.
6. The practical mapping tables are currently proposal data, not a validated
   Ukrainian standard.

## Research-integrity findings

- Russian Burmese practical transcription has a strong bibliographic basis,
  including Epstein (1959) and the 1978 USSR instruction.
- Serbian and Bulgarian entries must remain methodological/research-gap
  records rather than being presented as established Burmese-specific systems.
- Project decisions such as /h/ → г and /ɯ/ → и remain analysis-dependent
  or proposal-level decisions and must not be upgraded to established facts.

## Audit policy

Potentially unique research evidence is preserved. No destructive deletion is
performed merely because a file is old, small, generated-looking, or awkwardly
named.

The repository currently contains no separate historical corpus that requires
archiving. If later history reveals a unique rejected analysis, it should be
moved to research/historical/ or research/decisions/ rather than deleted.


## External IPA and benchmark audit — 2026-10-24

- The malformed-parse guard and fail-closed benchmark gold-provenance gate are on main; an ADJUDICATED row without non-empty IPA, source_id or profile now stops scoring instead of silently changing the denominator.
- Epitran 1.35.3 ran successfully on 6 Burmese probes with 0 runtime errors in [run 40121355875](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40121355875). This verifies execution only. Epitran upstream explicitly flags Burmese support as limited due to orthographic ambiguity.
- Independent gold count is 0; accuracy is null. Inherent vowels, medials, coda/phonation and tone conventions still require a source-located, independently adjudicated corpus. External systems remain optional and disabled in production.
- Latest smoke artifact ZIP SHA-256: `28c05acec1658a4002dce200a059026a2b14395a5c5f0232b2a449f620e7e424`; durable report and registry are aligned to this run.


## Final dual-method and GitHub Pages audit — 2026-10-31

- PR #54 selects orthographic MLCTS (not MLCTS2) for the romanization route and adds the exact Myanmar sample regression: MLCTS mrui. versus MLCTS2 mjou.
- PR #54 adds a machine-readable onset crosswalk for all 35 source consonant/onset graphemes, with source locators, Ukrainian candidate/status and tests. This is not the full MLCTS syllable/rime inventory.
- PR #55 adds separate phonetic and romanization tabs. The phonetic tab remains IPA-first. The romanization tab shows MLCTS plus an explicit PARTIAL Ukrainian crosswalk state; it never falls back to IPA or phonetic Ukrainian output.
- PR #56 ports the necessary production asset fix from stale PR #48: both Mya2Rom browser assets are copied into Vite public output; Vite builds both index.html and system.html; Playwright tests the built preview.
- PR #48 was closed as superseded after the relevant changes were ported. PR #53 (visual styling only) remains open and untouched; its branch was not merged because it is separate from the functional method and Pages work.
- Main commit: fff943db823ae5ca0f4fed50b572cc75cb743f84.
- Main tests workflow [41231199684](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41231199684) passed: pytest 63 passed / 29 subtests passed; npm build; generated-data drift check; Node 3/3; Playwright 48 passed against production Vite preview.
- GitHub Pages deployment [41231199596](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41231199596) succeeded at https://clippyfirst.github.io/Burmese-Ukrainian-Phonetic-System-/ and deployed the main commit above.
- Remaining: MLCTS onset table is DONE_VERIFIED, but vowel/medial/coda/kinzi/asat/numeral/punctuation coverage is PARTIAL; the MLCTS → Ukrainian syllable adapter is TODO; phonetic coverage and independent lexical gold remain research-limited. The repository is a research prototype, not a validated production standard.

 
### Responsive layout merge — 2026-10-31

- PR #62 merged as `78f56512f59bbfa6fc881ccd35e34c4bf1fff7b1`; 36 CSS override lines added to `src/web/styles.css`.
- Exact-head CI [41234651088](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41234651088) passed pytest, Vite build, generated-data drift, Node tests, and Playwright against the built artifact.
- Existing IPA typography and method-switch styles were preserved. PR #53 remains open/unmerged because its branch is diverged and its older stylesheet snapshot was not safe to merge wholesale.
- Original MLC publication, complete MLCTS syllable inventory, MLCTS → Ukrainian syllable adapter, and adjudicated phonetic gold remain open. This is UI verification only; no new Pages deployment is claimed here.


### Primary-source boundary clarification — 2026-10-31

- Located the Library of Congress 2011 *Burmese Romanization Table*. It is explicitly an ALA-LC table, not the MLC/MLCTS source, so it must not be used to validate the project's MLCTS rows. Its medial, conjunct, final, tone-mark, punctuation, numeral and word-division conventions are a distinct system.
- The SIL catalogue endpoint referenced in secondary metadata returned HTTP 403; the original MLC publication remains unavailable. The 94-row Mya2Rom-derived rime inventory is still a vendor implementation inventory with parity tests, not primary-source verification.
- No MLCTS-to-Ukrainian candidate, IPA form, or source permission was added on the basis of this search.


### Browser output integrity regression — 2026-10-31

- PR #64 merged as `d0b7f6351a4151b974ec9ee379f81f7a06da9613`.
- Before the fix, unsupported Myanmar `ꩠ` was present in analysis/status but silently absent from the Ukrainian output (`ကာ ꩠ` rendered as `ка `). The browser output now shows `⟦ꩠ⟧`; unresolved and partially mapped units remain visible as source markers rather than being silently omitted.
- The contextual initial `/j/` + vowel rule now grades the combined Ukrainian target as one unit; `/juː/ → ю` remains covered by the existing browser test.
- Exact-head CI [41238825573](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41238825573) passed pytest 64 + 29 subtests, Node 4/4, Vite build, generated-data drift check, and Playwright 50/50. The full greeting sentence is reconstructed exactly from rendered source-unit rows.
- This verifies source preservation and output honesty, not full phonetic accuracy. Independent lexical IPA gold remains 0 verified entries; MLCTS → Ukrainian syllable adapter and original MLC primary source remain incomplete/blocked.
- Pages deployment [41238926334](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41238926334) completed successfully and deployed `d0b7f6351a4151b974ec9ee379f81f7a06da9613` at https://clippyfirst.github.io/Burmese-Ukrainian-Phonetic-System-/. Main verification [41238926148](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41238926148) passed.


### Diverged layout PR reconciliation — 2026-10-31

- Rechecked open PR #53 (`design/burmese-layout-20261030`) against current main `d0b7f6351a4151b974ec9ee379f81f7a06da9613`: branch is diverged, 5 commits ahead and 11 behind (merge base `272da3970c0e8791c5bc5406cc4289e2c841eeef`). Its only changed files are `index.html`, `system.html`, and a wholesale replacement of `src/web/styles.css`; it contains no engine fix or unique regression test.
- The required responsive behavior was already ported as focused overrides in PR #62 (`78f56512f59bbfa6fc881ccd35e34c4bf1fff7b1`) and verified. The older stylesheet replacement is not safe to merge wholesale because it would replace current IPA typography and method-switch styling.
- PR #53 remains open and untouched. No unique code or test from it was ported in this pass.

## Burmese full-sentence romanization and source-preservation fix — 2026-10-31

- PR #68 merged as \`9075b6e1f8384cc9ae71fe75f12a0b6cc699db15\`; exact-head workflow [41240518900](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41240518900) passed the full configured suite.
- PR #69 merged as \`b6ce024a26bef44c76744aa231b52de551c12c16\`; exact-head workflow [41241791556](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41241791556) passed Python tests, Vite build, generated-data drift, Node tests and Playwright: **52 passed**.
- Root cause: the browser app's Myanmar-script predicate classified U+1040–1049 numerals and U+104A–104B punctuation as romanizable script. Passing them to Mya2Rom caused source loss. The fix preserves those code points and romanizes only contiguous Myanmar text runs, preserving adjacent Latin text and separators.
- Browser regressions cover the four-stop greeting and mixed text with \`ABC\`, \`၁၂၃\`, Myanmar comma \`၊\` and sentence stop \`။\`, in phonetic and MLCTS modes. MLCTS period characters inside romanized forms are not confused with sentence punctuation.
- This verifies bounded source preservation only. It does not establish complete MLCTS coverage, MLC primary-source conformity, or an MLCTS-to-Ukrainian adapter. The 94-row rime table remains vendor-derived; original MLC source is BLOCKED/EVIDENCE_LIMITED; independent lexical IPA gold remains 0.
- PR #53 remains open/unmerged and was not changed. At the time of this checkpoint, a deployment after PR #69 was not yet verified. A later check confirmed Pages deployment [41242001050](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41242001050) succeeded with deployed HTML/runtime/vendor-asset smoke tests; see the cross-mode source-integrity checkpoint.


### Cross-mode Myanmar source-integrity fix — 2026-10-31

- PR #72 merged as `257db544ccb09bb9b51e5cfdf882b12f5b08b7a2`. It fixes adjacent unsupported Myanmar code points being swallowed by a valid phonetic segment and prevents the MLCTS route from silently dropping characters outside its supported inventory.
- The MLCTS allowlist is generated from canonical consonant, independent-vowel, dependent-sign, medial, asat and virama inventories plus explicitly supported vendor tone/special symbols. U+1040–1049 digits and U+104A–104B punctuation are preserved as non-romanized text; unsupported Myanmar code points and orphan signs remain visible as `⟦source⟧` markers.
- Exact-head CI [41243831142](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41243831142) and [41243825927](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41243825927) passed: pytest 64 + 29 subtests, Node, production build, generated-data reproducibility, and Playwright 53/53 against the built artifact.
- The earlier PR #69 deployment is verified: [41242001050](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41242001050) succeeded with deployed-site/runtime-asset smoke checks. PR #72 post-merge Quality [41244193538](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41244193538) passed pytest 64 + 29 subtests, Node tests, production build, generated-data check and Playwright 53/53. Pages deployment [41244193576](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41244193576) succeeded, including the deployed-site/runtime-asset smoke test; main commit `257db544ccb09bb9b51e5cfdf882b12f5b08b7a2` is live at https://clippyfirst.github.io/Burmese-Ukrainian-Phonetic-System-/.
- This is bounded source-preservation evidence, not full Unicode or MLCTS standard coverage. The original MLC publication remains BLOCKED/EVIDENCE_LIMITED, the 94-row vendor-derived rime inventory remains PARTIAL, MLCTS → Ukrainian remains TODO, and independent lexical IPA gold remains 0. PR #53 remains open and untouched.


### Python source-preservation regression — 2026-10-31

- PR #74 merged by squash as `6ec5c6a15af45fce5d993933c3c429d8e9a82c79`; it adds two Python parser regressions for unsupported Myanmar Extended-A adjacency and exact mixed-sentence reconstruction (Burmese, Latin, ASCII digits, Burmese digits and Myanmar punctuation).
- Exact PR-head CI [41244535813](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41244535813) passed pytest, production build, generated-data drift check, Node tests and Playwright against the built artifact.
- Post-merge exact-main tests [41245969998](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41245969998) and Pages deployment [41245969938](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41245969938) were queued at the time of this update; no post-merge success is claimed until their conclusions are inspected.
- This closes a bounded Python source-preservation test gap only. It does not add pronunciation evidence; independent lexical IPA gold remains 0, and MLCTS → Ukrainian remains TODO.


### Post-merge verification correction — 2026-10-31

- PR #74 exact-main tests [41245969998](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41245969998) and Pages deployment [41245969938](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41245969938) succeeded on `6ec5c6a15af45fce5d993933c3c429d8e9a82c79`, including the deployed-site/runtime smoke test.
- Documentation PR #75 merged as `48bb45cf2a5c6cc95057fecacdfbc6e852b760b1`; exact-head tests [41246079334](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41246079334) passed. Post-merge main tests [41246294703](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41246294703) and Pages [41246294821](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41246294821) were in progress when this note was prepared.


### Final main verification correction — 2026-10-31

- Main SHA `48bb45cf2a5c6cc95057fecacdfbc6e852b760b1` passed exact-main tests [41246294703](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41246294703) and Pages deployment [41246294821](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41246294821), including deployed-site/runtime smoke test. The prior in-progress status has been superseded.


## Whole-message adversarial regression — 2026-11-01

- Added PR [#77](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/77), merged as `7a85219f67082ca3d225a31d79429068719349c6`.
- New test `test_python_parser_preserves_multiline_mixed_script_adversarial_input` exercises a single message containing supported Burmese syllables on both sides of an unsupported Myanmar-script character, tab, Latin identifier, ASCII digits, CRLF, Myanmar digits and punctuation, U+200B, emoji and Arabic-script text.
- The contract checks exact reconstruction through both grapheme and syllable source records; the unsupported Khamti/Extended-C code point remains explicitly unsupported and valid neighboring Burmese syllables remain structurally established.
- Exact PR-head CI [41289738055](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41289738055) passed: pytest, production build, generated-web-data drift check, Node tests, Playwright install and built-browser tests.
- This is a source-integrity/structural probe, not an IPA gold row. Independent lexical IPA gold remains 0; phonological accuracy remains NOT MEASURED.


## Python/browser whole-message parity — 2026-11-01

- PR [#78](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/78) merged as `a137274d90579bde6aedefee4068942f93e9c00f`.
- Added a built-browser Playwright regression for the same difficult mixed message as the Python source-integrity test: Burmese syllables around unsupported Myanmar Extended-C, Latin identifier, tab, CRLF, Myanmar digits and punctuation, U+200B, emoji and Arabic script.
- The browser test checks that the textarea preserves its content under the platform's standard CRLF→LF value canonicalization, that rendered syllable source records reconstruct that browser-normalized input, and that unsupported Myanmar material remains visible with aggregate UNSUPPORTED status while foreign text and digits remain visible.
- Exact PR-head workflow [41290257958](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41290257958) passed pytest, production build, generated-web-data drift, Node tests, Playwright installation and all built-browser tests.
- Together with PR #77, this establishes Python and browser whole-message source-integrity coverage. It still does not establish independent IPA gold or phonological accuracy.


## Current-head reconciliation — 2026-11-01

- Audit baseline: `4ddb9d3f10427275ce75c7ae73270468d3721106`; exact-main CI: tests 41326473323; Pages 41326473352; latest check completed successfully.
- The canonical gold TSV currently has a header only. Independent adjudicated IPA gold = 0; accuracy is not measured and must remain null.
- Current language-specific unresolved tasks and acceptance criteria are recorded in [LINGUISTIC-COMPLETION-REGISTER-2026-11-01.md](audits/current/LINGUISTIC-COMPLETION-REGISTER-2026-11-01.md). This register does not replace historical audit evidence.
- CI success is limited to configured engineering checks. It does not establish expert phonetic correctness, production readiness, manual accessibility QA or rights to redistribute third-party assets.


## Independent IPA gold corpus audit — 2026-11-01

The repository now has a standard-library JSONL validator, five versioned JSON Schemas, a source-license registry, independent annotation/adjudication records, deterministic split manifests, a typed IPA export into the existing benchmark and a tag/manual gold release gate. The corpus files remain empty and `gold.tsv` remains header-only. This is infrastructure completion, not scientific completion: independent expert gold=0, accuracy=null, and production readiness remains blocked.

Blind annotation cannot be guaranteed in a public Git repository. Two submissions must be collected separately in a controlled channel and merged only after both are locked. Every future source still requires a human-verified license/permission locator; a registry entry is not itself a grant of rights.


## 2026-11-01 closeout

The independent IPA gold-corpus implementation and Burmese evidence matrix are in [PR #84](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/pull/84). PR CI passed 121 Python tests + 31 subtests, four generated-data/web tests, 54 built-browser tests, production build and generated-data drift checks; optional Epitran diagnostic passed. The LREC 2020 speech/segmentation corpora are not public domain and were not imported. Independent gold remains 0. Main was not changed. Legacy PR #53 remains untouched.


## MLCTS romanization implementation audit — mainline 2026-11-12

The orthographic route is integrated for the inventoried source data: Burmese source clusters → MLCTS romanization → separate Ukrainian orthographic adapter. The 35-row onset and 94-row vendor-derived rime tables have Ukrainian candidates. PR #141 integrated the runtime and PR #142 records its mainline verification. Current `main` is `718dc4b2c1424651b32bc63b0202f5d08a067bc7`; tests [43228612973](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43228612973) and Pages [43228612998](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/43228612998) passed.

Acceptance remains PARTIAL: the 94-row rime inventory is derived from vendored Mya2Rom and has not been independently verified against the original Myanmar Language Commission publication. Unsupported legal structures remain visibly withheld rather than guessed. Vendor attribution and CC-BY-SA-4.0 notice remain in place; component-level provenance/licensing review remains open. MLCTS is orthographic, not IPA. Draft G2P PR #129 remains open and untouched. Independent expert-adjudicated IPA gold remains 0; accuracy remains null.


## Burmese MLCTS / MLCTS2 source-scope correction — 2026-11-12

Review of the vendored Mya2Rom README reveals a critical profile distinction: `mlcts` is described as the MLC-created orthographic transcription system, while `mlcts2` is the more phonetic modification used by the MLC for its Myanmar-English Dictionary and by SEAlang. The project's runtime explicitly requests `mlcts`, so the dictionary cannot be used as direct verification of the current rime inventory without reconciling those profiles. The 1993 MLC *Myanmar-English Dictionary* is bibliographically located; accessible SHACHI metadata states the source material is copyright 1993 MLC / 1996 Dunwoody Press. The primary tables and permission to reproduce/derive them remain unavailable. Source registry now records both the MLC dictionary locator (`MLC1993DICT_BIB`) and Mya2Rom 0.4.4 README/software (`MYA2ROM044`). Mya2Rom's own README also lists stacked-letter, asat, sandhi, alternate-pronunciation and Pali/Sanskrit limitations. No runtime or mapping change was made. `MYA-ROM-MATRIX-001` remains PARTIAL; all 94 vendor-derived rime rows remain EVIDENCE_LIMITED. Sources: https://github.com/myanmaropenwordnet/mya2rom; https://shachi.org/resources/3949.


## MLCTS/MLCTS2 profile reconciliation closeout — 2026-11-12

PR #144 merged as `690266b72979df2758e89992e635b2e39ad95196`. Source registry now records `MLC1993DICT_BIB` and `MYA2ROM044`; matrix, audit and handoff clarify that the application requests Mya2Rom `mlcts`, not `mlcts2`. Mya2Rom describes `mlcts` as orthographic MLC transcription and `mlcts2` as a more phonetic variant used by the MLC dictionary/SEAlang. The MLC 1993 dictionary is bibliographically located, but accessible metadata records source copyright; original table access and reuse permission remain unresolved. Exact PR-head tests [43276549749] and optional diagnostics [43276549453] passed. Mainline tests [43276744574], Pages/deployed-site smoke [43276744563], and optional diagnostics [43276745850] passed. No runtime, romanization output, or candidate mapping changed. The 94 rime inventory remains vendor-derived/EVIDENCE_LIMITED and `MYA-ROM-MATRIX-001` remains PARTIAL.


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

## Adversarial IPA-output follow-up — 2026-12-14

- Starting `main`: `4087fd2a56c5ecff379e2e2e57d34e37694754c1`. Dedicated branch: `fix/burmese-best-effort-default-20261214`; draft PR [#208](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/pull/208). Exact code/test head: `e9bd683a83b19b4407c09877fae4a04a78ee7e04`.
- The observed word-final `???` markers are the engine's explicit uncertainty boundary: the segmental candidate can be present while tone, phonation, quantity or the requested profile remains unestablished. They must not be stripped or re-labelled as IPA phones.
- Usability correction: the default browser view now selects Super-soft / exploratory and exposes all available local candidates, including Google WFST diagnostics, alongside project/Epitran candidates. Candidate adaptations remain `PROVISIONAL`; no external candidate is promoted to canonical IPA and no source-language phonological rule was added.
- Evidence review: the existing Burmese research workpack did not yield additional orthography–IPA lexical pairs with exact item/page locators suitable for adding new tier-B entries. The current medials, conjuncts, kinzi, coda and prosody blockers therefore remain explicit.
- Exact-head tests [49298623516 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49298623516): 335 Python tests + 68 subtests and 80 browser tests passed; wheel build/install, canonical IPA registry verification, npm build, generated-data check and built-browser smoke passed. Pages deployment run [49298623346](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49298623346) was still in progress at this documentation checkpoint.
- Status: default candidate visibility DONE_VERIFIED; broad Burmese segmental/prosodic coverage PARTIAL / evidence-limited. Do not remove uncertainty markers or synthesize unreferenced pronunciations.


## Final merge verification — 2026-12-14

- Default exploratory candidate view merged by PR [#208](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/pull/208); code merge commit: `535a933fa5c5a30c5d89b2576d7874ba4898860f`.
- Post-merge tests [49301369112](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49301369112) passed: 335 Python tests + 68 subtests, 56 Node tests and 80 Chromium tests.
- Post-merge GitHub Pages deployment [49301369153](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49301369153) succeeded.
- Final status: exploratory candidate visibility DONE_VERIFIED. The `???` marker remains an explicit uncertainty boundary for incomplete prosody; medials, kinzi, codas and tone coverage remain PARTIAL / evidence-limited. No unreferenced pronunciation rules were added.


## Live main reconciliation — 2026-12-14 20:31 UTC+2

- Verified default branch \`main\` at \`749b79d360ef9f7e19b1cb18a0b778751655414a\`. Exact push workflows: tests [49304126545](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49304126545) and Pages deployment [49304126603](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49304126603) both completed successfully. No local tests are claimed in this connector-only pass.
- PR [#129](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/pull/129) closed unmerged as superseded after current-main reconciliation. Main already contains the Google WFST raw-output harness/tests, optional Epitran benchmark workflow, external renderer registry, hybrid provider implementation and evidence-gated diagnostic behavior. The historical branch is preserved; no wholesale merge or branch deletion.
- The 14 December exploratory-default branch is not needed: current main already selects \`exploratory\` by default and tests the provisional provider display. The stress-diagnosis branch duplicates the diagnosis now present in main. Both branches are preserved untouched.
- Canonical full IPA remains withheld for medial, stacked-consonant, kinzi, coda and tone/prosody contexts without Yangon-profile source-located evidence. Undermind's completed review did not identify a complete medial realization inventory or exact-locator lexical IPA pairs; no new rule or gold row is justified. \`???\` remains a correct unresolved marker. Independent Yangon-profile adjudicated IPA gold remains 0.
- \`main\` branch protection was reported disabled by GitHub; no repository settings were changed. Preserve this as a release-control risk.


## Current repository and phonology audit reconciliation — 2026-12-16

- Current `main`: `d835fbed8bf06107ad0ade7c63f11c813730d59b`; exact-main tests [49837480754 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49837480754) and Pages [49837480813 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49837480813). Documentation PR [#235](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/pull/235) exact-head tests [49892691257 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49892691257) and Pages [49892691089 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/49892691089). PR tests: 371 passed + 68 subtests; browser: 82 passed.
- Integrated bounded evidence: Green (1995) 50 ordered major-syllable rhymes; Repetti-Ludlow (2023) four medial-HA target forms and narrow nine-speaker production environment; Duan & Zhu (2025) source-scope correction. Sentence-level phonation evidence remains source-scoped and is not generalized to every lexeme or prosodic position.
- `BUR-MEDIAL-PROSODY-001`: PARTIAL — full medial × onset × rime × tone/phonation/prosody cross-product and connected-speech implementation remain incomplete. `BUR-TONE-ANALYSIS-001`: PARTIAL / unresolved — preserve Green's four-category tradition and Duan & Zhu's eight yin/yang proposal as separate analyses. 
- Remaining acceptance: licensed lexical onset/rime crosswalks; coda and positional conditioning; multi-speaker and token-level tone/phonation evidence; connected-speech prosody; negative/held-out tests; qualified adjudication. No project IPA/Ukrainian values are inferred for unsupported cells. No open PRs were present before this documentation continuation.

## 2026-12-17 — Burmese MekongPhon hybrid consensus and G2P data candidate

- Engineering prototype: a language-locked primary-first verifier can call `make_consensus_backend`. It returns a provisional IPA candidate only after exact normalized agreement from at least two distinct provider families; same-source aliases are collapsed; unresolved cases retain candidates and abstain. No canonical promotion.
- No Burmese-specific trained MekongPhon checkpoint exists. The hybrid is a caller-configured diagnostic API, not an end-user CLI/default runtime path.
- SIGMORPHON 2022 Burmese data candidate registered with immutable source commit, exact split counts and CC BY-SA 3.0 terms. It is Wiktionary/WikiPron-derived, not independent IPA gold. External data use requires organizer discussion/approval; no model training or data redistribution occurred.
- Independent adjudicated Burmese IPA gold remains 0; phonological cross-product remains PARTIAL; accuracy is NOT_ASSESSED.

## 2026-12-17 — Burmese hybrid consensus implementation and SIGMORPHON candidate

- Python-only consensus API is implemented and tested: distinct provider-family exact IPA consensus, aliases collapsed, conflicting aliases within one family excluded, and UNRESOLVED abstention with provenance. Canonical primary IPA/Ukrainian outputs remain unchanged.
- The browser runtime and default CLI are unchanged; no default providers are configured. This is not a trained Burmese model or validated pronunciation system.
- SIGMORPHON 2022 data candidate registered with pinned commit and exact split audit. License CC BY-SA 3.0; data is Wiktionary/WikiPron-derived; organizer approval is required before use. No training/data redistribution performed.
- Exact-head CI [50137950352 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50137950352): 388 Python +68 subtests, 0 high-severity npm vulnerabilities, wheel/build/generated-data/Node/browser checks passed; Chromium 82 passed. No IPA accuracy score; independent gold 0.

### Optional Burmese comparator diagnostics — 2026-12-17

- Workflow [50137963942 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50137963942), run against code head `eb6ebcf0b04457f5db9fc06c801e9ed5a041bf87`:
  - Pinned Google Burmese Thrax/OpenFst build and symbol checks passed; 6/6 structural-only probes produced outputs, 0 runtime errors, independent gold 0, accuracy null. Report SHA-256: `2a09bb178b397a673ddb05215dfc15e70c1f195bea2c53a7794b58a949d0e556`.
  - myG2P CRF raw diagnostic returned 100/100 predictions; 84/100 source-concordant; gold 0; accuracy null; status `NOT_SCORED_POSSIBLE_TRAINING_OVERLAP`.
  - Epitran raw-output capture job passed; report SHA-256: `6fc774312b5bd28ae2bd5393d76e271ab045e4941e4e82e53d93e3454079e165`; no gold/accuracy score.
- These are per-engine execution diagnostics, not a real-provider consensus run and not a pronunciation benchmark. The consensus tests use controlled provider fixtures; no default provider configuration or CLI path is enabled.

### Final required CI — documentation-sync parent head

- Required workflow [50138620075 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50138620075) on parent head `ab1d0bd0638f033a33038a620bbb95f4e502b962`: 388 Python tests +68 subtests; wheel registry verification; npm audit 0 vulnerabilities; npm build; generated-data drift check; npm tests; 82 built Chromium tests.
- This is engineering verification only. Independent adjudicated Burmese IPA gold remains 0; accuracy NOT_ASSESSED.


### Remaining status

- Burmese hybrid API: DONE_VERIFIED as an engineering contract only; live real-provider consensus/default CLI wiring remains PARTIAL.
- SIGMORPHON data use/training: BLOCKED pending organizer approval; no data copied and no model trained.
- Independent Burmese IPA gold: 0; no accuracy claim; full phonological cross-product remains PARTIAL.

## 2026-12-17 — g2p2 Myanmar candidate lead (BLOCKED; not integrated)

- PyPI `g2p2 0.3.0` advertises a `my` optional extra and says model blobs are built from WikiPron/Epitran/LLM data. The package claims MIT OR Apache-2.0 and its PyPI publish attestation points to GitHub source commit `8482e8535e2ae2cf3f6f93fa010a8917bca78cc6`.
- The related `g2p2-group-sea 0.3.0` wheel (SHA-256 `c557aa620f97b527b0b3693956940ee5dedd28f4d5c908bb1008df827f679d7b`) and `g2p2-models 0.3.0` wheel (SHA-256 `198ffc680d0757f8e43338ed36d25e5a8cc119aaa5b53dad5051cf14611ec958`) claim MIT OR Apache-2.0, but PyPI reports no provenance for the SEA model-group wheel.
- The reviewed package metadata does not establish the exact Myanmar model asset, per-language training lineage, underlying dataset licenses, model revision or pronunciation profile. Because the package names Epitran among its source families, independence from the existing Epitran comparator is also not established.
- **BLOCKED:** do not count it as an independent vote or integrate it until the exact `my` asset, source lineage, data licenses and immutable artifact revision are verified. It was not downloaded, executed, redistributed or vendored. This is a research lead, not an evaluated model.
- Sources: https://pypi.org/project/g2p2/0.3.0/ ; https://pypi.org/project/g2p2-group-sea/0.3.0/ ; https://pypi.org/project/g2p2-models/0.3.0/ .
