# Burmese full-coverage IPA pipeline Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Expand the existing Burmese research system toward broad grapheme recognition and evidence-gated real-pronunciation IPA using project rules plus independently attributed external G2P engines.

**Architecture:** Preserve the canonical orthography → structure → phonology → typed IPA → Ukrainian adapter pipeline. External engines supply versioned diagnostic candidates; source-backed project rules and independent adjudication control promotion. Python and browser share fixtures and result semantics.

**Tech Stack:** Python 3.12, pytest, JavaScript/Node 22, GitHub Actions, pinned external G2P packages/models, existing CSV evidence registries.

**Spec:** `docs/superpowers/specs/2026-12-20-burmese-full-ipa-pipeline-design.md`

## Global Constraints

- Keep the MLCTS orthographic route separate from phonetic IPA.
- Do not infer IPA, tone, vowel quality or pronunciation from MLCTS or Unicode names.
- Preserve source spans, Myanmar units, punctuation, numerals and mixed-script text; never silently drop input.
- External engines remain attributed candidates; they do not silently replace project output or become gold.
- myG2P-derived assets remain subject to CC BY-NC-SA 4.0 and item-level rights review.
- Epitone 0.1.0 is not a core dependency; first use is an isolated, hash-pinned diagnostic.
- Independent adjudicated Burmese IPA gold is currently zero; accuracy remains NOT_ASSESSED.
- Do not claim a passing test or complete phonetic coverage without fresh verification.

## Review Focus

- NFD/NFC combining sequences and equivalent spellings must not change grapheme alignment or silently disappear.
- Mixed Myanmar/Latin input, spaces, punctuation and Myanmar numerals must preserve non-phonological spans.
- Unsupported Myanmar Extension-A/B or U+116D0–U+116FF code points must be explicitly marked rather than falsely treated as Burmese phonemes.
- Multi-syllable provider output must not be assigned to syllables unless alignment is unambiguous.
- Conflicting tone, coda, medial and phonation outputs must remain separate candidates, not be averaged or majority-voted.

---

### Task 1: Reproducible Epitone diagnostic

**Files:**
- Create: `scripts/benchmark_epitone.py`
- Create: `tests/test_benchmark_epitone.py`
- Modify: `.github/workflows/optional-epitran-benchmark.yml`
- Modify: `docs/audits/current/G2P-ENGINE-AND-LICENSING-AUDIT-2026-10-20.md`

**Interfaces:**
- `build_report(inputs: list[str], outputs: list[dict], *, engine_version: str, fixture_sha256: str, harness_sha256: str) -> dict`
- Each output record contains raw output, NFD/NFC forms, optional tokenized output, status and error type.
- Report includes package version, pinned wheel SHA-256, fixture/harness hashes, runtime, zero eligible gold and null accuracy.

- [x] Write tests for output-count validation, preservation of raw/NFD/NFC output, explicit provider errors, zero-gold/null-accuracy reporting, and provenance fields.
- [x] Run the focused tests through CI; first red run confirmed the missing module, then the implemented harness passed.
- [x] Implement the benchmark using `epitone.BurmeseG2P(include_tones=True, include_phonation=True)`; catch each probe error independently and preserve it.
- [x] Add an isolated Epitone job to the existing optional G2P workflow. Install only `epitone==0.1.0` with `--no-deps --require-hashes` and wheel SHA-256 `371f5633855664173b4349cf2495318827a6883769645b25a49d1c1ea656b965`. Grant only `contents: read`; do not expose repository secrets; upload raw report and checksum.
- [x] Run the focused test and inspect the exact Actions artifact. Eight probes returned; 5 complete, 3 partial with residual U+103A; gold count 0; accuracy null.
- [x] Document package metadata, source review, observed probe coverage and the decision to retain Epitone as diagnostic only.

### Task 2: External provider audit and adapter boundary

**Files:**
- Modify: `src/burmese_ukrainian/hybrid.py`
- Modify: `src/burmese_ukrainian/crosscheck.py`
- Create/modify: `src/burmese_ukrainian/providers/` only if the audit proves a real need
- Test: `tests/test_hybrid_engine.py`, `tests/test_crosscheck_gate.py`, provider-specific tests
- Modify: `docs/hybrid-engines.md`, `THIRD_PARTY_NOTICES.md`

**Interfaces:**
- Providers return typed IPA candidates with provider ID, family, version/revision, hashes, notation, profile, alignment, completeness and provenance.
- Existing injectable provider contract remains backward-compatible where possible.
- Aliases sharing training data count as one family; provider disagreement or insufficient independent sources abstains.

- [x] Audit Epitran and Google WFST source/model lineage, licenses and runtime behavior; compare their independent-vowel outputs against the pinned Epitone diagnostic.
- [ ] Audit exact source, model/data lineage, license and runtime behavior for Goruut and myG2P/CRF.
- [x] Audit Epitone 0.1.0 source/metadata and run it on the seven independent vowels; keep it diagnostic only after 7/7 pass-through results.
- [ ] Add tests that reject non-IPA output, missing provenance, unknown-script pass-through, provider-family double counting, ambiguous alignment and exceptions.
- [ ] Integrate only providers that pass source/license gates; keep unsupported candidates diagnostic.
- [ ] Verify exact provider provenance survives through Python API and browser-facing contract.

### Task 3: Structural grapheme coverage inventory

**Files:**
- Modify: `src/burmese_ukrainian/unicode.py`, `src/burmese_ukrainian/parser.py`
- Modify: `src/web/phonology.js` and browser parser entry point only where parity requires
- Create/modify: canonical `data/burmese/grapheme_coverage.csv`
- Test: `tests/test_unicode.py`, `tests/test_parser.py`, `tests/fixtures/shared_unicode_contract.json`, browser contract tests

**Interfaces:**
- Each supported Unicode unit/sequence maps to a typed structural category and parse status.
- Parser output preserves original spans and reports malformed, unsupported and ambiguous structures explicitly.

- [ ] Enumerate Myanmar, Extended-A/B and Myanmar Extended-C code points separately from the Burmese core inventory.
- [x] Separate the seven registry-listed independent vowels from onset consonants and preserve U+104C–U+104F Myanmar symbols as non-phonetic text; verify Python/browser parsing and schema parity.
- [ ] Generate coverage tests from the canonical registry; test combining-order and NFC/NFD equivalence.
- [ ] Add valid/invalid combinations for consonants, virama stacks, kinzi, medials, dependent/independent vowels, asat, finals, tone marks, digits and punctuation.
- [ ] Ensure Python/browser shared fixtures agree and that no source span is silently discarded.

### Task 4: Evidence-backed phonological and IPA expansion

**Files:**
- Modify: `data/burmese/ipa_onsets.csv`, `ipa_vowels.csv`, `medials.csv`, `finals.csv`, `kinzi.csv`, `phonological_rules.csv` and evidence matrices as justified
- Modify: `src/burmese_ukrainian/phonology.py`, `src/burmese_ukrainian/prosody.py`, `src/web/phonology.js`
- Test: corresponding phonology, prosody, medial, coda, source-rule and shared-contract tests

**Interfaces:**
- Each rule has stable ID, exact environment, profile, source ID/locator, confidence status and unresolved-feature behavior.
- The phonology result separates abstract phonological representation from surface phonetic realization.

- [x] Register seven source-backed Google LREC 2020 independent-vowel outputs as provisional phonemic IPA candidates; keep canonical IPA null and profile/gold validation unresolved.
- [ ] Expand simple onsets and dependent vowels only where a source supports exact values.
- [ ] Implement context-conditioned medial fusion and onset allophony with positive and negative examples.
- [ ] Implement rime/coda, nasalization, checked-syllable and kinzi behavior without conflating orthographic asat with surface phones.
- [ ] Represent competing four-way/eight-way prosodic analyses as profiles, not one silently universal tone system.
- [ ] Add source-located tests for each rule; leave unadjudicated values explicitly analysis-dependent.

### Task 5: Cross-runtime parity and Ukrainian adaptation

**Files:**
- Modify: `src/web/generated/data.js` only through generator
- Modify: `src/web/hybrid-engine.js`, `src/web/ukrainian-adapter.js` only if contracts require it
- Test: `tests/fixtures/shared_phonology_contract.json`, `tests/test_shared_output_contract.py`, `tests/web/contract.test.mjs`, browser tests

- [x] Align Python and browser structural classification for independent vowels and U+104C–U+104F non-phonetic symbols.
- [x] Align provisional independent-vowel IPA candidate, source IDs, rule IDs, analysis level and uncertainty across Python and browser.
- [ ] Make Python and browser return the same layer statuses, candidate metadata and uncertainty for all shared fixtures.
- [ ] Ensure all IPA candidates use the same Ukrainian adapter and preserve the aspiration marker convention.
- [ ] Verify syllable alignment and mixed-script passthrough end to end in the built browser.

### Task 6: Independent IPA gold and release gates

**Files:**
- Modify: `docs/ipa-gold-collection-playbook.md`, `docs/ipa-gold-corpus.md`
- Modify: `data/benchmark/annotations.jsonl`, `adjudications.jsonl`, `splits.jsonl`, `gold.tsv` only after eligible human annotation exists
- Test: `tests/test_ipa_gold_corpus.py`, `tests/test_benchmark_ipa.py`, `.github/workflows/ipa-gold-release-gate.yml`

- [ ] Freeze target profile and IPA convention with a Burmese specialist.
- [ ] Recruit two independent annotators and a separate adjudicator; keep model output hidden from all annotators.
- [ ] Build stratified attested lexeme/audio packets and preserve rights/provenance.
- [ ] Keep unresolved annotations outside gold; freeze lexeme-disjoint train/dev/test splits.
- [ ] Report exact match and feature-level errors by onset, medial, vowel, coda, tone and phonation only after a valid held-out gold set exists.

### Task 7: Documentation, review and release verification

**Files:**
- Modify: `docs/architecture/burmese-ipa-pipeline.md`, `docs/limitations.md`, `docs/MASTER-EXECUTION-PLAN-AND-CHAT-HANDOFF.md`, `README.md`, methodology page only after runtime behavior is verified

- [ ] Update structural and phonetic coverage separately with evidence-backed counts.
- [x] Run `python -m pytest -q`, `npm run build`, generated-data drift check, `npm test`, and `npm run test:browser:built` through CI: 426 Python tests +68 subtests, 84 browser tests passed, 1 conditional Google-model test skipped outside the Pages build; npm audit 0 vulnerabilities.
- [ ] Inspect final diff, provider rights, generated data, browser asset paths, Actions and Pages deployment.
- [ ] Report verified coverage, unresolved features, gold count, accuracy status and deferred research blockers without overstating completeness.
