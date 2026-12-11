# Development plan

## Objective

Maintain an independent, reproducible CAD API reference for developers and agents, with exact versioned native evidence, searchable documentation and reliable metadata comparisons. Runtime behavior verification and consumer integration remain separate concerns.

## 1. New release qualification

- When a new backend release is available in the qualified runtime, use the [candidate capture procedure](capture.md) and review the new evidence separately.
- Qualify adjacent-version Mitcad comparison when a second actual version is available. Do not invent a version or alter accepted snapshots to simulate one.

Acceptance: new accepted versions have explicit provenance and reproducible native evidence.

## 2. Engineering reference extensions

- Complete the first version-scoped engineering notes and their website publication ([#71](https://github.com/brainboxemb/tool.cad.reference/issues/71), [#73](https://github.com/brainboxemb/tool.cad.reference/issues/73)).
- Extend the reference with concrete concepts and file-format studies where the native evidence supports them. Keep reproductions, interpretation and limitations explicit.
- Propose geometry experiments as separate verification work; do not turn captured metadata into runtime guarantees.

Acceptance: published notes are traceable to an exact backend release and its native evidence, readable in Markdown, and separate from authoritative API contracts.

## 3. Reference maintenance

- Maintain the existing compact release overview, field tables, nested structure navigation and source explanations through the shared Hugo style and browser qualification.
- Address demonstrated readability or navigation defects rather than introducing a second presentation model.
- Keep Pages publication limited to the latest captured reference per backend and adjacent API changes. Preserve historical source evidence and the full local archival build.

## 4. Consumer adoption

- Evaluate Forge and MCP-workspace integration using the [direct version-scoped reference access contract](agent-reference.md). Add a new access layer only for a demonstrated consumer need.
- Treat each consumer migration as separate work in its owning repository, with compatibility verification and approval where required.

The plan contains forward work, not completion history. Use issues, PRs and Actions for implementation history and qualification. Permanent constraints are in [AGENTS.md](../AGENTS.md).
