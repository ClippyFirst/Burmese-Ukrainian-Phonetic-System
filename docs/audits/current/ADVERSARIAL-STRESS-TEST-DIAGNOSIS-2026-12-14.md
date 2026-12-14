# Adversarial stress-test diagnosis — 2026-12-14

## Scope

Review of the Burmese paragraph and supplied IPA output. The output contains many explicit unresolved markers around medials, stacked consonants, kinzi and coda-bearing forms.

## Code-path findings

- `src/burmese_ukrainian/parser.py` already parses medial signs, conjuncts, kinzi, vowel signs, asat-marked codas and mixed-script boundaries as structural objects. Existing tests include `မြန်`, `မြန်မာ`, kinzi forms and malformed virama cases.
- `src/burmese_ukrainian/phonology.py` deliberately withholds a complete IPA result when a syllable contains medials, conjuncts, kinzi, codas or tone marks. It retains established onset/vowel pieces as source-located segments or provisional candidates where the registry allows them.
- `src/burmese_ukrainian/rule_engine.py` keeps canonical IPA withheld unless the complete selected-profile analysis is established. The `???` marker is an explicit target-side unresolved marker, not a phoneme.
- Existing tests explicitly assert that `ကျာ`, `ကတ်` and `ကာ့` do not receive fabricated full IPA while the relevant features remain unresolved.
- The browser hybrid already exposes Epitran and Google WFST as separate provisional candidates; they are not promoted to canonical IPA.

## Evidence boundary

The existing Undermind review of Yangon Burmese medials found no source-backed complete inventory of medial realizations across onset classes, vowels, codas and lexical contexts. Unicode cluster parsing evidence does not establish phonetic values. The same evidence gap applies to a full positional mapping of kinzi, stacked consonants and tone/phonation/quantity.

## Disposition

- DONE_VERIFIED: structural parsing of medials, codas and kinzi; explicit preservation of unsupported structure; IPA-first target adaptation.
- PARTIAL: phonetic coverage for the adversarial paragraph. The unresolved markers are consistent with intentional fail-closed behavior in the current evidence-gated engine.
- BLOCKED: add canonical IPA rules for medials/kinzi/codas only after Yangon-profile source-located phonetic evidence is registered. Acceptance: exact lexical or productive-environment evidence, provenance, uncertainty, and tests for positive and negative contexts; no mechanical medial-to-glide mapping.
- PARTIAL: ensure the user's chosen output level exposes provider candidates alongside canonical unresolved status. Acceptance: candidate IPA, provider/version, source text, alignment and Ukrainian candidate are displayed separately, with no silent promotion.

## Existing PR reconciliation

PR #129 (hybrid benchmark/evidence integration) is 53 commits ahead and 115 behind main, diverged from an old merge base. Its exact-head tests passed, but the branch must not be merged wholesale. Main already contains the hybrid provider architecture and browser-side Google/Epitran candidates; selective porting requires file-level reconciliation.

## Verification

No local test suite was executed in this connector-only pass. Existing mainline tests and CI are recorded in the repository's handoff; no new test result is claimed.
