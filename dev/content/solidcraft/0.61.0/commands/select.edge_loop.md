{
  "referenceBackend": "solidcraft",
  "referenceCategory": "select",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "select.edge_loop",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/select.edge_loop.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/select.edge_loop.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/select.edge_loop.json)

## Input JSON Schema

Select the closed loop of edges around a face that holds one edge (#18094): the edges of that face's boundary loop, read from the body's exact topology, not from its mesh. \`body\` and \`edge\` name the edge together; without them, the last selected edge. \`face\` says which of the edge's faces gives the loop. Without it, a flat face comes before a curved one (a fillet or a hole's wall), then a face with more than one loop (the edge bounds a pocket, a hole or a boss on it), then the face with the lowest index. The loop follows the face, so a vertex where three or more edges meet does not make the choice ambiguous. A mesh body has no edge loops and is refused. Not an undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` add ` | ` boolean \| null ` | No | Add the loop to the current selection instead of replacing it. Default: false. |  |
| ` body ` | ` string \| null ` | No | The name of a body in the design. Given with \`edge\`; default: the body of the last selected edge. |  |
| ` edge ` | ` integer \| null ` | No | The index of an edge of that body. Given with \`body\`; default: the last selected edge. | minimum: ` 0 `; format: ` "uint" ` |
| ` face ` | ` integer \| null ` | No | The index of the face whose loop is selected: one of the edge's faces. | minimum: ` 0 `; format: ` "uint" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Select the closed loop of edges around a face that holds one edge (#18094): the edges of that\nface's boundary loop, read from the body's exact topology, not from its mesh. `body` and `edge`\nname the edge together; without them, the last selected edge. `face` says which of the edge's\nfaces gives the loop. Without it, a flat face comes before a curved one (a fillet or a hole's\nwall), then a face with more than one loop (the edge bounds a pocket, a hole or a boss on it),\nthen the face with the lowest index. The loop follows the face, so a vertex where three or more\nedges meet does not make the choice ambiguous. A mesh body has no edge loops and is refused.\nNot an undo step.",
  "properties": {
    "add": {
      "description": "Add the loop to the current selection instead of replacing it. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "body": {
      "description": "The name of a body in the design. Given with `edge`; default: the body of the last selected edge.",
      "type": [
        "string",
        "null"
      ]
    },
    "edge": {
      "description": "The index of an edge of that body. Given with `body`; default: the last selected edge.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "face": {
      "description": "The index of the face whose loop is selected: one of the edge's faces.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "title": "EdgeLoopParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`select.edge\_loop\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` edges ` | ` array ` of (` integer `) | Yes | The loop's edges, in the order the loop runs, each once. |  |
| ` face ` | ` integer ` | Yes | The face whose loop was selected. | minimum: ` 0 `; format: ` "uint" ` |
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
  "description": "What `select.edge_loop` returns.",
  "properties": {
    "edges": {
      "description": "The loop's edges, in the order the loop runs, each once.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "face": {
      "description": "The face whose loop was selected.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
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
    "selected",
    "face",
    "edges"
  ],
  "title": "EdgeLoopResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body?: world body name and edge?: edge index, together (default: the last selected edge), face?: which of the edge's faces, add?: bool → selects the closed loop of edges of that face that holds the edge (exact topology); without face: a flat face, then one with more than one loop, then the lowest index → selected, face, edges
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "select.edge_loop",
  "label": "Select Edge Loop",
  "panel": "",
  "params": "body?: world body name and edge?: edge index, together (default: the last selected edge), face?: which of the edge's faces, add?: bool → selects the closed loop of edges of that face that holds the edge (exact topology); without face: a flat face, then one with more than one loop, then the lowest index → selected, face, edges",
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
| [0.57.0](../../0.57.0/commands/select.edge_loop.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/select.edge_loop.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/select.edge_loop.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/select.edge_loop.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/select.edge_loop.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/select.edge_loop.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
