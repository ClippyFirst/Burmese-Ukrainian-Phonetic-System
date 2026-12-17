# Burmese public beta release checklist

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

PR #185 is merged as `4ab231eeedfb5ad00b72aebd7418d143ffb10242`. Exact PR-head tests [44906901064](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44906901064) and Pages build [44906901057](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44906901057) passed. Exact post-merge main tests [44907208175](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44907208175) and Pages build/deploy [44907208189](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44907208189) passed. The Pages workflow now uses `npm ci` against the committed lockfile.

The system is a usable research beta only within explicit support boundaries. Full Burmese phonology, parser parity, tone/register/phonation, vowel/coda/medial coverage, independent gold and empirical accuracy are not established. These are visible limitations, not hidden release blockers for the beta milestone.

## Commands

```bash
python -m pytest -q
npm ci
npm run build
npm run generate:web && git diff --exit-code -- src/web/generated/data.js
npm test
npm run test:browser:built
```

Use the repository's canonical scripts and CI workflow if command names change. Run all checks on the exact candidate commit. Distinguish code/build success from pronunciation validation.


## Final beta engineering closeout — 2026-11-21

PR #185 merged as `4ab231eeedfb5ad00b72aebd7418d143ffb10242`. It changes the Pages dependency installation to `npm ci` against the existing npm lockfile, adds reproducible local browser-beta instructions, and adds the operational beta release checklist. Exact PR-head tests on `ac4e25ff01d6c0c1e1d0784aa1c72abfac4caaec` passed [44906901064](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44906901064); exact PR-head Pages build passed [44906901057](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44906901057) (deploy correctly skipped on pull_request). Exact post-merge main tests [44907208175](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44907208175) and Pages build/deploy [44907208189](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44907208189) both SUCCESS.

BURMESE-BETA-ENGINEERING-001 — DONE_VERIFIED. Engineering beta gates (tests, wheel contents, generated-data freshness, npm build/tests, production Chromium and Pages deployment) are green on exact main `4ab231eeedfb5ad00b72aebd7418d143ffb10242`. This does not establish full Burmese pronunciation coverage, expert validation or measured accuracy.

BURMESE-GOLD-PILOT-001 — DEFERRED for beta / BLOCKED for expert-validated claims; gold=0, accuracy=null. BURMESE-MANUAL-A11Y-001 — TODO; no human WCAG review. Phonological coverage remains PARTIAL for medials, conjuncts, kinzi, codas, vowel combinations, tone/register/phonation, profile adjudication and full Python/browser parser parity. Third-party rights remain source-specific; myG2P and unclear data are not bundled. No IPA labels, lexical corpus rows or accuracy metrics were added. No GitHub Release was published.


## Current mainline beta verification — 2026-11-21 (supersedes earlier pending note)

PR #186 merged as `940a1db63404b0b564b50198369d2e783525219a`. Exact-current-main Tests workflow [44908043970](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44908043970) completed SUCCESS. Exact-current-main Pages build/deploy [44908043967](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44908043967) was IN_PROGRESS at this checkpoint (pinned Google Burmese WFST/OpenFst build); do not treat it as passed until its conclusion is SUCCESS. This supersedes the earlier stale statement that PR #185's reproducibility work was pending: PR #185 is merged, `npm ci` is in the Pages workflow, and its exact PR-head and prior post-merge checks passed. The latest exact-main deploy is the only outstanding engineering verification at this checkpoint.

BETA status: engineering checks DONE_VERIFIED except the current-main Pages deployment check pending; expert gold remains 0 / accuracy null and is DEFERRED for beta; manual accessibility QA remains TODO; phonological coverage remains PARTIAL; source-specific third-party rights remain PARTIAL where recorded. No IPA labels, gold rows, unsupported runtime rules, or GitHub Release were added by this closeout.


## Final exact-main beta check completion — 2026-11-21

The previously running Pages build/deploy [44908043967](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44908043967) has now completed SUCCESS on exact main `940a1db63404b0b564b50198369d2e783525219a`. Tests [44908043970](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44908043970) also SUCCESS on the same SHA. The current-main engineering beta gate is therefore DONE_VERIFIED for this commit. This is build/runtime evidence only; it does not validate pronunciation accuracy, complete phonological coverage, or manual accessibility.


## Final Burmese public beta mainline closeout — 2026-11-21

Latest main SHA: `9bdb0dd942e9186f85a60cf52a258d95026da0f0`. PR #191 merged the methodology-page beta disclosure and direct links to the beta checklist/policy. Exact post-merge Tests [44909742163](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44909742163) SUCCESS (325 Python tests + 68 subtests; 75 production Chromium tests); Pages build/deploy [44909742287](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/44909742287) SUCCESS, including pinned Google WFST/OpenFst build, production browser smoke and deployed asset smoke.

The public landing and methodology pages now identify the service as a public research beta with the 21 November status snapshot. The README links the beta policy and operational checklist. Engineering beta gate DONE_VERIFIED. Independent expert IPA gold remains 0 and accuracy null (DEFERRED for beta); phonological coverage remains PARTIAL for tone/register/phonation, medials/conjuncts/kinzi, codas/vowel combinations and full Python/browser parity; manual accessibility QA remains TODO; unresolved third-party rights remain excluded where required. No IPA labels, gold rows, unsupported runtime rules or GitHub Release were added.


## Final mainline beta verification — 2026-12-18

The earlier checklist snapshots above are historical. The current mainline engineering beta gate is verified on commit `0bc46ffb62e8abe0238f4019190e73481f5c7322`:

- **DONE_VERIFIED — exact-main tests:** [50173240168](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50173240168) SUCCESS: 410 Python tests + 68 subtests; wheel/IPA registry verification; npm audit 0 vulnerabilities; build and generated-data freshness; npm tests; 82 Chromium tests.
- **DONE_VERIFIED — exact-main Pages deployment:** [50173240316](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50173240316) SUCCESS, including pinned Google Burmese WFST/OpenFst build, browser parity, Pages deploy and deployed-site/runtime-asset smoke test.
- **DONE_VERIFIED — disclosure and fail-closed beta contract:** README and both public pages disclose beta/NOT_VALIDATED status; regression tests preserve provisional and withheld output. This is not an accuracy claim.
- **TODO / HUMAN — manual accessibility:** issue #173 remains open. Keyboard/screen-reader and responsive checks exist in Playwright, but human assistive-technology, zoom/reflow, physical mobile and manual contrast verification have not been performed. The policy permits public beta with this limitation disclosed; do not claim WCAG conformance.
- **DEFERRED for beta — expert IPA gold:** issue #85 remains open by explicit owner decision. Gold=0 and accuracy=NOT_ASSESSED; not a beta blocker.

No GitHub Release or release tag was created. This remains a public research beta, not an expert-validated linguistic release.


## Exact-main public beta deployment verification — 2026-12-18

Current main commit `c9657886bc0921747d55815915f8d1695b0ccc06` has both exact-head workflows complete SUCCESS: Tests [50174476234](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50174476234) (410 Python + 68 subtests, 82 Chromium, wheel verification, generated-data freshness, npm audit 0 vulnerabilities) and Pages [50174476128](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50174476128) (pinned Google WFST/OpenFst, IPA symbol-table/browser parity, Thrax parity, build, browser suite, Pages deploy and deployed-site smoke). The beta engineering/deployment gate is DONE_VERIFIED on this exact commit. Issue #173 manual accessibility remains TODO; no WCAG conformance claim. Issue #85 expert IPA gold remains DEFERRED for beta; gold=0, accuracy=NOT_ASSESSED. No formal GitHub Release/tag was published.


## Exact-main beta and evidence-registry closeout — 2026-12-18

Current main `c76d10c995c8df412ce9ee05ac5d24a1346daa4c` has exact-head Tests [50178324215](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50178324215) SUCCESS (412 Python + 68 subtests, wheel verification, npm audit 0 vulnerabilities, generated-data freshness, npm tests, 82 Chromium tests) and Pages/deployment [50178324268](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50178324268) SUCCESS, including pinned Google WFST/OpenFst, IPA/browser parity, Thrax parity, Pages deployment and deployed-site/runtime smoke. Optional diagnostics [50178324297](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50178324297) also SUCCESS.

The evidence registry now contains 112 unique sources / 242 unique claims, a 38 × 15 matrix and 24 rime/prosody records. Gruber & Feizollahi (2006) adds an abstract-only, source-scoped partial five-vowel × four-register cue study. It does not identify dialect or lexical/coda/medial items and does not create runtime rules or IPA gold. All matrix and rime/prosody runtime statuses remain WITHHELD.

Public-beta engineering/deployment is DONE_VERIFIED. Manual accessibility issue #173 remains TODO/HUMAN; expert IPA gold issue #85 remains DEFERRED for beta (gold=0, accuracy NOT_ASSESSED). No WCAG or linguistic-accuracy claim; no formal GitHub Release/tag.
