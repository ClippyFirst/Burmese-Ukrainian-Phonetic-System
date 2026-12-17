## Final Burmese cross-check verification — 2026-12-17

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
