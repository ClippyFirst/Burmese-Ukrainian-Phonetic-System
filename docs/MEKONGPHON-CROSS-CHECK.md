## Current Burmese cross-check verification — 2026-12-17

- PR #241 branch `feat/mekongphon-crosscheck-confidence-gate-2026-12-17`; latest PR head `5efd4a5ca0ac3cbbbd0372846253f1a8fa2a5a6e` (documentation-only sync after code head `359cc2f1ea296d677e6b9609093d38dc0adbfa93`). PR remains open and mergeable; no reviews. No merge or production deployment.
- Burmese `CrossCheckEngine` accepts only `language="my"` and `verifier_language="my"`; it rejects `km/km`. The separate Khmer package accepts only `km/km`. Unresolved verifier candidates must carry typed IPA metadata (`notation=IPA`, supported IPA kind, COMPLETE/PARTIAL status); non-IPA metadata is rejected.
- Exact-head required CI [#50148870616 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50148870616): **392 Python tests +68 subtests**, wheel verification, npm audit (0 vulnerabilities), npm build, generated-data drift, npm tests and **82 Chromium tests**.
- Exact-head optional comparator workflow [#50148870594 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50148870594): Epitran raw-output SHA-256 `75a2a05457f17d800126373dc3e12913a6fb6381a17de10754f264e891bae612`; Google Thrax/OpenFst 6/6 structural-only outputs, 0 runtime errors, gold=0, accuracy=null, SHA-256 `d687d7a46a724406a51af4dda207cda163f6e496147356519e89485c74a7b688`; myG2P-derived CRF 100/100 outputs, 84/100 source-concordant, gold=0, accuracy=null, `NOT_SCORED_POSSIBLE_TRAINING_OVERLAP`.
- These are raw-output diagnostics, not accuracy results or a real-provider consensus run. Epitran and Google do not exactly agree on the six structural-only probes; this does not adjudicate which output is correct.
- Pages build [#50148870764 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50148870764); PR deploy job skipped. No production deployment.
- Python-only `make_consensus_backend` remains caller-configured and diagnostic: exact NFC-normalized IPA consensus from at least two distinct provider families, same-source aliases collapsed, internally conflicting families excluded, unresolved cases abstain with typed candidates/provenance. No default CLI/browser provider configuration and no separately trained Burmese checkpoint.
- SIGMORPHON 2022 training data remains BLOCKED pending organizer approval. The g2p2 0.3.0 `my` extra is a BLOCKED lead because the exact Myanmar artifact, per-language lineage and underlying data licenses are not verified; it is not counted as independent from Epitran.
- Source registry: **111 sources / 241 claims** (rows excluding headers). Independent adjudicated Burmese IPA gold remains 0; accuracy NOT_ASSESSED. This is engineering verification, not pronunciation validation or release readiness.

# Current Burmese cross-check verification — 2026-12-17

- PR #241 branch `feat/mekongphon-crosscheck-confidence-gate-2026-12-17`; latest tested PR head `f694c1622eb2e24d45a90f3bbe48b5bdabac0de5` (test-only commit after code head `359cc2f1ea296d677e6b9609093d38dc0adbfa93`). PR remains open and mergeable; no reviews. No merge or production deployment.
- Burmese `CrossCheckEngine` is now locked to `language="my"` and `verifier_language="my"`; it rejects `km/km` even when both codes match. The Khmer repository's adapter is separately locked to `km/km`. Unresolved verifier candidates must carry typed IPA metadata (`notation=IPA`, a supported IPA kind and COMPLETE/PARTIAL candidate status); non-IPA candidate metadata is rejected rather than passed through as IPA.
- Exact-head required CI [#50147572123 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50147572123): **392 Python tests +68 subtests**, wheel verification, npm audit (0 vulnerabilities), npm build, generated-data drift, npm tests and **82 Chromium tests**.
- Optional comparator workflow [#50147572200 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50147572200): Epitran raw-output report SHA-256 `1e94af67f098cf9cce482b8010dc43a3a7313f8524a7e6f2e153a12ce3a60fba`; Google Thrax/OpenFst 6/6 structural-only outputs, 0 runtime errors, gold=0, accuracy=null, report SHA-256 `a9c8c9d6ef61febb85b4495696db2216a8184ce303e54a22fc9dbb622ca8c6eb`; myG2P-derived CRF 100/100 outputs, 84/100 source-concordant, gold=0, accuracy=null, `NOT_SCORED_POSSIBLE_TRAINING_OVERLAP`.
- These are raw-output diagnostics, not accuracy results or a real-provider consensus run. Epitran and Google do not exactly agree on the six structural-only probes; this does not adjudicate which output is correct.
- Pages build [#50147572080 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50147572080); PR deploy job skipped. No production deployment.
- Python-only `make_consensus_backend` remains caller-configured and diagnostic: exact NFC-normalized IPA consensus from at least two distinct provider families, same-source aliases collapsed, internally conflicting families excluded, and unresolved cases abstain with typed candidates/provenance. No default CLI/browser provider configuration and no separately trained Burmese checkpoint.
- SIGMORPHON 2022 training data remains BLOCKED pending organizer approval. The g2p2 0.3.0 `my` extra is registered as a BLOCKED lead because the exact Myanmar artifact, per-language lineage and underlying data licenses are not verified; it is not counted as independent from Epitran.
- Source registry: **111 sources / 241 claims** (rows excluding headers). Independent adjudicated Burmese IPA gold remains 0; accuracy NOT_ASSESSED. This is engineering verification, not pronunciation validation or release readiness.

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
- Burmese CrossCheckEngine requires an explicit verifier identity and language my. A programmatic composite provider, `make_consensus_backend`, now combines configured Burmese comparators and emits a provisional IPA candidate only when at least two distinct engine families agree on the exact NFC-normalized string. Same-family aliases such as myG2P dictionary and CRF count once; disagreement or insufficient providers returns `UNRESOLVED` with candidate provenance. Canonical IPA/Ukrainian fields remain unchanged.
- Independent adjudicated Burmese IPA gold remains 0. No pronunciation accuracy claim is made.

# MekongPhon Cross-Check gate — Burmese status

The Burmese repository now defines the same confidence-gated second-pass contract as Khmer: run the Burmese primary engine first; invoke a second provider only when the primary result is explicitly incomplete, uncertain, unsupported, or C/D tier. The second result is retained as a provisional typed IPA diagnostic with provenance and cannot overwrite canonical fields.

The gate deliberately requires `language="my"`, `verifier_language="my"` and an explicit `verifier_id`; this prevents an injected Google WFST, myG2P, Epitran or other comparator from being silently relabelled as MekongPhon. The existing Khmer checkpoint `byumatrixlab/khmer-ipa` is not a Burmese model and is rejected for this adapter. No independently validated Burmese MekongPhon checkpoint or model artifact is present in this repository, and the current Burmese model/data evidence does not justify claiming one. A conservative composite second-opinion provider is now implemented as `burmese-mekongphon-hybrid-v1`; it is an orchestration layer over explicitly configured existing engines, not a Burmese-trained checkpoint. Exact-string consensus is diagnostic corroboration only: no profile equivalence, phonological completeness or accuracy inference is made. A separately trained Burmese-specific model remains BLOCKED.

A separately trained Burmese model can be connected once its immutable revision, license, language/profile scope, typed IPA output and independent evaluation are recorded. The current composite is a programmatic API only: callers must supply provider functions and any required model/FST paths; there is no default provider configuration or CLI command. Exact-head engineering verification passed on `256dd93951defeefdc471cfe0475c4c82212dd7b`: tests #50100143159 and Pages build/deploy #50100143151 both SUCCESS. This verifies the wrapper/build only, not a Burmese MekongPhon model. Independent adjudicated Burmese IPA gold remains 0; accuracy is not assessed.

### External Burmese G2P candidate review (2026-12-17)

Reviewed [`kyaw-yethu/burmese-G2P`](https://github.com/kyaw-yethu/burmese-G2P). Its `ver2` CRF model emits IPA, but the repository declares **CC BY-NC-SA 4.0** and explicitly states that the model is trained on `myg2p.ver2.0.txt`; the upstream [`ye-kyaw-thu/myG2P`](https://github.com/ye-kyaw-thu/myG2P) dictionary has the same non-commercial/share-alike license and is the underlying pronunciation resource. This is therefore not an independent lexical evidence source, and redistribution/integration into this repository is not approved by the current evidence/license gate. Do not vendor its checkpoint or code. Do not vendor this myG2P-derived checkpoint or treat it as an independent lexical source. A second candidate, SIGMORPHON 2022 Burmese target data, is now registered below; its CC BY-SA 3.0 terms are distinct from myG2P, but its README requires discussion with organizers before external-data use. No training or redistribution is performed pending that approval. Source evidence: project README and upstream myG2P license/README (reviewed 2026-12-17).

### Burmese hybrid consensus implementation — 2026-12-17

- Added `make_consensus_backend` to `burmese_ukrainian.hybrid`, exported from the package API. It wraps the existing provider collector and requires at least two distinct engine families to agree on exact NFC-normalized IPA.
- Provider-family aliases prevent myG2P dictionary and CRF variants from counting as independent votes. If aliases within one family disagree, that whole family is excluded from consensus. A unique consensus yields a `PARTIAL` provisional candidate with all provider provenance and dissenting outputs; ties, disagreement and insufficient evidence yield `UNRESOLVED`.
- `CrossCheckEngine` now preserves typed unresolved candidates and provenance rather than misreporting a legitimate abstention as a provider failure. Primary IPA and Ukrainian output remain unchanged.
- Exact-head engineering run on `eb6ebcf0b04457f5db9fc06c801e9ed5a041bf87`: workflow [50137950352 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50137950352), 388 Python tests +68 subtests, npm audit 0 vulnerabilities, wheel verification, npm build, generated-data drift check, npm tests and 82 Chromium tests passed. This is engineering verification only; independent adjudicated Burmese IPA gold remains 0.

### SIGMORPHON 2022 Burmese G2P training-data candidate — 2026-12-17

- Registered pinned source commit `eb5c6f4772950cf8adf9e803910ea01d9f97dd3f`: 800 Burmese train pairs, 100 labeled dev pairs, 100 test inputs without reference IPA, and 841 Shan transfer pairs. Train/dev/test orthography overlap was 0 in the inspected splits.
- The README identifies English Wiktionary/WikiPron as the data source, describes the IPA as roughly phonemic, declares data CC BY-SA 3.0, and asks users to discuss external data use with organizers. The official high-data baseline reports WER 29.00; mixed/low baseline rows report no trained result.
- **BLOCKED for model training:** organizer approval for external-data use is not recorded. The data is not independent adjudicated gold, the test labels are not present, and no data or checkpoint was copied into this repository.

### Optional Burmese comparator diagnostics — 2026-12-17

- Workflow [50137963942 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50137963942), run against code head `eb6ebcf0b04457f5db9fc06c801e9ed5a041bf87`:
  - Pinned Google Burmese Thrax/OpenFst build and symbol checks passed; 6/6 structural-only probes produced outputs, 0 runtime errors, independent gold 0, accuracy null. Report SHA-256: `2a09bb178b397a673ddb05215dfc15e70c1f195bea2c53a7794b58a949d0e556`.
  - myG2P CRF raw diagnostic returned 100/100 predictions; 84/100 source-concordant; gold 0; accuracy null; status `NOT_SCORED_POSSIBLE_TRAINING_OVERLAP`.
  - Epitran raw-output capture job passed; report SHA-256: `6fc774312b5bd28ae2bd5393d76e271ab045e4941e4e82e53d93e3454079e165`; no gold/accuracy score.
- These are per-engine execution diagnostics, not a real-provider consensus run and not a pronunciation benchmark. The consensus tests use controlled provider fixtures; no default provider configuration or CLI path is enabled.

### Final required CI — documentation-sync parent head

- Required workflow [50138620075 — SUCCESS](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50138620075) on parent head `ab1d0bd0638f033a33038a620bbb95f4e502b962`: 388 Python tests +68 subtests; wheel registry verification; npm audit 0 vulnerabilities; npm build; generated-data drift check; npm tests; 82 built Chromium tests.
- This is engineering verification only. Independent adjudicated Burmese IPA gold remains 0; accuracy NOT_ASSESSED.

## Additional Burmese candidate lead: g2p2 (not cleared for use)

The current search identified `g2p2 0.3.0` and its SEA model group as a possible Myanmar comparator: the package advertises a `my` extra, says model blobs are built from WikiPron/Epitran/LLM data, and claims MIT OR Apache-2.0. The related SEA model-group wheel has no PyPI provenance attestation; per-language model asset, source lineage, underlying dataset licenses and profile are not established. Independence from Epitran is therefore unknown. It is registered as a BLOCKED research lead only; it has not been downloaded, executed, integrated or counted as an independent vote.


## Consolidated Burmese evidence matrix — 2026-12-17

- This cross-check branch now includes the source-scoped Burmese research batch previously held in PR #242: 37 unique source-linked rows across 15 dimensions and 23 rime/prosody records, including bounded Mooney (2021) and Ni (2025) evidence. Every matrix row remains `WITHHELD`; this is an evidence/unknowns register, not an empirically complete Cartesian lexicon or runtime tone model.
- Epitone 0.1.0 source was located at [changelinglab/epitone](https://github.com/changelinglab/epitone), commit `5e424898ddebb3f59a666b7edfb593bc1060ecee`. Static review identifies a rule-based heuristic, no documented scholarly/data lineage, and a declared BREATHY phonation that the current phonation decision function never emits. It is not included as a consensus provider.
- Combined registry: **111 sources / 241 claims**; independent adjudicated Burmese IPA gold remains 0 and accuracy remains NOT_ASSESSED. The separate SIGMORPHON and g2p2 candidates remain blocked by approval/provenance/licensing constraints. The consensus wrapper is an orchestration API, not a separately trained Burmese MekongPhon checkpoint.


## Main merge and verification — 2026-12-17

The combined Burmese evidence matrix and confidence-gated cross-check are merged in `c7ac705d2db2ad01db0d51e41a2cd07b512351f2`. PR #242 is closed as superseded by PR #241; its research changes are preserved in main. The consolidated evidence matrix remains documentation-only, with 37/37 rows `WITHHELD`; no pronunciation rules were inferred from withheld cells. Main tests passed (410 Python + 68 subtests, 82 Chromium, npm audit 0 vulnerabilities). The PR Pages build on the identical tree also passed. Main-push Pages deployment was still running at the time of this note. The Cross-Check API remains optional and is not a trained model or CLI/browser default. Independent IPA gold remains 0; Burmese phonetic accuracy is not established.


## Current mainline closeout — 2026-12-18

Main 40f8a75ec2fb4e400f3946d94701c4ca0b42d719 supersedes earlier status text in this file that describes PR #241 as open or the Pages deployment as pending. PR #241 was merged as c7ac705d2db2ad01db0d51e41a2cd07b512351f2; PR #242 was closed as superseded after its research files were ported. There are no open PRs.

Exact-main tests [50170646291](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50170646291) and Pages deployment [50170646234](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50170646234) both completed SUCCESS. Pages build and deploy succeeded, including the deployed-site/runtime-assets smoke test.

The Cross-Check remains a programmatic confidence-gated API, not a trained Burmese MekongPhon checkpoint or default CLI/browser service. Numeric spellout and provisional medial analyses already exist on main. The evidence matrix remains 37 × 15 with every row WITHHELD; no phonological rules are inferred from those withheld cells. Independent adjudicated IPA gold=0; accuracy NOT_ASSESSED. Issue #85 is deferred for the public-beta milestone pending specialist recruitment, rights and blind adjudication. Issue #173 still requires manual accessibility evidence. No WCAG conformance claim is made.


## Exact-main CI and production deployment closeout — 2026-12-18

**Verified commit:** `c9657886bc0921747d55815915f8d1695b0ccc06` (main).

- **DONE_VERIFIED — required tests:** [workflow 50174476234](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50174476234) completed SUCCESS on this exact commit. Job logs confirm 410 Python tests + 68 subtests passed; editable install and wheel build/registry verification passed; npm audit found 0 vulnerabilities; generated web data freshness passed; npm tests passed; 82 built-site Chromium/Playwright tests passed.
- **DONE_VERIFIED — Pages build and deployment:** [workflow 50174476128](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50174476128) completed SUCCESS on this exact commit. Pinned Google Burmese WFST/OpenFst build, IPA symbol-table invariants, browser input-alphabet parity, static browser model export, upstream `thrax_g2p` parity, npm build/tests, Chromium built-site tests, Pages artifact upload, deployment, and deployed-site/runtime-assets smoke test all passed.
- **No open PRs** at the latest repository inventory; no GitHub Release or tag was published.
- **Human accessibility remains TODO:** issue #173 remains open. Automated assertions do not constitute human screen-reader, physical mobile, full contrast sampling, or 200/400% zoom review. No WCAG conformance claim.
- **Linguistic research remains PARTIAL/DEFERRED/BLOCKED as registered:** Burmese evidence matrix 37 × 15, all rows WITHHELD; adjudicated IPA gold 0; accuracy NOT_ASSESSED. Issue #85 remains open; expert gold pilot deferred for public beta, required before expert-validated claims. No inference or synthetic labels added.
- **Readiness:** public beta engineering/deployment gates are DONE_VERIFIED on exact current main. Not linguistically release-ready or accuracy-validated.
