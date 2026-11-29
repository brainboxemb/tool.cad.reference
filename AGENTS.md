# Agent entrypoint

Read docs/handoff.md, docs/plan.md, docs/modules.md, docs/website.md and the backend README before changing reference tooling. Select the exact backend version, then inspect SOURCE.md, commands.json and targeted describe evidence; use generated per-command JSON when available. Do not equate registry metadata with verified runtime behavior. Record unknowns explicitly.

Keep capture, comparison and rendering independent; preserve source snapshots byte-for-byte, never invent missing command data. New research needs version, source links, reproduction and limitations. Use issue branches from dev, squash into dev after checks; integrate dev into main with a merge commit. Generated output does not belong on source branches. Do not change Forge or runtime repositories from this project.

Install local packages with python -m pip install -r requirements.txt. Run python -m unittest discover -s modules/<owner>/tests -v for every owner and python -m cad_reference build --out build/reference (fresh output) before integration. Keep implementations under modules/<owner>/src/ and tests with their owner; no root scripts directory.

Generated output is on one branch `build`, in `main/` and `dev/` directories. Never create `build/main` or `build/dev` Git refs. Each publication replaces only its own scope, and must preserve the other scope. Pages is a separate workflow assembling the two scopes into `gh-pages` (stable at `/`, development at `/dev/`).

## Maintenance documentation

The canonical plan and handoff live on main. Handoff is a short entrypoint to governing documents and live GitHub state; the plan contains objectives, priorities and acceptance criteria, not a log. Record completion and test history in issues, pull requests and Actions.

Root README.md, AGENTS.md and docs/** are maintenance documentation, not reference build inputs. Documentation-only changes on main or dev do not trigger reference publication; docs-only PRs retain a lightweight check. Changes to reference/** (including native Markdown), site/**, modules/** or workflows remain build inputs. SOURCE_COMMIT.txt records the actual source used for a build; a later documentation-only commit does not invalidate it.
