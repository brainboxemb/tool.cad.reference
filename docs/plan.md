# Development plan

## Objective

Maintain an independent, reproducible CAD API reference for developers and agents, with exact versioned native evidence, searchable documentation and reliable metadata comparisons. Runtime behavior verification and consumer integration remain separate concerns.

## 1. Repeatable capture and version maintenance — [#45](https://github.com/brainboxemb/tool.cad.reference/issues/45)

- Define a uniform version discovery, capture and verification procedure for both backends.
- Record exact runtime image and upstream provenance, verify independent captures, and report unsupported or missing native evidence.
- Produce automatic adjacent-version comparisons; qualify Mitcad comparison when a second actual version is available.

Acceptance: a new release can be added reproducibly without modifying accepted snapshots or automatically accepting unverified evidence.

## 2. Agent reference access — [#47](https://github.com/brainboxemb/tool.cad.reference/issues/47)

- Provide a compact entrypoint and a documented lookup flow for backend, version, command, schema and provenance.
- Evaluate a CLI lookup/search interface and optional MCP only where direct JSON lookup is insufficient.

Acceptance: an agent can resolve exact native command contracts without loading the complete registry or assuming geometric behavior.

## 3. Engineering reference extensions

- Add version-scoped concepts, file-format studies, examples and limitations where useful.
- Keep reproductions and evidence explicit; distinguish native declarations from verified behavior.

## 4. Consumer adoption

- Evaluate Forge and MCP-workspace integration after the reference access contract is stable.
- Treat each consumer migration as separate work in its owning repository, with compatibility verification and approval where required.

The plan contains forward work, not completion history. Use issues, PRs and Actions for implementation history and qualification. Permanent constraints are in [AGENTS.md](../AGENTS.md).
