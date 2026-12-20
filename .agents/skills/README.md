# Project UI/UX and engineering skills

This repository pins the upstream skill packs as Git submodules. Initialize them after cloning:

```bash
git submodule update --init --recursive
```

Skill entry points live in `.agents/skills/*/SKILL.md`. Each entry points to the upstream workflow in `agent-skills/upstream/`; read and follow the upstream `SKILL.md` and its referenced files before making design or frontend changes.

## Installed sources

| Pack | Pinned source | Intended use |
|---|---|---|
| UI UX Pro Max | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Design-system research, visual direction, UX and accessibility rules |
| Impeccable | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | New visual world, critique, layout, typography, polish, responsive and motion audits |
| Emil Kowalski Skills | [emilkowalski/skills](https://github.com/emilkowalski/skills) | Interaction design, motion, animation performance, UI research |
| Vercel Agent Skills | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | Web interface guidelines and implementation quality |
| Addy Osmani Agent Skills | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | Frontend UI engineering, accessibility, browser testing and performance |

The gitlinks pin exact upstream commits. Update them deliberately, review upstream changes and preserve each upstream license. The packs are not copied or relicensed by this project.

## Project workflow

1. Read the project brief and `docs/superpowers/specs/` design decision.
2. Use UI UX Pro Max for the design-system direction and Impeccable for the replacement visual world and critique.
3. Use Emil's research/animation guidance only where the interaction warrants it.
4. Use Addy's frontend and accessibility workflows for implementation and audit.
5. Use Vercel's web-interface guidelines as a review checklist. React-specific rules are not applicable unless this project adopts React.
6. Keep phonetic IPA adaptation and orthographic romanization as separate pipelines, UI states and tests. Never use one as a fallback for the other.
