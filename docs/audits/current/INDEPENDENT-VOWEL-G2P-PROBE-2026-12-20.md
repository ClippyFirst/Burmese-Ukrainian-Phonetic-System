# Independent-vowel G2P probe — 2026-12-20

## Scope and interpretation

This probe evaluates how external G2P engines handle the seven independent vowel letters listed in `data/burmese/independent_vowels.csv`:

| Code point | Grapheme | Unicode name |
|---|---|---|
| U+1023 | ဣ | MYANMAR LETTER I |
| U+1024 | ဤ | MYANMAR LETTER II |
| U+1025 | ဥ | MYANMAR LETTER U |
| U+1026 | ဦ | MYANMAR LETTER UU |
| U+1027 | ဧ | MYANMAR LETTER E |
| U+1029 | ဩ | MYANMAR LETTER O |
| U+102A | ဪ | MYANMAR LETTER AU |

The CSV probe labels every row `STRUCTURAL_ONLY`; `expected_ipa` and `ipa_convention` are empty. Unicode character names establish orthographic identity, not pronunciation. Therefore none of the outputs below is scored, promoted or treated as gold.

## Epitran 1.35.3

The pinned Epitran benchmark returned one raw IPA string for every input:

| Grapheme | Raw Epitran output |
|---|---|
| ဣ | `ʔi` |
| ဤ | `ʔi` |
| ဥ | `ʔu` |
| ဦ | `ʔu` |
| ဧ | `ʔe` |
| ဩ | `ʔɔ` |
| ဪ | `ʔɔ` |

This is a useful provisional comparison baseline, not a canonical mapping. The model collapses each I/II, U/UU and O/AU pair to the same broad output in this probe. The benchmark does not establish whether quantity, register, lexical restrictions, onset realization or variety-specific distinctions are being represented. No independent IPA reference was available.

Artifact: [Epitran raw-output workflow #50664843477](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System/actions/runs/50664843477), artifact `burmese-epitran-raw-output`. ZIP SHA-256: `2db02cc571917cde2946b45609ddfe53a0fc2b558360f9a2bfd1b0e6533e21c4`; independent-vowel report SHA-256: `9cd49db6c0fb966c11bda53e6d945609a4bd48e3e1d32c7d73135571df33a984`. Corpus SHA-256: `9d1b91134ec99a36d501a29ac4c5352d81ce02b70841fef675bec93258b0cd3b`; harness SHA-256: `bfed654f30494fd892f7537df36107c578ee27445710767fd96a3287bb595d9d`.

## Epitone 0.1.0

All seven inputs returned without exceptions, but **0/7 were converted to a non-Myanmar output**. The raw result was the original Myanmar letter for six inputs; U+1026 was returned as decomposed `ဦ` (NFC `ဦ`). All seven records were correctly marked `PARTIAL` because Myanmar letters/marks remained. No gold was eligible and accuracy remained null.

Artifact: same workflow run, artifact `epitone-burmese-raw-output`. ZIP SHA-256: `0f5a205358e9e89afc3b1c04b019009c0480690defd9aa53bcb841950d9833c4`; independent-vowel report SHA-256: `4b16a478e04a4bcfca5e88f8a81b26d2bee9089ff34877a33756f672031b5f47`. Fixture SHA-256: `bc9f11719a47274e55d901ad0557db67fcb1bd45777a8640b00ea34940c9dcc1`; harness SHA-256: `e2b5a0b6898840540292954d82ab0a709c92cdcf6b75b84405f8bae6de55e3a9`.

## Google Burmese Thrax/OpenFst

The Google WFST build and independent-vowel probe were added to the same optional workflow. At the time of this report, its build step was still running; no Google result is claimed. Update this report only after the job and artifact are complete.

## Decision

- Keep Epitran outputs as external provisional candidates only.
- Epitone does not currently provide independent-vowel G2P coverage; do not add it to the runtime for this feature.
- Do not infer a phonetic length distinction, glottal onset, tone or phonation from the above outputs.
- Keep the project phonology status `NOT_ESTABLISHED` for independent-vowel realization until a profile-specific, source-located rule is supported and independently reviewed.
- Independent IPA gold count remains zero; accuracy remains `NOT_ASSESSED`.
