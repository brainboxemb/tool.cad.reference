{
  "referenceBackend": "solidcraft",
  "referenceCategory": "select",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "select.boundary",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/select.boundary.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/select.boundary.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/select.boundary.json)

## Input JSON Schema

Select the edges round a set of faces (#18098), read from the body's exact topology, not from its mesh: the edges that bound exactly one face of the set. \`body\` and \`faces\` name the set; \`body\` alone means the whole body, whose boundary is its free edges (an open surface's rim; a closed solid has none). Without either, the selected faces, or else the last selected body. The boundary comes in closed loops, walked round the faces (two loops that only meet at a vertex are two). On a face set only the outer loops are selected unless \`holes\` is true: a loop is a hole when all its edges come from the faces' inner loops (a hole in a plate, the edge of an island the set leaves out), from the topology, not from geometry. Both rims of a tube are kept. A body's free edges are all selected. With \`add\`, an edge already selected stays as it was picked. A mesh body has no edge topology and is refused. Not an undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` add ` | ` boolean \| null ` | No | Add the edges to the current selection instead of replacing it. Default: false. |  |
| ` body ` | ` string \| null ` | No | The name of a body in the design. Default: the body of the selected faces, or the last selected body. |  |
| ` faces ` | ` array \| null ` | No | Face indices of that body; needs \`body\`. Default with \`body\`: every face, so its free edges. |  |
| ` holes ` | ` boolean \| null ` | No | Also select the loops round holes and islands of a face set. Default: false. |  |


### Structure: ` faces `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Select the edges round a set of faces (#18098), read from the body's exact topology, not from\nits mesh: the edges that bound exactly one face of the set. `body` and `faces` name the set;\n`body` alone means the whole body, whose boundary is its free edges (an open surface's rim; a\nclosed solid has none). Without either, the selected faces, or else the last selected body.\nThe boundary comes in closed loops, walked round the faces (two loops that only meet at a\nvertex are two). On a face set only the outer loops are selected unless `holes` is true: a\nloop is a hole when all its edges come from the faces' inner loops (a hole in a plate, the\nedge of an island the set leaves out), from the topology, not from geometry. Both rims of a\ntube are kept. A body's free edges are all selected. With `add`, an edge already selected\nstays as it was picked. A mesh body has no edge topology and is refused. Not an undo step.",
  "properties": {
    "add": {
      "description": "Add the edges to the current selection instead of replacing it. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "body": {
      "description": "The name of a body in the design. Default: the body of the selected faces, or the last selected body.",
      "type": [
        "string",
        "null"
      ]
    },
    "faces": {
      "description": "Face indices of that body; needs `body`. Default with `body`: every face, so its free edges.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "holes": {
      "description": "Also select the loops round holes and islands of a face set. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "BoundaryParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`select.boundary\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body whose edges were selected. |  |
| ` edges ` | ` array ` of (` integer `) | Yes | The selected edges, loop by loop. |  |
| ` holes_left ` | ` integer ` | Yes | How many loops were left out as holes (0 with \`holes: true\`). | minimum: ` 0 `; format: ` "uint" ` |
| ` loops ` | ` integer ` | Yes | How many closed loops were selected. | minimum: ` 0 `; format: ` "uint" ` |
| ` selected ` | ` integer ` | Yes | How many items are selected now. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` edges `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `select.boundary` returns.",
  "properties": {
    "body": {
      "description": "The body whose edges were selected.",
      "type": "string"
    },
    "edges": {
      "description": "The selected edges, loop by loop.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "holes_left": {
      "description": "How many loops were left out as holes (0 with `holes: true`).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "loops": {
      "description": "How many closed loops were selected.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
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
    "selected",
    "body",
    "edges",
    "loops",
    "holes_left"
  ],
  "title": "BoundaryResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body?: world body name, faces?: face indices of it (default: the selected faces, else the last selected body), holes?: bool, add?: bool → selects the edges that bound exactly one face of the set (exact topology), outer loops only unless holes (a hole: a walk of the faces' inner loops only); a body alone gives its free edges → selected, body, edges, loops, holes_left
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "select.boundary",
  "label": "Select Boundary",
  "panel": "",
  "params": "body?: world body name, faces?: face indices of it (default: the selected faces, else the last selected body), holes?: bool, add?: bool → selects the edges that bound exactly one face of the set (exact topology), outer loops only unless holes (a hole: a walk of the faces' inner loops only); a body alone gives its free edges → selected, body, edges, loops, holes_left",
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
| [0.57.0](../../0.57.0/commands/select.boundary.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/select.boundary.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/select.boundary.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/select.boundary.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/select.boundary.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/select.boundary.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
