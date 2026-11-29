# Handoff — CAD reference

Use this document as the entry point, not as a substitute for live GitHub state.

You are continuing brainboxemb/tool.cad.reference, the independent versioned CAD API evidence and reference project. Do not modify Forge, the runtime, or other consumer repositories from this project.

## Start here

1. Inspect open issues, pull requests, branches and latest Actions conclusions.
2. Read AGENTS.md and docs/plan.md on main; read the current work branch's docs/modules.md and docs/website.md for the architecture under qualification.
3. Check the actual source and generated build scopes; do not assume that a merged source change is already published.

## Invariants

- Immutable native capture evidence, exact version/provenance, explicit lookup gaps and null schemas. No invented API data.
- Six owned Python modules under modules/<owner>/ with pyproject.toml, src and tests; no root scripts directory.
- Source branches own generators and site templates. Shared build branch has main/ and dev/ scopes. Retain existing backend/version machine JSON paths.
- Target architecture: generate ordinary Markdown in content/ and small metadata in data/ during reference build; no Python HTML presentation. Hugo/Hextra owns HTML and layout. Each Pages scope uses the source commit recorded by SOURCE_COMMIT.txt. Only gh-pages holds rendered site HTML.
- Work on issue branches from dev; squash into dev after checks; merge dev into main with a merge commit. Preserve existing published site on incompatible format transitions. Plan and handoff on main are authoritative checkpoints; update them after verified milestones.

## Checkpoint — 2026-11-29

- Native SolidCraft 0.42.0 through 0.50.0 (six releases) and Mitcad 0.70.0 captures and diffs are available. Mitcad has seven native lookup gaps and only one qualified version.
- PR #35 modularization merged to dev at d2b903392be82e6ea2e9bab32dc8dfe2603c65fb; complete CI green (46258502003). Main is still the previous architecture unless live refs show otherwise.
- Current work: #34, PR #36, issue/34-markdown-generation. Markdown generator, removal of Python HTML renderers, source-pinned Hugo assembly and format dispatch guards implemented there, not yet qualified. Initial CI 46261580857 failed due to a test calling removed schema_diff_html; fix and rerun. Check latest run instead of relying on this snapshot.
- Next: qualify full native build, all route and byte checks, Chromium desktop/mobile, inspect screenshots and verify links. Merge only green PR; promote dev to main after qualification; verify both build scopes and actual gh-pages publication. During transition old site must remain available.
- Follow-up after #34: maintainable layout/navigation tuning, repeatable capture for new versions, compact agent entrypoint. Consumer migrations require separate scope and verification.

## Commands (new module layout)

Run from repository root after installing local packages:
```sh
python -m pip install -r requirements.txt
for owner in solidcraft mitcad comparison reference publication pages; do
  python -m unittest discover -s modules/$owner/tests -v
done
python -m cad_reference build --out build/reference
```
For the full Pages/browser qualification, use the reference workflow and docs/website.md. Do not bypass failing tests or publish from an issue branch.
