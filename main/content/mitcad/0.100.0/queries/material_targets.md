{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "material_targets",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/material_targets.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/material_targets.json)

Materials \> Material targets

## Native reference text

Materials > Material targets

| Query | Fields | Answer |
|---|---|---|
| `material_targets` | `component` (a uid) or `bodies` (uids) | `{component, default, source_edits, bodies, shared, mixed, bindings, overrides, source_link}` |

### Materials > Material targets

The `material_targets` query says what a Material pick on a component, or
on some bodies, changes. The application's Material menus of a component
assign the component's bodies with it, ask first when they differ, and
send a linked design's materials to its source under the Assembly policy
(`app/COMMANDS.md`, "Material on a component's bodies"). Nothing changes.

```json
{"query": "material_targets", "component": "C2"}
```
