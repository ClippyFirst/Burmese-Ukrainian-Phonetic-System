# Burmese → Ukrainian — Design System

## Product identity

The interface is a **linguistic reference instrument**: a calm, precise workspace for converting Burmese text into a practical Ukrainian reading form while keeping phonetic evidence and uncertainty inspectable.

The visual concept is **Myanmar lacquerware × contemporary research instrument**. It uses restrained material cues associated with Burmese craft and architecture—dark lacquer, warm paper, jade, aged brass, ornamental geometry and Burmese script—without turning the product into a tourism poster or using sacred imagery as decoration.

## Visual principles

1. **Task before explanation.** The input is the first obvious action. The Ukrainian practical output is the primary result.
2. **Evidence in layers.** IPA and MLCTS remain visible as supporting representations. Provider diagnostics and structural detail are progressively disclosed.
3. **Calm, not sterile.** Warm paper, ink-like surfaces and restrained metallic accents create a tactile identity without sacrificing legibility.
4. **Culture as material, not costume.** Use abstract lacquer geometry, Burmese script as a typographic accent, and restrained architectural references. Do not use flag stripes as a background, generic pagoda clip art, Buddha imagery, or ornamental noise.
5. **Uncertainty stays explicit.** Status labels remain textual; color is supplementary and never the only signal.
6. **No functional regression.** Preserve every public selector, ID, data attribute, copy action, result layer, research control and local-only behavior.

## Color tokens

| Role | Token | Value | Use |
|---|---|---|---|
| Page | paper | #F5F0E6 | Warm paper background |
| Main surface | surface | #FFFDF8 | Input, cards and document surfaces |
| Ink | ink | #292521 | Primary text |
| Muted | muted | #706960 | Secondary text |
| Divider | line | #DED5C6 | Quiet borders |
| Strong divider | line-strong | #C9BBA6 | Inputs and structural boundaries |
| Lacquer | lacquer | #963B32 | Main action, key accent |
| Deep lacquer | lacquer-dark | #702C28 | Hover/pressed primary action |
| Jade | jade | #315F55 | Local processing, stable/secondary signals |
| Jade soft | jade-soft | #EAF0E9 | Supporting status surface |
| Brass | gold | #B78B48 | Fine identity details and markers |
| Brass soft | gold-soft | #F4EAD6 | Number markers and provisional context |
| Warning | warning | #865B27 | Cautionary text |
| Warning surface | warning-soft | #FBF3E4 | Cautionary context |
| Danger | danger | #983D38 | Error/attention |
| Danger surface | danger-soft | #FBEFEC | Error/attention background |
| Focus | focus | #2459A6 | Visible keyboard focus |

The palette is inspired by lacquer, jade, warm paper and brass. It does not reproduce the national flag as a large decorative field. The Myanmar national colors remain part of the product context, but are not used as a competing traffic-light UI palette.

## Typography

- UI: system sans stack with Cyrillic and Myanmar fallbacks.
- Burmese input and display: `"Noto Sans Myanmar", "Myanmar Text", system-ui, sans-serif`.
- Hero and editorial headings: Georgia / Times serif, medium weight, restrained italic lacquer accent.
- IPA: Charis SIL / Doulos SIL / DejaVu Sans / Noto Sans fallbacks with mark positioning enabled.
- Codepoints and rule IDs: monospace.
- Avoid display fonts, excessive uppercase, condensed UI text and decorative script fonts.

## Layout and hierarchy

### Service page

1. Compact bilingual brand and local-processing indicator.
2. Editorial hero with one clear product promise and restrained Burmese visual motif.
3. Simple navigation: Transcriber, Methodology, Source code.
4. Collapsed research-beta notice.
5. Prominent input workspace and character count.
6. Primary Ukrainian result.
7. Supporting IPA and MLCTS cards.
8. Collapsed research drawer for provider diagnostics, output-level control and structural analysis.
9. Short methodology reminder and footer.

### Methodology page

Use the same shell, typography, paper/ink palette, navigation and restrained accent language. Long-form tables remain readable, horizontally scrollable only when necessary, and semantically structured.

## Component rules

### Input workspace
- Burmese textarea is visually dominant and immediately discoverable.
- Keep source text editable and visible; never clear or normalize the user's visible text as a side effect.
- Primary action is visually distinct; clear remains secondary.
- Local processing statement is factual and near the input.

### Primary result
- The Ukrainian result receives the strongest visual emphasis.
- Keep copy action adjacent to its label.
- Preserve status and explanation directly below the result.

### Supporting results
- IPA and MLCTS are separate cards with independent copy actions.
- Never label MLCTS as phonetic output or use it as an IPA fallback.

### Research disclosure
- Closed by default.
- Contains output mode, output detail level, provider diagnostics, Ukrainian-by-romanization route and structural segmentation.
- Provider candidates remain explicitly provisional and separate from the canonical output.

### Status
- Keep the project's existing textual vocabulary and provenance.
- Color is an additional cue only.
- Do not imply linguistic accuracy from successful execution.

## Responsive behavior

- Desktop content max width: 1160px.
- Tablet: hero illustration moves out of the way before the input becomes cramped.
- Mobile: 14px page gutters, one-column result cards, wrapped controls, no horizontal page overflow.
- Input remains comfortable for Myanmar script; copy controls remain reachable.
- Scientific tables may scroll inside their own wrapper, never the entire page.

## Accessibility and motion

- Semantic landmarks, native controls and labels.
- Visible focus with a 3px outline and offset.
- Preserve skip link, live region and status semantics.
- Minimum 44px control height for primary touch targets.
- Respect `prefers-reduced-motion`.
- Maintain readable contrast; do not rely on accent color alone.
- Do not claim WCAG conformance without the manual keyboard, screen-reader, zoom/reflow and contrast review.

## QA checklist

1. Burmese input is the first obvious action.
2. The Ukrainian result is visually primary.
3. IPA and MLCTS are clearly distinguished.
4. Research detail is available but not forced on first-time users.
5. The Myanmar heritage language is visible but restrained.
6. Mobile has no page-level horizontal overflow.
7. Existing IDs, data attributes and copy controls continue to work.
8. Local-only processing and uncertainty semantics remain unchanged.
9. The interface remains understandable in forced colors / without color cues.
