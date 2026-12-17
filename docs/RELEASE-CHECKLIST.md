# Burmese → Ukrainian — Release Checklist

1. Canonical data validation passes.
2. Generated web data is deterministic.
3. Unit tests pass.
4. Browser tests pass.
5. Production build succeeds.
6. No runtime network dependency exists.
7. No analytics/telemetry exists.
8. CSP is present.
9. Main service page works on desktop and mobile.
10. Scientific system page is reachable and internally consistent.
11. Example outputs are manually inspected against repository policy.
12. Uncertainty is visible for proposed, analysis-dependent and incomplete cases; malformed or partially parsed syllables must not emit segment IPA.
13. National palette remains accessible and restrained.
14. README accurately describes the service and its limitations.
15. GitHub Pages deployment workflow, if enabled, is validated by an actual workflow run.


## Post-merge integrity-fix verification — 2026-10-24

- Merged code HEAD: `6bea361e6ef6f551a699439cc85a99945b006f94`.
- Main tests: [run 40113299242](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40113299242) passed, including pytest, generated-data drift validation, npm build/tests and Playwright browser tests.
- GitHub Pages deployment: [run 40113299248](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40113299248) passed for the merged HEAD.
- The malformed-parse guard prevents IPA generation when the parser did not fully consume the syllable. It does not resolve the documented research gaps in medials, codas, tones or inherent-vowel realization.
- Release status remains **research prototype**: engineering checks are green, but independent gold IPA is absent and empirical accuracy is not measured.


## External IPA/G2P and benchmark continuation — 2026-10-24

- Registry and per-language evidence notes: `data/external-ipa-renderers.json` and `docs/benchmarking-and-external-ipa.md`.
- External outputs are diagnostics only unless compared against a versioned, independently adjudicated gold set. Engineering fixtures and source-attested dictionary entries are not automatically gold.
- Shared harness: `scripts/benchmark_ipa.py`; empty templates at `data/benchmark/gold.tsv` and `data/benchmark/predictions.tsv`; tests at `tests/test_benchmark_ipa.py`.
- External comparator provenance audit PR #18 merged as `60dca853c2102acecc7c22ee71e7c82e48a86026`. Epitran 1.35.3 smoke produced 6 outputs without runtime errors, but Epitran upstream explicitly warns that Burmese support is limited due to orthographic ambiguity; independent gold remains 0 and accuracy is NOT_MEASURED.
- Keep IPA adaptation boundary: source spelling → structural parse → source phonology → typed IPA → Ukrainian adapter. Third-party candidates remain optional and disabled in production.
- Current true blocker: a source-located, independently adjudicated language-specific gold corpus with a documented dialect and IPA convention. Do not report accuracy until it exists.


### Verified status as of 2026-10-24

- Fail-closed parse guard and evidence checklist are merged on main. PR #20 also merged the current smoke/report registry update.
- Latest successful Epitran 1.35.3 run [40121355875](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/40121355875): 6 probes, 0 runtime errors, 0 independently adjudicated gold rows, accuracy null. Epitran explicitly flags Burmese as limited support due to orthographic ambiguity.
- Artifact ZIP SHA-256: `28c05acec1658a4002dce200a059026a2b14395a5c5f0232b2a449f620e7e424`. Raw outputs and mapping/preprocessor/postprocessor hashes are recorded in the durable report/artifact. Do not infer pronunciation accuracy from successful execution.


## Public beta release gate — 2026-11-21

- [ ] Exact candidate SHA has successful Python/Node tests, generated-data freshness, package-wheel verification, npm build and production Chromium smoke.
- [ ] Exact candidate SHA has successful Pages build/deploy and deployed HTML/JS/CSS smoke verification.
- [ ] Both Python and browser contracts preserve partial/unsupported structures; no unsupported medial, conjunct, kinzi, coda, vowel or prosodic material is silently dropped.
- [ ] Browser and Python package install instructions work from a clean checkout; npm dependency graph is locked and CI uses `npm ci`.
- [ ] UI and README distinguish IPA-first phonetic diagnostics from MLCTS orthographic romanization and label provisional outputs.
- [ ] Third-party assets shipped in the browser have source/version/license notices; myG2P, uncleared dictionaries and unresolved source data remain excluded.
- [ ] No user text is uploaded; no analytics/telemetry is present.
- [ ] Expert gold and empirical accuracy remain NOT ASSESSED; manual accessibility QA is disclosed as not performed.

## Current evidence record

At the time this checklist was added, main `7c02268690ebc8db9f7f9517c0263ce6913c0fab` passed the Python/Node/wheel/build/generated-data/browser test workflow and the Pages build/deploy workflow. The Pages workflow still used `npm install` despite a committed lockfile; the dedicated branch `beta/burmese-reproducible-deps-2026-11-21` changes it to `npm ci`. Exact PR-head and post-merge checks are required before marking that improvement DONE_VERIFIED.

The system is a usable research beta only within explicit support boundaries. Full Burmese phonology, parser parity, tone/register/phonation, vowel/coda/medial coverage, independent gold and empirical accuracy are not established. These are visible limitations, not hidden release blockers for the beta milestone.


## Final beta engineering closeout — 2026-11-21

PR #185 merged as `4ab231eeedfb5ad00b72aebd7418d143ffb10242`. It changes the Pages dependency installation to `npm ci` against the existing npm lockfile, adds reproducible local browser-beta instructions, and adds the operational beta release checklist. Exact PR-head tests on `ac4e25ff01d6c0c1e1d0784aa1c72abfac4caaec` passed [44906901064](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44906901064); exact PR-head Pages build passed [44906901057](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44906901057) (deploy correctly skipped on pull_request). Exact post-merge main tests [44907208175](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44907208175) and Pages build/deploy [44907208189](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44907208189) both SUCCESS.

BURMESE-BETA-ENGINEERING-001 — DONE_VERIFIED. Engineering beta gates (tests, wheel contents, generated-data freshness, npm build/tests, production Chromium and Pages deployment) are green on exact main `4ab231eeedfb5ad00b72aebd7418d143ffb10242`. This does not establish full Burmese pronunciation coverage, expert validation or measured accuracy.

BURMESE-GOLD-PILOT-001 — DEFERRED for beta / BLOCKED for expert-validated claims; gold=0, accuracy=null. BURMESE-MANUAL-A11Y-001 — TODO; no human WCAG review. Phonological coverage remains PARTIAL for medials, conjuncts, kinzi, codas, vowel combinations, tone/register/phonation, profile adjudication and full Python/browser parser parity. Third-party rights remain source-specific; myG2P and unclear data are not bundled. No IPA labels, lexical corpus rows or accuracy metrics were added. No GitHub Release was published.


## Current exact-main engineering closeout — 2026-12-18

- Current main at this checkpoint: `0bc46ffb62e8abe0238f4019190e73481f5c7322`.
- Canonical data validation, deterministic generated data, Python/Node tests, wheel registry verification, npm build, Chromium browser suite and dependency audit: **DONE_VERIFIED**, exact-main run [50173240168](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50173240168) SUCCESS (410 Python + 68 subtests; 82 Chromium; npm audit 0 vulnerabilities).
- Pages build/deploy and deployed HTML/JS/CSS/model smoke: **DONE_VERIFIED**, exact-main run [50173240316](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50173240316) SUCCESS.
- Runtime network boundary, CSP, no analytics/telemetry and beta disclosures remain as documented and covered by repository policy/tests.
- **PARTIAL:** full parser/phonology coverage and independent profile-matched IPA evidence remain incomplete. Gold=0; accuracy NOT_ASSESSED. The 37 × 15 Burmese matrix remains all WITHHELD.
- **TODO / HUMAN:** manual accessibility issue #173; automated keyboard, landmark/name, responsive reflow and placeholder-contrast checks do not replace human screen-reader, zoom, physical mobile and full color-pair verification. No WCAG conformance claim.
- **DEFERRED for beta:** expert IPA gold pilot issue #85. It is required before expert-validated linguistic claims, not for the explicitly scoped public beta.

The engineering beta is verified. The repository is not linguistically release-ready. No GitHub Release/tag was published; owner authorization remains required for any formal release publication.


## Exact-main release-gate verification — 2026-12-18

Current main `c9657886bc0921747d55815915f8d1695b0ccc06`: Tests [50174476234](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50174476234) SUCCESS (410 Python + 68 subtests, 82 Chromium, wheel verification, generated-data freshness, npm audit 0 vulnerabilities); Pages/deploy [50174476128](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50174476128) SUCCESS, including deployed-site/runtime smoke. Public beta engineering is verified. Linguistic accuracy remains unassessed (gold=0); manual accessibility remains human TODO; no WCAG claim. No GitHub Release or tag was created.


## Exact-main release-gate verification — 2026-12-18

Current main `c76d10c995c8df412ce9ee05ac5d24a1346daa4c`: Tests [50178324215](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50178324215) SUCCESS (412 Python + 68 subtests, wheel verification, npm audit 0 vulnerabilities, generated-data freshness, npm tests, 82 Chromium); Pages/deployment [50178324268](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50178324268) SUCCESS, including pinned Google WFST/OpenFst, IPA/browser parity, Thrax parity, deployed-site/runtime smoke. Optional diagnostics [50178324297](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50178324297) SUCCESS.

The source registry now has 112 unique sources / 242 unique claims; the Burmese matrix is 38 × 15 and the rime/prosody ledger has 24 rows. Gruber & Feizollahi (2006) is registered as abstract-only source-scoped partial evidence; all research rows remain WITHHELD and no runtime IPA or tone rule was added. Gold=0; accuracy NOT_ASSESSED. Manual accessibility remains TODO/HUMAN; expert gold remains DEFERRED for beta. Public beta engineering is verified, but this is not a linguistically release-ready system and no WCAG claim is made. No GitHub Release or tag was created.
