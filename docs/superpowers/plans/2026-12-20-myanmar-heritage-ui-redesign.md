# Myanmar Heritage UI/UX Redesign Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Reorganize the Burmese converter interface around a clear input → Ukrainian result workflow, with restrained Myanmar cultural identity and preserved research depth.

**Architecture:** Keep the existing static HTML, vanilla CSS and browser JavaScript. Update the service markup and shared stylesheet without changing runtime selectors or data flow; align methodology pages and add Playwright acceptance coverage.

**Tech Stack:** HTML, CSS, vanilla JavaScript, Node test runner, Playwright.

**Spec:** `docs/superpowers/specs/2026-12-20-myanmar-heritage-ui-redesign.md`

## Global Constraints

- No runtime dependency additions.
- No external fonts, images, analytics or network requests.
- Preserve all IDs and data attributes consumed by `src/web/app.js`.
- Preserve local-only conversion and all linguistic status/provenance semantics.
- Keep IPA-first phonetic output separate from MLCTS romanization.
- Do not alter canonical linguistic data, generated browser data, providers or benchmark claims.

## Review Focus

- Myanmar input and result content at narrow widths — browser test checks no page overflow at 390px.
- Existing output selectors and data-method panels — existing converter browser suite plus new result-layer test.
- Research drawer state and controls — new collapsed-by-default test and existing drawer test.
- Methodology page shared styling and navigation — new methodology browser test.
- Keyboard/touch affordances — browser assertion for 44px primary action; manual assistive-technology review remains a separate gate.

---

### Task 1: Establish service-page hierarchy

**Files:**
- Modify: `index.html`
- Modify: `src/web/styles.css`
- Test: `tests/browser/heritage-ui.spec.js`

**Interfaces:**
- Consumes: existing IDs and data attributes from `src/web/app.js`.
- Produces: a service page with bilingual hero, input-first workspace, primary Ukrainian result, supporting IPA/MLCTS cards and a research drawer.

- [x] Preserve existing converter IDs, data attributes and controls.
- [x] Make the Ukrainian result the primary result panel.
- [x] Keep IPA and MLCTS distinct supporting panels.
- [x] Collapse beta and research explanations by default.

### Task 2: Unify Myanmar heritage design language

**Files:**
- Modify: `src/web/styles.css`
- Modify: `system.html`
- Modify: `methodology.html`
- Modify: `docs/DESIGN-SYSTEM.md`
- Modify: `docs/PRODUCT-REQUIREMENTS.md`

**Interfaces:**
- Consumes: existing static page structures.
- Produces: common palette, type hierarchy, responsive layout, focus treatment and reduced-motion behavior.

- [x] Define warm paper, lacquer, jade and brass tokens.
- [x] Use abstract geometry and Burmese script as restrained identity cues.
- [x] Keep long-form document tables scrollable within their own wrappers.
- [x] Align the legacy methodology page palette.

### Task 3: Add focused browser acceptance coverage

**Files:**
- Create: `tests/browser/heritage-ui.spec.js`

**Interfaces:**
- Consumes: the existing Playwright configuration and static pages.
- Produces: assertions for hierarchy, distinct result layers, collapsed disclosures, mobile overflow/touch size and methodology styling.

- [x] Add service hierarchy and local-processing test.
- [x] Add Ukrainian / IPA / MLCTS separation test.
- [x] Add 390px viewport overflow and touch-target test.
- [x] Add methodology page styling/navigation test.

### Task 4: Audit, verify and hand off

**Files:**
- Create: `docs/audits/current/UI-UX-AUDIT-2026-12-20.md`
- Create: this implementation plan.
- Create: `docs/superpowers/specs/2026-12-20-myanmar-heritage-ui-redesign.md`

- [x] Record source-level audit findings and evidence limitations.
- [x] Run full Python suite, build, Node tests and Playwright browser suite on the exact branch head.
- [ ] Inspect screenshots at desktop and mobile sizes (not available in this environment; do not claim visual sign-off).
- [x] Review full diff for selector regressions, accidental behavior changes and content accuracy.
- [x] Create a pull request after verification.
- [x] Confirm required test workflow checks before merge; Pages workflow status is tracked separately.
