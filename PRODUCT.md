# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

- Primary audience (inferred from the product's Ukrainian target and the current request): Ukrainian-speaking readers, learners and researchers who need to read, cite or compare Burmese text in Ukrainian script.
- Secondary audience (inferred): linguists and language-technology contributors who inspect IPA, MLCTS, graphemic structure and evidence provenance.

These audience descriptions are working hypotheses; the repository contains no user-research or analytics evidence confirming their relative size.

## Product Purpose

A browser-based research and practical transcription tool that accepts Burmese Unicode text and exposes two distinct Ukrainian representations:
- a pronunciation-oriented path that analyzes Burmese phonology, produces an evidence-gated IPA layer, and adapts that IPA into Ukrainian;
- an orthography-oriented path that produces MLCTS romanization and maps that romanization through a separate Ukrainian correspondence system.

Success means that users can choose the intended method, understand what the result represents, copy the correct output, and see uncertainty rather than being given unsupported certainty.

## Positioning

The product's defining mechanism is the explicit separation of phonetic IPA-first adaptation from orthographic MLCTS romanization-to-Ukrainian adaptation. The paths have separate adapters, provenance and status handling; neither path is a fallback for the other. This distinction is documented in README.md and implemented in src/web/app.js, src/web/ukrainian-adapter.js and src/web/romanization-ukrainian.js.

## Operating Context

Users paste or type Burmese Unicode text, inspect Ukrainian output and (when useful) its intermediate IPA or MLCTS form, then copy it into notes, research, learning materials or other documents. The application is a browser tool, not a Burmese translator; it transcribes/represents text and does not translate its meaning.

## Capabilities and Constraints

- The public client is a Vite-built static web application using semantic HTML, CSS and vanilla JavaScript modules.
- Ordinary conversion runs locally in the browser; source text is not sent to a server.
- The phonetic path uses the project's graphemic/phonological analysis, IPA adapter, and diagnostic Epitran and Google WFST candidates. Provider candidates do not vote or silently replace unresolved canonical output.
- The orthographic path uses vendored Mya2Rom 0.4.4 for MLCTS, then the project's independent MLCTS-to-Ukrainian adapter.
- Unknown or unsupported forms must remain visibly unresolved or partial. MLCTS-derived output must never fall back to IPA, and IPA-derived output must never be inferred from MLCTS.
- The project is a public beta, not an official or expert-validated standard. There is no independent expert-adjudicated IPA gold corpus and no measured linguistic accuracy claim.
- Keep the existing static/Vite architecture, local-only processing, content security policy and provenance boundaries unless a separately reviewed decision changes them.
- Do not invent pronunciations, confidence, completeness or benchmark results to make the interface look finished.

## Brand Commitments

- Existing project identity: Burmese / Myanmar script → Ukrainian practical transcription.
- The interface language and explanations are Ukrainian.
- Existing Myanmar-script identity is a confirmed recognizable product asset; exact visual styling is open to redesign.
- The product voice should be precise, transparent about evidence, and understandable to non-specialists without hiding technical terminology.

## Evidence on Hand

- README.md and docs/ARCHITECTURE.md describe the product's two separate runtime routes and their trust boundaries.
- src/web/app.js orchestrates the browser experience.
- src/web/ukrainian-adapter.js implements the IPA-to-Ukrainian adaptation.
- src/web/romanization-ukrainian.js implements the MLCTS-to-Ukrainian adaptation.
- docs/BETA-RELEASE-POLICY.md records the public-beta limitations.
- No independent expert-adjudicated IPA gold corpus, measured linguistic accuracy, user testimonials or user-research findings are currently claimed.

## Product Principles

1. Keep phonetic and orthographic methods distinct and name their inputs and outputs plainly.
2. Show the evidence status next to the result; never conceal uncertainty.
3. Prefer a correct partial result over a complete-looking guess.
4. Keep user text local to the browser.
5. Make the common conversion task immediate; put research detail behind deliberate disclosure.

## Accessibility & Inclusion

The service should support keyboard-only operation, visible focus, semantic labels, screen-reader announcements for result changes, responsive reflow at narrow widths and reduced-motion preferences. These are implementation requirements, not a claim of WCAG conformance; manual assistive-technology verification remains necessary.
