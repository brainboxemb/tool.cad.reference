{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.auto_constrain",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.auto_constrain.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.auto_constrain.json)

Auto Constrain of a sketch

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.auto_constrain.json)

## Native command JSON Schema

Auto Constrain: adds the relations the geometry has within the tolerances (joined ends, points on curves, tangents, horizontal and vertical, parallel, perpendicular, equal, concentric, symmetric, the origin and axes), then driving dimensions with the current values for what is left free. Result: the editing commands' fields, added (by type), relations, joined, dof, summary. Its reference: model\_reference \{"command": "sketch.auto\_constrain"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.auto_constrain" ` | Yes |  |  |
| ` angle_tolerance ` | ` number ` | No | How far from level, square or parallel a direction may be (degrees, less than 45; 0.5 when left out) |  |
| ` dimensions ` | ` boolean ` | No | Phase 2: dimensions for the degrees of freedom left | default: ` true ` |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` entities ` | ` array ` of (` string `) | No | The curves and points to constrain (c3, p4); the whole sketch when left out |  |
| ` length_tolerance ` | ` number ` | No | How far apart two places may be and still count as one, and how far a point may move (mm; 0.01 when left out) |  |
| ` relations ` | ` boolean ` | No | Phase 1: the relations the geometry has | default: ` true ` |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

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
  "oneOf": [
    {
      "required": [
        "sketch"
      ]
    },
    {
      "required": [
        "drawing_sketch"
      ]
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
    "drawing_sketch": {
      "additionalProperties": false,
      "description": "In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing_sketch, not both",
      "properties": {
        "drawing": {
          "description": "The drawing by uid or name",
          "type": "string"
        },
        "sketch": {
          "description": "The sketch's number in the view (the add_drawing_sketch result's sketch)",
          "minimum": 1,
          "type": "integer"
        },
        "view": {
          "description": "The view's number on the drawing",
          "minimum": 1,
          "type": "integer"
        }
      },
      "required": [
        "drawing",
        "view",
        "sketch"
      ],
      "type": "object"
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
      "description": "The sketch (a planar sketch's uid); give either sketch or drawing_sketch, not both",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "sketch.auto_constrain",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Auto Constrain of a sketch

| Command | Fields | Notes |
|---|---|---|
| `sketch.auto_constrain` | `sketch`; `entities` (optional: the curves and points to constrain, `c3`, `p4`; the whole sketch when left out); `relations` (default true), `dimensions` (default true; not both false); `length_tolerance` (mm, greater than 0, default 0.01), `angle_tolerance` (degrees, greater than 0 and less than 45, default 0.5) | the editing commands' fields, and `added` (how many of each constraint and dimension type, `{"coincident": 4, "horizontal": 2, "length": 2}`), `relations` (constraints added plus ends joined), `joined` (curve ends that became one point), `dof` (the sketch's degrees of freedom afterwards) and `summary` (`"8 constraints, 4 dimensions; the sketch is fully constrained"`, or `"…; 4 degrees of freedom left"`) |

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

Refused: `relations` and `dimensions` both false ("sketch.auto_constrain
needs relations, dimensions or both"), a length tolerance not greater
than zero, an angle tolerance not between zero and 45 degrees.
