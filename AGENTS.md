# Agent entrypoint

Read docs/plan.md and the backend README before changing reference tooling. Select the exact backend version, then inspect SOURCE.md, commands.json and targeted describe evidence; use generated per-command JSON when available. Do not equate registry metadata with verified runtime behavior. Record unknowns explicitly.

Keep capture, comparison and rendering independent; preserve source snapshots byte-for-byte, never invent missing command data. New research needs version, source links, reproduction and limitations. Use issue branches from dev, squash into dev after checks; integrate dev into main with a merge commit. Generated output does not belong on source branches. Do not change Forge or runtime repositories from this project.

Run python -m unittest discover -s tests -v and python -m cad_reference build --out build/reference (fresh output) before integration.
