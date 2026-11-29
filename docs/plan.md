# Development plan

## Completed
- Six SolidCraft registries: 0.42.0, 0.43.0, 0.45.0, 0.48.1, 0.49.0, 0.50.0. Preserve original Forge files and native capture provenance.
- Full engine.describe capture for all six, each independently re-read for equality; retained null fields.
- Deterministic registry and input/output schema diffs, full registries, per-command machine JSON and readable HTML.
- Shared build branch with main/ and dev/ scopes; separate gh-pages assembly and Pages deployment.

## Completed: Mitcad (#7)
- Inspect the pinned 0.70.0 runtime's MCP reference resource, tools/list and upstream command/type sources.
- Capture exact native machine data with provenance and explicit coverage; distinguish native declarations from tested contracts.
- Add a dedicated adapter and tests; reuse shared views only where data contracts fit.
- Generate developer and agent views and version diffs once comparable evidence exists.

## Completed: website layout qualification (#27, #30, #32)
- Hextra theme and exact route preservation; tune API catalogs and typed field views before promotion.
- Browser checks and screenshot evidence at desktop and mobile sizes; retain full native JSON.

## Current: Markdown and module architecture (#34)
- Phase 1: owned Python packages and tests; preserve current output.
- Phase 2: generate plain Markdown + structured metadata into build scopes; preserve existing native data routes; remove Python HTML renderers.
- Phase 3: Hugo assembles matching main/dev source templates and corresponding build scopes; qualify full routes and browser interactions before promotion.

## Follow-up
- Improve website presentation (Hugo/Hextra where useful), navigation and per-command cross-version history; no hand-authored duplicate API catalog.
- Add controlled new-release detection and repeatable capture/verification for new runtime versions; discovery does not auto-accept unverified snapshots.
- Add version-scoped concepts, file format studies, examples and limitations with reproductions.
- Migrate Forge and other consumers only after compatibility and access are verified.
- Evaluate CLI search and optional MCP after file-based access is stable.

Historical SolidCraft registry verification: run 46243920906; full current describe: run 46245480472; historical describe: run 46246594154. These are capture evidence, not proof of runtime behavior for each operation.
