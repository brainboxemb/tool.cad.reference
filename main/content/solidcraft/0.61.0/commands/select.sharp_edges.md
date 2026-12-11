{
  "referenceBackend": "solidcraft",
  "referenceCategory": "select",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "select.sharp_edges",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/select.sharp_edges.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/select.sharp_edges.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/select.sharp_edges.json)

## Input JSON Schema

Select the sharp edges of solid bodies: every edge between two faces whose outward normals turn by more than \`angle\_deg\` across it somewhere along it (0 for faces that continue each other, 90 at a box's corner). The angle is measured on the faces' exact surfaces, never on the display mesh, and tangent edges (within a degree) are never selected. \`body\` names one body; without it every shown solid body is searched. Mesh bodies are left out. What it selects is \`select.set\`'s own reply. Not an undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` add ` | ` boolean \| null ` | No | Add to the current selection instead of replacing it. Default: false. | default: ` null ` |
| ` angle_deg ` | ` number \| null ` | No | The threshold in degrees, 1 to 179: an edge is selected where its faces' normals turn by more than this. Default: 30. | default: ` null `; minimum: ` 1.0 `; maximum: ` 179.0 `; format: ` "double" ` |
| ` body ` | ` string \| null ` | No | The name of a solid body in the design. Default: every shown solid body. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Select the sharp edges of solid bodies: every edge between two faces whose outward normals\nturn by more than `angle_deg` across it somewhere along it (0 for faces that continue each\nother, 90 at a box's corner). The angle is measured on the faces' exact surfaces, never on the\ndisplay mesh, and tangent edges (within a degree) are never selected. `body` names one body;\nwithout it every shown solid body is searched. Mesh bodies are left out. What it selects is\n`select.set`'s own reply. Not an undo step.",
  "properties": {
    "add": {
      "default": null,
      "description": "Add to the current selection instead of replacing it. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "angle_deg": {
      "default": null,
      "description": "The threshold in degrees, 1 to 179: an edge is selected where its faces' normals turn by\nmore than this. Default: 30.",
      "format": "double",
      "maximum": 179.0,
      "minimum": 1.0,
      "type": [
        "number",
        "null"
      ]
    },
    "body": {
      "default": null,
      "description": "The name of a solid body in the design. Default: every shown solid body.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "SharpEdgesParams",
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
angle_deg?: 1…179 (default 30), body?: solid body name (default: every shown solid body), add?: bool → selects the edges whose faces' normals turn by more than angle_deg, measured on the exact surfaces; tangent edges never
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "select.sharp_edges",
  "label": "Select Sharp Edges",
  "panel": "",
  "params": "angle_deg?: 1…179 (default 30), body?: solid body name (default: every shown solid body), add?: bool → selects the edges whose faces' normals turn by more than angle_deg, measured on the exact surfaces; tangent edges never",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/select.sharp_edges.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/select.sharp_edges.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/select.sharp_edges.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/select.sharp_edges.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/select.sharp_edges.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/select.sharp_edges.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/select.sharp_edges.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/select.sharp_edges.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/select.sharp_edges.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
