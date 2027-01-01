{
  "referenceBackend": "solidcraft",
  "referenceCategory": "select",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "select.parallel_edges",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/select.parallel_edges.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/select.parallel_edges.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/select.parallel_edges.json)

## Input JSON Schema

Select every straight edge of a solid body that runs parallel to one straight edge of it (the edge itself included): four on a box. Directions are the edges' exact lines, never the mesh, and parallel means within a hundredth of a degree, either way along. \`edge\` is an edge index of \`body\`; both default to the selected edge, so the command runs with no parameters. A curved edge or a mesh body is refused. What it selects is \`select.set\`'s own reply. Not an undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string \| null ` | No | The name of a solid body in the design. Default: the body of the selected edge. | default: ` null ` |
| ` edge ` | ` integer \| null ` | No | The index of a straight edge of that body. Default: the selected edge. | default: ` null `; minimum: ` 0 `; format: ` "uint" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Select every straight edge of a solid body that runs parallel to one straight edge of it (the\nedge itself included): four on a box. Directions are the edges' exact lines, never the mesh,\nand parallel means within a hundredth of a degree, either way along. `edge` is an edge index of\n`body`; both default to the selected edge, so the command runs with no parameters. A curved\nedge or a mesh body is refused. What it selects is `select.set`'s own reply. Not an undo step.",
  "properties": {
    "body": {
      "default": null,
      "description": "The name of a solid body in the design. Default: the body of the selected edge.",
      "type": [
        "string",
        "null"
      ]
    },
    "edge": {
      "default": null,
      "description": "The index of a straight edge of that body. Default: the selected edge.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "title": "ParallelEdgesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`select.set\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` selected ` | ` integer ` | Yes | How many items are selected now. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `select.set` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "selected": {
      "description": "How many items are selected now.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "selected"
  ],
  "title": "SelectSetResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body?: solid body name, edge?: edge index; both default to the selected edge → selects the body's straight edges parallel to that straight edge (exact lines)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "select.parallel_edges",
  "label": "Select Parallel Edges",
  "panel": "",
  "params": "body?: solid body name, edge?: edge index; both default to the selected edge → selects the body's straight edges parallel to that straight edge (exact lines)",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
