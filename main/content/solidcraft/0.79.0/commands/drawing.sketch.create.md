{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.sketch.create",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.sketch.create.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.sketch.create.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.sketch.create.json)

Create Sheet Sketch

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` owner ` | ` string ` | Yes | Exact sheet or view id in the open drawing, as returned by drawing.inspect. |  |
| ` name ` | ` string \| null ` | No |  |  |
| ` view ` | ` integer \| null ` | No | Host Sheet tile displaying the owner's sheet; omitted in a headless session. | default: ` null `; minimum: ` 1 `; maximum: ` 9007199254740992 `; format: ` "uint64" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "name": {
      "type": [
        "string",
        "null"
      ]
    },
    "owner": {
      "description": "Exact sheet or view id in the open drawing, as returned by drawing.inspect.",
      "type": "string"
    },
    "view": {
      "default": null,
      "description": "Host Sheet tile displaying the owner's sheet; omitted in a headless session.",
      "format": "uint64",
      "maximum": 9007199254740992,
      "minimum": 1,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "owner"
  ],
  "title": "Create",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes |  |  |
| ` curves ` | ` array ` of (` string `) | Yes |  |  |
| ` dof ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` drawing ` | ` string ` | Yes |  |  |
| ` editing ` | ` boolean ` | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` points ` | ` array ` of ([` Point `](#output-json-schema-type-point)) | Yes |  |  |
| ` sheet ` | ` string ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes |  |  |
| ` solved ` | ` boolean ` | Yes |  |  |
| ` weights ` | ` not specified ` | Yes | What its lines are drawn with, as saved: \`line\` (the whole sketch's: a layer's name or a width in millimetres) and \`curves\` (each curve's own, by id); empty when each line is on the drawing's \`sketch\` layer. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` missing_parameters ` | ` array ` of (` string `) | No | Parameters its expressions name that the design doesn't have. The dimensions and points that use them keep their last sizes; give those another expression, or add the parameters again. Left out when there are none. |  |
| ` sketching_view ` | ` integer \| null ` | No | Stable host Sheet tile; distinct from the drawing view owning the geometry. | minimum: ` 0 `; format: ` "uint64" ` |
| ` view ` | ` string \| null ` | No | The view it belongs to; left out for a sheet's own sketch. |  |


### Structure: ` constraints `

- ` Array item ` — ` string `

### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` missing_parameters `

- ` Array item ` — ` string `

### Structure: ` points `

- ` Array item ` — [` Point `](#output-json-schema-type-point)

### Referenced types

#### Output JSON Schema type Point

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` fixed ` | ` boolean ` | Yes |  |  |
| ` id ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Point": {
      "properties": {
        "at": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fixed": {
          "type": "boolean"
        },
        "id": {
          "type": "string"
        }
      },
      "required": [
        "id",
        "at",
        "fixed"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "constraints": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "curves": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "dof": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "drawing": {
      "type": "string"
    },
    "editing": {
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "missing_parameters": {
      "description": "Parameters its expressions name that the design doesn't have. The dimensions and points\nthat use them keep their last sizes; give those another expression, or add the parameters\nagain. Left out when there are none.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "name": {
      "type": "string"
    },
    "points": {
      "items": {
        "$ref": "#/$defs/Point"
      },
      "type": "array"
    },
    "sheet": {
      "type": "string"
    },
    "sketch": {
      "type": "string"
    },
    "sketching_view": {
      "description": "Stable host Sheet tile; distinct from the drawing view owning the geometry.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "solved": {
      "type": "boolean"
    },
    "view": {
      "description": "The view it belongs to; left out for a sheet's own sketch.",
      "type": [
        "string",
        "null"
      ]
    },
    "weights": {
      "description": "What its lines are drawn with, as saved: `line` (the whole sketch's: a layer's name or a\nwidth in millimetres) and `curves` (each curve's own, by id); empty when each line is on the\ndrawing's `sketch` layer."
    }
  },
  "required": [
    "drawing",
    "sheet",
    "sketch",
    "name",
    "editing",
    "solved",
    "dof",
    "points",
    "curves",
    "constraints",
    "weights"
  ],
  "title": "Reading",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
owner: exact sheet or drawing-view id in the open drawing; name?: text; view?: open Sheet tile displaying the owner's sheet. Hosted calls default to the focused or most recent matching Sheet tile and return sketching_view; headless calls omit view and have no tile owner. Creates and enters one sketch: a sheet's in paper XY millimetres, a drawing view's in model millimetres in its plane; one drawing undo step.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "sketch",
  "id": "drawing.sketch.create",
  "label": "Create Sheet Sketch",
  "panel": "",
  "params": "owner: exact sheet or drawing-view id in the open drawing; name?: text; view?: open Sheet tile displaying the owner's sheet. Hosted calls default to the focused or most recent matching Sheet tile and return sketching_view; headless calls omit view and have no tile owner. Creates and enters one sketch: a sheet's in paper XY millimetres, a drawing view's in model millimetres in its plane; one drawing undo step.",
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
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | output: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
