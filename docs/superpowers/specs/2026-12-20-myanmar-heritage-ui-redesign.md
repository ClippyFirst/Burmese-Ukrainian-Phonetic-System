# Myanmar Heritage UI/UX Redesign — Design Brief

**Status:** Approved by the repository owner for autonomous one-pass execution; visual direction refined to premium Myanmar lacquer on 2026-12-21.

## Product and audience

A Ukrainian-language browser instrument for readers, learners, translators, editors and researchers who need to convert Burmese text into a practical Ukrainian reading form while inspecting the phonetic and orthographic evidence behind the result.

## User outcome

A visitor should immediately understand where to paste Burmese text, what the primary Ukrainian result means, where IPA and MLCTS fit, and where to inspect uncertainty and research diagnostics without being overwhelmed by implementation detail.

## Design direction

Premium Myanmar lacquer × contemporary linguistic research instrument.

- Dark lacquer shell, deep Burmese red, warm ivory and restrained aged gold.
- Burmese script and abstract lacquer geometry as identity cues; no generic tourist imagery, pseudo-glyphs or sacred iconography.
- Dark header/navigation frame a light, high-legibility conversion workspace.
- IPA/phonetic route uses Burmese red; MLCTS/orthographic route uses aged gold, with textual labels retained.
- Clear hierarchy: input → Ukrainian result → IPA/MLCTS → optional research diagnostics.
- The site must remain a serious research tool, not a marketing landing page.

## Functional invariants

- Preserve all existing runtime IDs, data attributes, controls and selectors consumed by `src/web/app.js`.
- Preserve browser-local processing and the no-user-text-upload model.
- Preserve the IPA-first phonetic pipeline and the separate MLCTS orthographic route.
- Preserve provisional, analysis-dependent, unsupported and unresolved statuses.
- Preserve copy actions, example/clear controls, output-mode switch, output-detail selector, provider diagnostics and structural analysis.
- Do not introduce linguistic rules, change output values, promote provider candidates, or make accuracy claims.

## Acceptance criteria

1. The Burmese input is the first obvious task on the service page.
2. The Ukrainian practical result has the strongest result hierarchy.
3. IPA and MLCTS remain separate and clearly described.
4. Research controls are progressively disclosed and closed by default.
5. The Myanmar cultural identity is visible through premium lacquer palette, Burmese script and abstract geometry.
6. The methodology page shares the same design language.
7. At a 390px viewport, the service has no page-level horizontal overflow and primary controls remain at least 44px high.
8. Existing converter behavior and browser selectors remain intact.
9. No new runtime dependency or external asset/network request is introduced.
10. CI, build, browser tests and deployed-page smoke tests provide evidence before merge/deployment claims.

## Scope

UI presentation, content hierarchy, visual tokens, documentation and browser-level UI acceptance tests. No linguistic pipeline, generated data, benchmark, provider, or source-registry changes.
