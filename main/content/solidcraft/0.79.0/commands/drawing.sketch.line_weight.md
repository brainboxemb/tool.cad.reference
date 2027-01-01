{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.sketch.line_weight",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.sketch.line_weight.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.sketch.line_weight.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.sketch.line_weight.json)

## Input JSON Schema

What a sheet sketch's lines, or some of them, are drawn with (#25625).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` line ` | ` not specified ` | Yes | A layer's name (\`visible\`, \`hidden\`, \`tangent\`, \`centre\`, \`dimension\`, \`section\_line\`, \`hatching\`, \`section\_outline\`, \`sketch\`), a width in millimetres from 0.05 to 2.11, text with \`mm\`, \`in\` or \`"\`, or \`null\`: the curves follow the sketch's choice again, the sketch the \`sketch\` layer. |  |
| ` sketch ` | ` string ` | Yes | Exact encoded sketch id in the open drawing. |  |
| ` curves ` | ` array \| null ` | No | Its curves' local ids (drawing.sketch.inspect's \`curves\`); none for the whole sketch. | default: ` null ` |


### Structure: ` curves `

- ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What a sheet sketch's lines, or some of them, are drawn with (#25625).",
  "properties": {
    "curves": {
      "default": null,
      "description": "Its curves' local ids (drawing.sketch.inspect's `curves`); none for the whole sketch.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "line": {
      "description": "A layer's name (`visible`, `hidden`, `tangent`, `centre`, `dimension`, `section_line`,\n`hatching`, `section_outline`, `sketch`), a width in millimetres from 0.05 to 2.11, text with `mm`, `in` or `\"`,\nor `null`: the curves follow the sketch's choice again, the sketch the `sketch` layer."
    },
    "sketch": {
      "description": "Exact encoded sketch id in the open drawing.",
      "type": "string"
    }
  },
  "required": [
    "sketch",
    "line"
  ],
  "title": "LineWeight",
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
sketch: exact encoded sketch id in the open drawing, not being edited and not part of its sheet's format; curves?: [local curve ids] (none: the whole sketch); line: a layer's name (visible, hidden, tangent, centre, dimension, section_line, hatching, section_outline, sketch: drawn as the drawing's weight for it), a width of its own (a number of millimetres from 0.05 to 2.11, or text such as "0.014 in"), or null (a curve follows the sketch again, the sketch the drawing's sketch layer). A curve's own choice wins over the sketch's. → the sketch's reading. One drawing undo step, none when nothing changes.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "settings",
  "id": "drawing.sketch.line_weight",
  "label": "Sketch Line Weight",
  "panel": "",
  "params": "sketch: exact encoded sketch id in the open drawing, not being edited and not part of its sheet's format; curves?: [local curve ids] (none: the whole sketch); line: a layer's name (visible, hidden, tangent, centre, dimension, section_line, hatching, section_outline, sketch: drawn as the drawing's weight for it), a width of its own (a number of millimetres from 0.05 to 2.11, or text such as \"0.014 in\"), or null (a curve follows the sketch again, the sketch the drawing's sketch layer). A curve's own choice wins over the sketch's. → the sketch's reading. One drawing undo step, none when nothing changes.",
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
| 0.79.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
