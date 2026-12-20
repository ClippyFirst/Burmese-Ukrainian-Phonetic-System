# Burmese → Ukrainian — Design System

## Product identity

The service is a **Burmese-first linguistic instrument** for rendering Burmese text in Ukrainian through two independent routes: phonetic IPA adaptation and orthographic MLCTS adaptation. Its visual identity is **premium Myanmar lacquer**: dark lacquer, deep Burmese red, warm ivory and restrained aged gold.

This is a material and typographic direction, not a tourist theme. Use Burmese script and abstract geometry as genuine identity cues. Do not use sacred imagery, generic pagoda illustrations, pseudo-Burmese glyphs or decorative noise.

## Approved palette

| Role | Token | Value | Use |
|---|---|---|---|
| Lacquer shell | lacquer-black | #211918 | Hero, navigation, footer accents |
| Deep lacquer | lacquer-black-deep | #171312 | Dark surfaces |
| Burmese red | lacquer | #982C36 | Primary action, active state, IPA path |
| Deep red | lacquer-dark | #681D28 | Hover/pressed action |
| Warm ivory | paper | #EEE5D8 | Page background |
| Main surface | surface | #FFFAF1 | Input and result surfaces |
| Raised surface | surface-raised | #FFFDF7 | Cards and reading areas |
| Primary ink | ink | #211918 | Main text |
| Muted ink | muted | #756A62 | Secondary text |
| Aged gold | gold | #C3A064 | Fine borders, separators, small markers |
| Gold wash | gold-soft | #F2E7D1 | Secondary MLCTS route and metadata |
| Jade | jade | #315B50 | Limited functional status only |
| Focus | focus | #1756A5 | Keyboard focus |

Gold is a detail, not body text. Red is an action/identity accent, not a warning color. Status meaning remains textual and accessible without color.

## Visual principles

1. **Burmese identity first.** The visual language comes from lacquer craft, Burmese script and restrained geometry.
2. **A premium shell, a calm workspace.** The dark lacquer header frames a warm ivory working surface; the conversion task remains immediate and readable.
3. **Material, not ornament.** Use subtle layered borders, square seal-like marks, concentric geometry and tonal depth. Avoid heavy textures and ornamental overload.
4. **Two routes, two identities.** IPA/phonetic is keyed with Burmese red; MLCTS/orthographic uses aged gold. Their meaning is also stated in labels and explanatory text.
5. **Task before explanation.** Input and primary Ukrainian output lead. Research diagnostics remain progressively disclosed.
6. **Uncertainty stays explicit.** Preserve existing textual statuses, provenance and unsupported markers.
7. **No functional regression.** Keep all public selectors, IDs, data attributes, copy actions, local-only processing and linguistic invariants.

## Typography

- UI: system sans stack with Cyrillic and Myanmar fallbacks.
- Burmese text: Noto Sans Myanmar / Myanmar Text / system fallback.
- Hero and editorial headings: restrained serif, with a warm-gold accent on the second phrase.
- IPA: Charis SIL / Doulos SIL / DejaVu Sans / Noto Sans fallbacks with mark positioning enabled.
- Codepoints and rule IDs: monospace.
- No external fonts or network-loaded assets.

## Layout

### Service

1. Dark lacquer brand and hero shell.
2. Compact navigation integrated into the dark shell.
3. Collapsed beta notice.
4. Ivory Burmese input workspace.
5. Primary Ukrainian result.
6. Supporting IPA and MLCTS panels with distinct accent treatments.
7. Collapsed diagnostics drawer.
8. Concise methodology bridge and footer.

### Methodology

Use the same dark lacquer masthead, ivory paper surface, Burmese red section markers and gold fine rules. Tables remain locally scrollable and readable.

## Component rules

- Controls remain rectangular or subtly squared; avoid pill-heavy generic SaaS styling.
- Primary CTA uses Burmese red with strong contrast.
- Copy and secondary controls use ivory surfaces and quiet gold/ink borders.
- Result statuses are visible text, never color-only.
- Keep the Burmese input generous enough for stacked marks and Myanmar line height.
- Avoid gradients as decoration except subtle tonal depth in the lacquer shell.

## Responsive and accessibility

- Keep 44px minimum primary touch targets.
- Preserve visible 3px keyboard focus.
- Respect reduced motion.
- Preserve semantic landmarks, labels, live regions and skip navigation.
- Prevent page-level horizontal overflow at 320px and 390px.
- Do not claim WCAG conformance without manual keyboard, screen-reader, zoom/reflow and contrast review.

## QA checklist

- [ ] Burmese input remains the first obvious task.
- [ ] Ukrainian result remains the primary result.
- [ ] IPA and MLCTS remain distinct.
- [ ] Research detail is collapsed by default.
- [ ] Premium lacquer identity appears consistently across all three pages.
- [ ] No new runtime dependency, external asset or network request.
- [ ] Existing IDs, selectors, data attributes and conversion behavior remain intact.
