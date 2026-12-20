# Dual-path Ukrainian transcription interface redesign

## Intent

Make the website understandable as a practical tool rather than a research dashboard. Users must be able to choose between two fundamentally different outputs without confusing their linguistic basis:

1. **Phonetic / IPA path:** Burmese orthography → phonological analysis → canonical or explicitly provisional IPA → Ukrainian phonetic adaptation.
2. **Orthographic / romanization path:** Burmese orthography → MLCTS romanization → independent Ukrainian rendering of MLCTS.

The IPA path is pronunciation-oriented. The romanization path is orthography-oriented. Neither path is a fallback for the other.

## Users and primary outcome

A Ukrainian-speaking user enters Burmese Unicode text and receives one clearly identified Ukrainian representation with an explanation of its source and evidence status. The tool is also useful to researchers who need the intermediate IPA or MLCTS layer and diagnostic evidence.

## Goals

- Put the choice of transcription method at the top level, before results.
- Give each method its own primary Ukrainian result, intermediate representation, copy action, pipeline explanation and status.
- Keep the Burmese input shared; changing method changes the processing path and presentation, not the source text.
- Preserve uncertainty, provisional labels, unsupported markers and source evidence.
- Keep diagnostics available but visually secondary.
- Make the service usable on narrow screens, by keyboard, with screen readers and at 200% zoom.
- Use a coherent visual system informed by the five pinned external skill packs.

## Non-goals

- Do not claim an authoritative Burmese pronunciation standard or measured accuracy where the project has no adjudicated gold corpus.
- Do not infer IPA from MLCTS or MLCTS from IPA.
- Do not silently guess unsupported sequences.
- Do not replace or rewrite the phonological model merely to make the interface appear more complete.
- Do not migrate to React, Tailwind, shadcn or a server architecture for styling convenience.
- Do not claim WCAG certification from automated checks alone.

## Approaches considered

### A. Separate pages for each method

Two pages would make the conceptual distinction explicit, but duplicate input, navigation, help content and state. It also makes side-by-side understanding harder.

### B. One shared workspace with two first-class modes — selected

Keep one Burmese input and present a prominent two-option method selector. Each mode owns a distinct result surface and pipeline explanation. This preserves the common source text while making the output semantics impossible to miss. Research diagnostics remain in an optional drawer.

### C. A multi-step wizard

A wizard could teach the pipelines sequentially, but adds unnecessary steps to a simple conversion task and makes repeat use slower.

**Decision:** use approach B. It offers the clearest separation without duplicating the tool.

## Information architecture

1. Header: product identity, clear statement of purpose, local-processing assurance and concise navigation.
2. Method selector: “За вимовою (IPA)” and “За романізацією (MLCTS)”, always visible.
3. Input workspace: Burmese Unicode text, character count, sample, clear action and input guidance.
4. Result workspace:
   - IPA mode: Ukrainian phonetic rendering as the primary result; IPA as the immediately adjacent intermediate layer; status/evidence explanation; MLCTS only as optional research context.
   - MLCTS mode: Ukrainian orthographic rendering as the primary result; MLCTS as the immediately adjacent intermediate layer; mapping coverage/status and explicit source limitations.
5. Research diagnostics: collapsed by default, scoped to the active mode and never used to select a result invisibly.
6. Methodology/system documents: shared navigation and terminology consistent with the service.

## Interaction and state rules

- Initial mode: phonetic / IPA.
- Mode switch preserves input and recomputes or reveals the corresponding result.
- Copy buttons copy only the exact output identified by their labels.
- Empty input keeps the method selector usable and shows a method-neutral empty state.
- IPA uncertainty remains visible in the IPA mode; provisional provider candidates remain diagnostics.
- MLCTS conversion status remains separate: PROPOSED, PARTIAL, UNSUPPORTED or PASSTHROUGH. Unsupported segments remain bracketed.
- The romanization mode must not display an IPA result as its main output or use IPA as a fallback.
- All mode controls use native buttons and explicit accessible names/states.

## Visual direction

An editorial research instrument: restrained Myanmar heritage cues retained as a source of identity, but the old dense, nested card presentation is replaced with clear typographic hierarchy, spacious input/output zones, explicit method color/label coding, precise data tables and restrained interaction feedback. Avoid gradients, decorative icon noise, over-rounded cards and generic dashboard grids. Use semantic tokens, strong contrast, visible focus, mobile-first layouts and reduced-motion support.

## Technical constraints

- Keep the existing Vite, static HTML, CSS and vanilla ES modules.
- Preserve the existing DOM contracts consumed by `src/web/app.js` or update them in the same change.
- Keep `renderUkrainian` and `renderMlctsText` as independent adapters.
- Keep all text insertion safe via `textContent`/DOM APIs.
- Preserve local-only processing and CSP constraints.
- Keep research pages and source data available.

## Acceptance criteria

- Both methods are selectable without opening a research drawer.
- IPA mode shows the IPA-derived Ukrainian result and IPA intermediate layer; romanization result is not presented as equivalent.
- MLCTS mode shows the MLCTS-derived Ukrainian result and MLCTS intermediate layer; IPA is not presented as its source.
- Switching modes preserves input and does not overwrite either output.
- Copy actions copy the correct mode-specific Ukrainian output.
- Empty, partial, unsupported and provisional states are clearly differentiated.
- Existing parser/phonology/romanization regression tests remain valid.
- Responsive layout has no horizontal page overflow at 320px and 390px.
- Keyboard/focus semantics and reduced-motion support are retained.
- No accuracy or accessibility certification claims are introduced.
