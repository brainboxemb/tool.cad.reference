# Development plan

## 1. SolidCraft baseline
- Preserve the five Forge version trees with their original file hashes.
- Extract independent runtime capture/verification from Forge's existing module; retain explicit runtime pins.
- Generate deterministic machine-readable and Markdown command diffs, full catalogs and small per-command JSON records.
- Run offline tests and build in CI.

## 2. Capture expansion
- Inventory additional SolidCraft versions from runtime owner; capture only exact available runtime pins.
- Compare targeted engine.describe contracts separately from registry metadata, add lookup and command-level history across versions.
- Investigate Mitcad release/source capture, define coverage and native type schema, add adapter and tests.

## 3. Publication
- Use one generated build branch with main/ and dev/ scopes. Assemble one gh-pages branch separately, stable at / and development at /dev/. Start with generated HTML; refine presentation via Hugo/Hextra separately if needed.
- Keep publication separate from capture; no generated output on main/dev.
- Add controlled new-release detection; discovery does not auto-accept unverified runtime snapshots.

## 4. Research and consumers
- Add version-scoped concepts, file format studies, examples and limitations with reproductions.
- Migrate Forge and other consumers only after compatibility and access are verified.
- Evaluate CLI search and optional MCP after file-based access is stable.

Baseline offline CI passed; publication is being aligned with the CAD template under #9. Historical live capture and registry equality verification for SolidCraft 0.42.0 and 0.43.0 passed in run 46243920906. Remaining: Mitcad, typed-contract comparison, developer website and consumer integration.
