# Limitations

The current implementation is a research scaffold with hardened data
contracts, not a complete Burmese lexical analyzer or surface-phonetic
synthesizer.

## Established implementation limits

- Full Burmese vowel-combination derivation is not implemented.
- Complete coda and checked-syllable realization is not implemented.
- Tone/register/phonation realization is represented analytically but is not
  fully inferred from orthography.
- Full Burmese allophony and contextual phonological rules are not implemented.
- Corpus-backed lexical validation is not yet available.
- Feature-distance ranking against the canonical Ukrainian inventory is not yet
  implemented.
- The canonical Ukrainian inventory must be supplied to the target adapter;
  it is intentionally not duplicated in this repository.

## Research limits

The following project decisions remain proposal-level or analysis-dependent:

- /h/ → г versus х;
- /ɯ/ → и;
- /θ, ð/ → т;
- treatment of some Burmese /r/ and /j/ environments;
- practical treatment of complex finals and checked syllables.

These must not be presented as official Ukrainian norms.

## Validation limits

The benchmark currently contains structural orthographic seed cases, not a
gold-standard lexical corpus. Therefore the repository must not report
accuracy percentages for the complete system.

The correct status vocabulary is used instead:
ESTABLISHED, WELL_SUPPORTED, ANALYSIS_DEPENDENT, DIALECT_DEPENDENT,
CONTEXT_DEPENDENT, UNCERTAIN, DISPUTED, NOT_ESTABLISHED, UNSUPPORTED.


## Ukrainian target-inventory adapter and feature-distance ranking — 2026-11-16

The Python adapter in `src/burmese_ukrainian/ukrainian.py` currently performs exact-IPA lookup only and requires a local checkout of the private `ClippyFirst/Ukrainian-Phonetic-Inventory` repository (`inventory.json` and `data/uk/graphemes.csv`). That canonical repository separately contains target feature vectors and a feature-distance ranking implementation, but the Burmese runtime does not import it and does not produce evidence-backed feature vectors for its source IPA segments.

**Status: PARTIAL exact lookup / BLOCKED feature-distance ranking.** Do not duplicate the canonical target inventory or invent source vectors. Acceptance requires a versioned, consumable target-inventory API/artifact; an explicit source-IPA feature representation with provenance and uncertainty; deterministic candidate scoring that preserves mismatches and rule traces; and Python/browser regression and parity tests.


## Runtime consistency update — 2026-11-16

Python and browser now use the same canonical CSV-backed onset/vowel correspondences and return the same typed segmental-IPA contract for the cases in `tests/fixtures/shared_phonology_contract.json`. This is not full parser parity and adds no new pronunciation rules. Medials, codas, checked-syllable realization, nasalization, tone/register/phonation, quantity and dialect-profile adjudication remain incomplete. Independent adjudicated IPA gold remains 0; empirical accuracy remains unmeasured.


## Structural recognition update — 2026-12-20

The parser now distinguishes the seven registry-listed independent vowel letters (U+1023, U+1024, U+1025, U+1026, U+1027, U+1029, U+102A) from consonant onsets. Their structure is recognized, but their IPA realization remains NOT_ESTABLISHED until source-backed phonetic mappings and profile conditions are added.

Myanmar digits, punctuation and symbols U+1040–U+104F are preserved as non-phonetic text boundaries rather than interpreted as syllable onsets. This does not imply support for all Myanmar Extended-A/B/C letters or all legal grapheme combinations. Full phonetic coverage and independent gold evaluation remain outstanding.


External G2P probes for all seven independent vowels (2026-12-20) show Epitran returning broad candidates (`ʔi`, `ʔu`, `ʔe`, `ʔɔ`) while Epitone 0.1.0 passes all seven through as Myanmar text. These are unscored outputs from structural-only probes, not pronunciation gold. The project therefore keeps independent-vowel IPA as NOT_ESTABLISHED; see `docs/audits/current/INDEPENDENT-VOWEL-G2P-PROBE-2026-12-20.md`.


## Independent-vowel IPA candidate update — 2026-12-20

The seven independent vowels now have source-backed **phonemic IPA candidates** from the Google Burmese Thrax/OpenFst grammar described in Oo et al. (LREC 2020). The candidate registry is `data/burmese/ipa_independent_vowels.csv`; Python and browser engines expose it as `provisional_ipa`, while canonical `ipa` remains null. Each record is labelled `analysis_level=phonemic_candidate`, with `profile_adjudication` and `independent_vowel_gold_validation` unresolved. The Google model is based on a Yangon-recorded speech corpus; it is not proof of narrow phonetic realization or universal dialect coverage. Epitran's broader candidates and Epitone's pass-through outputs remain diagnostic only. See `docs/audits/current/INDEPENDENT-VOWEL-G2P-PROBE-2026-12-20.md`.
