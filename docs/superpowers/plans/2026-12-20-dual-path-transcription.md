# Implementation plan: dual-path Ukrainian transcription redesign

## File map

- `index.html`: top-level method navigation, shared input, separate primary result surfaces, clear intermediate-layer labels and research drawer.
- `src/web/app.js`: mode state, method-specific rendering and copy actions; preserve the independent conversion adapters.
- `src/web/styles.css` and new `src/web/redesign.css`: design tokens, hierarchy, responsive layout, method states and reduced-motion behavior.
- `system.html`, `methodology.html`: align navigation and explanatory terminology with the two paths.
- `tests/browser/dual-output-modes.spec.js`: user-visible behavior contracts for the two modes.
- `.agents/skills/`, `agent-skills/upstream/`, `.gitmodules`: pinned skills and project-local entry points.

## Tasks

### 1. Pin design and engineering skills

- Add five upstream repositories as git submodules at exact reviewed commits.
- Add project-local skill entry points and setup instructions.
- Record the design decision and this plan.
- Verify every gitlink and wrapper path points to the intended upstream skill.

### 2. Establish independent mode behavior

- Add browser tests for top-level mode selection, mode-specific results, mode switching and copy.
- Keep the shared Burmese source field.
- Move the mode selector out of the research drawer.
- Mark every result panel with its owning mode and ensure the opposite mode is hidden.
- Keep both conversion functions independent and preserve status reporting.

### 3. Replace the service visual system

- Introduce semantic tokens and a clear editorial hierarchy.
- Redesign header, method selector, input, output and research diagnostics.
- Improve small-screen layout, target sizes, focus and reduced-motion states.
- Keep the existing Vite/static architecture and CSP.

### 4. Align supporting pages

- Update system/methodology navigation and descriptions so IPA and MLCTS are described as distinct pathways.
- Preserve source citations, evidence limitations and technical detail.
- Add cross-links from each mode to its own method description and mapping table.

### 5. Verify and review

- Run `npm test`, `npm run build` and `npm run test:browser`.
- Review all mode states and the exact output/copy targets.
- Check 320px/390px layouts, keyboard operation, visible focus, 200% zoom, forced colors and reduced motion where a browser environment permits.
- Run a code/design review against the pinned skill guidance.
- Report any manual checks that could not be performed; do not claim WCAG certification.

## Execution notes

The current environment provides GitHub repository operations but no local shell/browser runtime. Therefore GitHub Actions is the executable verification surface. A successful PR workflow is required before claiming that tests or the build pass. Browser-based visual/manual checks must be explicitly reported as unverified if no rendered browser session is available.
