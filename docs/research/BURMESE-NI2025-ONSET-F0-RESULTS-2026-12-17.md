# Ni (2025) — exact onset-F0 results and reporting caveats

Date: 2026-12-17

Source: Ni (2025), “Bidirectional Consonantal Effects on Vowel F0 Production in Burmese”; the repository's `NI25-BIDIRECTIONAL-ONSET-F0-001` row and source-linked claim. Locators: §3.1, PDF p.3; §§3.2.1–3.2.2 and Figure 3, PDF pp.3–4; §4, PDF p.4.

## Experimental scope

- Four native Burmese–English bilingual speakers, all originally from Yangon (two women, two men; ages 30–40).
- Remote Zoom elicitation.
- A toneless unstressed minor /ʔə/ syllable followed by a stressed open major /a/ syllable in one carrier sentence.
- Major syllable tone: High or Low.
- Four onset pairs: /b–p/, /d–t/, /g–k/, /z–s/.
- No coda contrast was tested.

## Reported pairwise onset effects

The paper reports that a following voiceless onset is associated with higher F0 and a following voiced onset with lower F0, with both anticipatory effects in the late minor syllable and carry-over effects in the early major syllable.

| Onset pair | Reported β | p | Result |
|---|---:|---:|---|
| /b–p/ | 2.46 | .036 | significant |
| /g–k/ | 2.98 | .011 | significant |
| /s–z/ | 3.84 | .001 | significant |
| /d–t/ | 1.88 | .108 | same direction, not significant |

The authors describe /b–p/ as the largest effect, although the listed coefficient is numerically largest for /s–z/. Both facts are retained; the apparent inconsistency is not silently corrected.

The paper's prose reports mean classifier accuracy of 61.7% for onset voicing and 47.2% for tone (near chance). Diagonal accuracies calculated from the displayed confusion matrices are approximately 56.8% and 48.4%, respectively. The registry retains the authors' prose figures and flags the mismatch rather than substituting a recalculated number for the reported result.

## Interpretation boundary

This is a bounded phonetic F0 perturbation study, not a lexical tone inventory or a sandhi grammar. It supplies:
- onset voicing effects in one minor + open-major sequence;
- two major-syllable tone conditions;
- four onset contrasts;
- a small four-speaker Yangon-origin sample.

It does not supply:
- coda-conditioned results;
- a full medial × onset × rime × tone cross-product;
- lexical word-to-IPA correspondences;
- evidence that the F0 perturbation changes phonological tone;
- a general surface IPA or Ukrainian transcription rule.

The Ni result is complementary to, but not interchangeable with, Mooney's one-speaker rhyme/prosody study or Green's source-level four-tone rhyme inventory. All three retain their own speaker/task/profile scope.

**Status:** the numerical evidence and reporting caveats are now pinned in a regression test and made easier to inspect. Runtime status remains WITHHELD.
