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
- Build on build/dev and build/main; publish developer navigation via Hugo/Hextra and agent indexes via stable GitHub paths.
- Keep publication separate from capture; no generated output on main/dev.
- Add controlled new-release detection; discovery does not auto-accept unverified runtime snapshots.

## 4. Research and consumers
- Add version-scoped concepts, file format studies, examples and limitations with reproductions.
- Migrate Forge and other consumers only after compatibility and access are verified.
- Evaluate CLI search and optional MCP after file-based access is stable.

Block 1 offline CI passed. Build-branch publication is implemented in block 3; verify actual push before claiming publication. Runtime Docker capture, Mitcad capture and the website remain outstanding.
