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

## Completed: website layout qualification (#27, #30)
- Hextra theme and exact route preservation; tune API catalogs and typed field views before promotion.
- Browser checks and screenshot evidence at desktop and mobile sizes; retain full native JSON.

## Current: architecture correction (#34)
- Python module ownership: PR #35 merged to dev, green.
- Native Markdown build content and source-pinned Hugo assembly: PR #36 under qualification. Preserve current Pages until both scopes qualify.
- See docs/handoff.md for resumption instructions and live-state checks.

## Follow-up
- Improve website presentation (Hugo/Hextra where useful), navigation and per-command cross-version history; no hand-authored duplicate API catalog.
- Add controlled new-release detection and repeatable capture/verification for new runtime versions; discovery does not auto-accept unverified snapshots.
- Add version-scoped concepts, file format studies, examples and limitations with reproductions.
- Migrate Forge and other consumers only after compatibility and access are verified.
- Evaluate CLI search and optional MCP after file-based access is stable.

Historical SolidCraft registry verification: run 46243920906; full current describe: run 46245480472; historical describe: run 46246594154. These are capture evidence, not proof of runtime behavior for each operation.
