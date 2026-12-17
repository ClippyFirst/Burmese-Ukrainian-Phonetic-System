# MekongPhon Cross-Check gate — Burmese status

The Burmese repository now defines the same confidence-gated second-pass contract as Khmer: run the Burmese primary engine first; invoke a second provider only when the primary result is explicitly incomplete, uncertain, unsupported, or C/D tier. The second result is retained as a provisional typed IPA diagnostic with provenance and cannot overwrite canonical fields.

The gate deliberately requires `language="my"` and `verifier_language="my"`. The existing Khmer checkpoint `byumatrixlab/khmer-ipa` is not a Burmese model and is rejected for this adapter. No independently validated Burmese MekongPhon checkpoint or model artifact is present in this repository, and the current Burmese model/data evidence does not justify claiming one. Therefore the Burmese MekongPhon provider itself remains BLOCKED; existing Google WFST, myG2P, Epitran and Goruut candidates remain distinct language-specific diagnostics, not renamed MekongPhon.

A Burmese-specific model can be connected through the verifier callable once its immutable model revision, license, language/profile scope, typed IPA output, and independent evaluation are recorded. Until then, the gate is executable infrastructure, not a working Burmese MekongPhon model. Independent adjudicated Burmese IPA gold remains 0; accuracy is not assessed.
