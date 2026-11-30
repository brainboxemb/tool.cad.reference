# Development plan

## Objective

Maintain an independent, reproducible CAD API reference for developers and agents, with exact versioned native evidence, searchable documentation and reliable metadata comparisons. Runtime behavior verification and consumer integration remain separate concerns.

## 1. Reference presentation

- Complete the field description/constraint separation ([#60](https://github.com/brainboxemb/tool.cad.reference/issues/60)) and backend source explanations ([#62](https://github.com/brainboxemb/tool.cad.reference/issues/62)).
- Review the published desktop/mobile API pages for readability, source links and precise schema semantics.

Acceptance: compact reference pages explain native sources and preserve the original contracts, without a new presentation data model.

## 2. New release qualification

- When a new backend release is available in the qualified runtime, use the [candidate capture procedure](capture.md) and review the new evidence separately.
- Qualify adjacent-version Mitcad comparison when a second actual version is available. Do not invent a version or alter accepted snapshots to simulate one.

Acceptance: new accepted versions have explicit provenance and reproducible native evidence.

## 3. Engineering reference extensions

- Add version-scoped concepts, file-format studies, examples and limitations where useful.
- Keep reproductions and evidence explicit; distinguish native declarations from verified behavior.

## 4. Consumer adoption

- Evaluate Forge and MCP-workspace integration using the [direct version-scoped reference access contract](agent-reference.md). Add a new access layer only for a demonstrated consumer need.
- Treat each consumer migration as separate work in its owning repository, with compatibility verification and approval where required.

The plan contains forward work, not completion history. Use issues, PRs and Actions for implementation history and qualification. Permanent constraints are in [AGENTS.md](../AGENTS.md).
