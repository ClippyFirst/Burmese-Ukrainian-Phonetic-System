# Burmese full-coverage IPA pipeline — design

Date: 2026-12-20

## Intent

Advance the repository from a conservative partial phonology prototype toward a complete, inspectable Burmese orthography-to-IPA pipeline, then adapt only typed IPA through the existing Ukrainian adapter. The system must distinguish recognition coverage, pronunciation inference, evidence strength, and target-language rendering.

## Goals

- Recognize and preserve the Myanmar-script material the parser claims to support, including combinations and malformed sequences.
- Derive pronunciation candidates from explicit source-backed project rules and independently attributed external G2P engines.
- Preserve raw provider output, model/version/hash, normalization, syllable alignment, profile and unresolved features.
- Compare candidates by phonetic dimensions instead of blindly selecting a provider or collapsing disagreement.
- Keep Python and browser behavior aligned through shared fixtures and a shared result contract.
- Expand canonical IPA only where evidence supports the relevant variety, context and transcription convention.
- Route canonical or provisional IPA through the existing IPA-to-Ukrainian adapter; never derive Ukrainian output directly from Myanmar graphemes.

## Non-goals

- Claim universal coverage of every Myanmar Unicode code point or every theoretically possible sequence.
- Treat Unicode recognition, orthographic inventories, romanization or raw model output as pronunciation evidence.
- Claim accuracy without independent profile-matched, adjudicated IPA gold.
- Silently choose one dialect, prosodic analysis or disputed phonetic value.
- Add a mandatory network service or transmit user input to an external provider.
- Copy or redistribute third-party dictionaries, models or assets without item-level rights review.

## Existing system and constraints

The canonical path is Myanmar Unicode → normalization → graphemic/syllable structure → Burmese phonology → typed IPA → completeness/profile gate → Ukrainian IPA adapter → practical Ukrainian orthography. The MLCTS orthographic route remains separate.

Existing candidate sources include Epitran 1.35.3, Google's pinned Burmese Thrax/OpenFst model, Goruut, and myG2P-derived CRF/dictionary outputs. They have different conventions and provenance; myG2P material is CC BY-NC-SA 4.0 restricted. Epitone 0.1.0 is a new MIT-declared PyPI candidate whose wheel and sdist have no provenance attestations and whose source implementation has not yet been independently inspected. Its output must remain diagnostic until audited.

The repository's current independent adjudicated Burmese IPA gold count is zero. Therefore accuracy remains NOT_ASSESSED. External engine agreement is corroboration only, not gold.

## Approaches considered

1. **Replace the project rules with one external engine.** Rejected: current Burmese support is partial or conventionally incompatible, and candidates disagree.
2. **Let every provider vote and select a majority string.** Rejected: providers are not necessarily independent, can share training sources, and may encode different tone/phonation conventions.
3. **Evidence-gated hybrid pipeline (selected).** Keep the project parser and source registries canonical; run pinned external engines as attributed candidates; compare segmental, prosodic and structural dimensions; promote only profile-matched, source-supported or independently adjudicated results. This reuses existing modules and minimizes new dependencies.

## Output contract

Every input unit must be represented, passed through unchanged where appropriate, or explicitly marked unsupported/uncertain. Each IPA candidate carries provider identity, version/revision, artifact hashes, notation, profile, completeness, syllable alignment, raw output, normalized output and unresolved features. A candidate may be adapted to Ukrainian for preview, but its provisional status must remain visible. Canonical IPA is never overwritten by an external candidate without the project's promotion gate.

## Acceptance criteria

- Structural coverage is measured separately from phonetic coverage.
- All recognized source units and combinations have an explicit parse status.
- Every enabled phonological rule has source locator, environment, positive/negative tests and profile scope.
- Python/browser shared fixtures agree for all declared supported cases.
- Provider errors, unknown graphemes, mixed script, punctuation, numerals and malformed input never cause silent text loss.
- Independent gold is separately curated, double-annotated and adjudicated; only a frozen held-out split can support accuracy claims.
- All third-party dependencies and assets have pinned versions/hashes and reviewed license/provenance.

## First deliverable

Run an isolated, reproducible Epitone 0.1.0 diagnostic against the repository's structural Burmese probes. Preserve raw output and provenance, never score the probes as gold, and do not add Epitone as a core dependency. Use the result to decide whether a deeper source audit and optional provider adapter are justified.

## Implementation decisions

- The existing Python and browser pipelines remain authoritative; no new production provider is enabled by this first deliverable.
- Epitone runs only in an isolated, read-only GitHub Actions job with a pinned wheel hash, no repository secrets and no external user input.
- The benchmark report explicitly records zero eligible gold and null accuracy.
- Later phases can be split into independently testable milestones: provider audit/integration, structural coverage, evidence-backed phonology, cross-runtime parity, and independent gold acquisition.
