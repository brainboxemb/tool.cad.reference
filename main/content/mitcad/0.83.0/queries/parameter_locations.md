{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "parameter_locations",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/parameter_locations.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/parameter_locations.json)

Parameters by model location

## Native reference text

Parameters by model location

| Query | Fields | Result |
|---|---|---|
| `parameter_locations` | | `{parameters}`: one per parameter in the parameters' order, `{name, references}` |

## Parameters by model location

GitHub mitcad/Mitcad#957: to follow shared parameters through a design,
from a place of the model or from a parameter. The `parameter_locations`
query gives every parameter's direct references at once, each dimension's
and field's with the model paths it is in, so that Edit Parameters' two
grouped views (app/COMMANDS.md, "Parameters grouped by model location or
by name") are built from one answer. It only reads: no undo step, no
recompute.

```json
{"query": "parameter_locations"}
→ {"parameters": [{"name": "width", "references": [
     {"kind": "dimension", "owner": "Sketch1", "owner_type": "sketch",
      "field": "length", "slot": "dimensions[k3].length", "parameter": "d1",
      "own": true, "expression": "width", "component": "Peg",
      "paths": [[{"kind": "sketch", "uid": "F1", "name": "Sketch1", "occurrence": "O1/O2", "feature": "F1"},
                 {"kind": "feature", "uid": "F2", "name": "Extrude1", "occurrence": "O1/O2", "feature": "F2"},
                 {"kind": "body", "uid": "F2.b0", "name": "Pin", "occurrence": "O1/O2", "feature": "F2"},
                 {"kind": "component", "uid": "C2", "name": "Peg:1", "occurrence": "O1/O2"},
                 {"kind": "component", "uid": "C1", "name": "Asm:1", "occurrence": "O1"}]]},
     {"kind": "formula", "parameter": "depth", "expression": "width / 2", "paths": []}]},
   {"name": "free", "references": []}]}
```

Code: `core/model/src/document/parameter_locations.rs`
(`Document::parameter_locations`, the paths from
`DocState::sketches_used_by`, the results' change heads and
`Assembly::paths_to`; the uses' words shared with `parameter_uses.rs`),
`core/model-api/src/parameter_locations.rs`. Tests:
`core/model-tests/api/src/parameter_locations_3255_tests.rs` (a nested
design: a sketch dimension in a component placed under two parents, a
field on another component's body, a construction plane without a sketch
or a body, a formula, a parameter used only by another formula, an unused
one, a model parameter's own place and its use in a formula, nothing
changed).
