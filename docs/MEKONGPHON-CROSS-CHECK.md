## Final Burmese cross-check verification — 2026-12-17

- Final code SHA before this documentation-only update: 56e2aaa3ba2fbb7f0d371190a909be3318dab0ad.
- Exact-head tests workflow #50125653491 SUCCESS: 382 Python tests +68 subtests; wheel registry verification, npm build, generated-data drift, npm tests and Chromium browser tests (82) passed.
- Pages build/deploy workflow #50125653517 was still building the pinned Google Burmese WFST at checkpoint; this is a production build verification, not a MekongPhon model test.
- Burmese CrossCheckEngine requires an explicit verifier identity and language my; no Burmese MekongPhon checkpoint exists. Actual second-engine status remains BLOCKED. The shared API can accept a future Burmese-specific provider without relabelling current comparators.
- Independent adjudicated Burmese IPA gold remains 0. No pronunciation accuracy claim is made.

# MekongPhon Cross-Check gate — Burmese status

The Burmese repository now defines the same confidence-gated second-pass contract as Khmer: run the Burmese primary engine first; invoke a second provider only when the primary result is explicitly incomplete, uncertain, unsupported, or C/D tier. The second result is retained as a provisional typed IPA diagnostic with provenance and cannot overwrite canonical fields.

The gate deliberately requires `language="my"`, `verifier_language="my"` and an explicit `verifier_id`; this prevents an injected Google WFST, myG2P, Epitran or other comparator from being silently relabelled as MekongPhon. The existing Khmer checkpoint `byumatrixlab/khmer-ipa` is not a Burmese model and is rejected for this adapter. No independently validated Burmese MekongPhon checkpoint or model artifact is present in this repository, and the current Burmese model/data evidence does not justify claiming one. Therefore the Burmese MekongPhon provider itself remains BLOCKED; existing Google WFST, myG2P, Epitran and Goruut candidates remain distinct language-specific diagnostics, not renamed MekongPhon.

A Burmese-specific model can be connected through the verifier callable once its immutable model revision, license, language/profile scope, typed IPA output, and independent evaluation are recorded. Until then, the gate is executable infrastructure, not a working Burmese MekongPhon model. Exact-head engineering verification passed on `256dd93951defeefdc471cfe0475c4c82212dd7b`: tests #50100143159 and Pages build/deploy #50100143151 both SUCCESS. This verifies the wrapper/build only, not a Burmese MekongPhon model. Independent adjudicated Burmese IPA gold remains 0; accuracy is not assessed.

### External Burmese G2P candidate review (2026-12-17)

Reviewed [`kyaw-yethu/burmese-G2P`](https://github.com/kyaw-yethu/burmese-G2P). Its `ver2` CRF model emits IPA, but the repository declares **CC BY-NC-SA 4.0** and explicitly states that the model is trained on `myg2p.ver2.0.txt`; the upstream [`ye-kyaw-thu/myG2P`](https://github.com/ye-kyaw-thu/myG2P) dictionary has the same non-commercial/share-alike license and is the underlying pronunciation resource. This is therefore not an independent lexical evidence source, and redistribution/integration into this repository is not approved by the current evidence/license gate. Do not vendor its checkpoint or code. Keep the Burmese second-engine model BLOCKED pending a separately licensed Burmese model or permission plus independent profile-matched evaluation. Source evidence: project README and upstream myG2P license/README (reviewed 2026-12-17).
