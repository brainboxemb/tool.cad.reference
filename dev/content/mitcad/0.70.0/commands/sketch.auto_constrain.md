{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "sketch.auto_constrain",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/sketch.auto_constrain.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/sketch.auto_constrain.json)

Auto Constrain of a sketch

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/sketch.auto_constrain.json)

## Native command JSON Schema

Auto Constrain: adds the relations the geometry has within the tolerances (joined ends, points on curves, tangents, horizontal and vertical, parallel, perpendicular, equal, concentric, symmetric, the origin and axes), then driving dimensions with the current values for what is left free. Result: the editing commands' fields, added (by type), relations, joined, dof, summary. Its reference: model\_reference \{"command": "sketch.auto\_constrain"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.auto_constrain" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` angle_tolerance ` | ` number ` | No | How far from level, square or parallel a direction may be (degrees, less than 45; 0.5 when left out) |  |
| ` dimensions ` | ` boolean ` | No | Phase 2: dimensions for the degrees of freedom left | default: ` true ` |
| ` entities ` | ` array ` of (` string `) | No | The curves and points to constrain (c3, p4); the whole sketch when left out |  |
| ` length_tolerance ` | ` number ` | No | How far apart two places may be and still count as one, and how far a point may move (mm; 0.01 when left out) |  |
| ` relations ` | ` boolean ` | No | Phase 1: the relations the geometry has | default: ` true ` |


### Structure: ` entities `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.auto_constrain",
    "sketch": "F1"
  },
  {
    "cmd": "sketch.auto_constrain",
    "dimensions": false,
    "entities": [
      "c3",
      "c4"
    ],
    "length_tolerance": 0.05,
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Auto Constrain: adds the relations the geometry has within the tolerances (joined ends, points on curves, tangents, horizontal and vertical, parallel, perpendicular, equal, concentric, symmetric, the origin and axes), then driving dimensions with the current values for what is left free. Result: the editing commands' fields, added (by type), relations, joined, dof, summary. Its reference: model_reference {\"command\": \"sketch.auto_constrain\"}.",
  "examples": [
    {
      "cmd": "sketch.auto_constrain",
      "sketch": "F1"
    },
    {
      "cmd": "sketch.auto_constrain",
      "dimensions": false,
      "entities": [
        "c3",
        "c4"
      ],
      "length_tolerance": 0.05,
      "sketch": "F1"
    }
  ],
  "properties": {
    "angle_tolerance": {
      "description": "How far from level, square or parallel a direction may be (degrees, less than 45; 0.5 when left out)",
      "type": "number"
    },
    "cmd": {
      "const": "sketch.auto_constrain"
    },
    "dimensions": {
      "default": true,
      "description": "Phase 2: dimensions for the degrees of freedom left",
      "type": "boolean"
    },
    "entities": {
      "description": "The curves and points to constrain (c3, p4); the whole sketch when left out",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "length_tolerance": {
      "description": "How far apart two places may be and still count as one, and how far a point may move (mm; 0.01 when left out)",
      "type": "number"
    },
    "relations": {
      "default": true,
      "description": "Phase 1: the relations the geometry has",
      "type": "boolean"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch"
  ],
  "title": "sketch.auto_constrain",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Auto Constrain of a sketch

| Command | Fields | Notes |
|---|---|---|
| `sketch.auto_constrain` | `sketch`; `entities` (optional: the curves and points to constrain, `c3`, `p4`; the whole sketch when left out); `relations` (default true), `dimensions` (default true; not both false); `length_tolerance` (mm, default 0.01), `angle_tolerance` (degrees, greater than 0 and less than 45, default 0.5) | the editing commands' fields, and `added` (how many of each constraint and dimension type, `{"coincident": 4, "horizontal": 2, "length": 2}`), `relations` (constraints added plus ends joined), `joined` (curve ends that became one point), `dof` (the sketch's degrees of freedom afterwards) and `summary` (`"8 constraints, 4 dimensions; the sketch is fully constrained"`, or `"…; 4 degrees of freedom left"`) |

## Auto Constrain of a sketch

`sketch.auto_constrain` makes a sketch that exists (an imported DXF, a
sketch drawn without inference, one whose constraints were deleted) fully
constrained in one edit: first the relations its geometry already has,
then driving dimensions for the degrees of freedom still free. One undo
step, `Auto Constrain <sketch>`.

```json
{"cmd": "sketch.auto_constrain", "sketch": "F1"}
{"cmd": "sketch.auto_constrain", "sketch": "F1", "entities": ["c3", "c4", "c5"], "dimensions": false, "length_tolerance": 0.05}
```

**Phase 1, relations** (`relations`), in this order, the stronger first:
