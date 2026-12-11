{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.52.0",
  "title": "sketch.constraint.horizontal_vertical",
  "type": "reference",
  "url": "/solidcraft/0.52.0/commands/sketch.constraint.horizontal_vertical.html"
}

[Registry JSON](../../../../solidcraft/0.52.0/commands/sketch.constraint.horizontal_vertical.json) · [Exact engine.describe JSON](../../../../solidcraft/0.52.0/describe/sketch.constraint.horizontal_vertical.json)

## Input JSON Schema

Make a line horizontal or vertical, or two points level (same height) or plumb (one above the other), by \`line\` or by \`points\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` if_redundant ` | ` string \| null ` | No | \`refuse\` (in any case) refuses the call when the sketch already determines the new constraint, instead of keeping it as a redundant one (any other text keeps it). Read only when the constraint turns out redundant. | default: ` null ` |
| ` line ` | ` string ` | No | A line's id. Read when \`points\` is not a list; ignored when it is. |  |
| ` mode ` | ` string \| null ` | No | \`horizontal\` or \`vertical\` (in any case). Default, and for any other text: horizontal when the line or the two points are further apart across than up, else vertical. | default: ` null ` |
| ` points ` | ` array ` of ([` AlignPoint `](#input-json-schema-type-alignpoint)) | No | Exactly two points: ids, or a line's middle as \`\{midpoint: line\_id\}\`. When it is a list, \`line\` is ignored; anything else is ignored, as if the key were left out. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` sketch ` | [` SketchKey `](#input-json-schema-type-sketchkey) \| ` null ` | No | The sketch (default: the one being edited). |  |


### Structure: ` points `

- ` Array item ` — [` AlignPoint `](#input-json-schema-type-alignpoint)

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchKey `](#input-json-schema-type-sketchkey)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AlignPoint

` string ` \| ` object `

A sketch point by its id, or a line's middle \{"midpoint": line\_id\} (it reuses the point a Midpoint constraint ties there, or makes one).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` object `
    - ` midpoint ` — ` string ` (required in this object)

#### Input JSON Schema type SketchKey

` integer ` \| ` string `

A sketch's feature id (a whole number, 0 or more) or its name.

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "AlignPoint": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "properties": {
            "midpoint": {
              "type": "string"
            }
          },
          "required": [
            "midpoint"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point by its id, or a line's middle {\"midpoint\": line_id} (it reuses the point a Midpoint constraint ties there, or makes one)."
    },
    "SketchKey": {
      "anyOf": [
        {
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "A sketch's feature id (a whole number, 0 or more) or its name."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "line"
      ]
    },
    {
      "required": [
        "points"
      ]
    }
  ],
  "description": "Make a line horizontal or vertical, or two points level (same height) or plumb (one above the\nother), by `line` or by `points`.",
  "properties": {
    "if_redundant": {
      "default": null,
      "description": "`refuse` (in any case) refuses the call when the sketch already determines the new\nconstraint, instead of keeping it as a redundant one (any other text keeps it). Read\nonly when the constraint turns out redundant.",
      "type": [
        "string",
        "null"
      ]
    },
    "line": {
      "description": "A line's id. Read when `points` is not a list; ignored when it is.",
      "type": "string"
    },
    "mode": {
      "default": null,
      "description": "`horizontal` or `vertical` (in any case). Default, and for any other text: horizontal when\nthe line or the two points are further apart across than up, else vertical.",
      "type": [
        "string",
        "null"
      ]
    },
    "points": {
      "description": "Exactly two points: ids, or a line's middle as `{midpoint: line_id}`. When it is a list,\n`line` is ignored; anything else is ignored, as if the key were left out.",
      "items": {
        "$ref": "#/$defs/AlignPoint"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchKey"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch (default: the one being edited)."
    }
  },
  "title": "HorizontalVerticalParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.constraint.horizontal\_vertical\`, \`horizontal\`, \`vertical\`, \`parallel\`, \`perpendicular\`, \`collinear\`, \`concentric\` and \`midpoint\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraint ` | ` string ` | Yes | The new constraint's id. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` determined_by ` | ` array \| null ` | No | With \`redundant\`: the constraints that determine it, as "id (Name)". |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` redundant ` | ` boolean \| null ` | No | \`true\` when other constraints already determined it: it is kept, shown as redundant (not when \`if\_redundant\` is \`refuse\`, which refuses the call instead). Absent otherwise. |  |


### Structure: ` determined_by `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.constraint.horizontal_vertical`, `horizontal`, `vertical`, `parallel`, `perpendicular`, `collinear`,\n`concentric` and `midpoint` return.",
  "properties": {
    "constraint": {
      "description": "The new constraint's id.",
      "type": "string"
    },
    "determined_by": {
      "description": "With `redundant`: the constraints that determine it, as \"id (Name)\".",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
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
    "redundant": {
      "description": "`true` when other constraints already determined it: it is kept, shown as redundant (not\nwhen `if_redundant` is `refuse`, which refuses the call instead). Absent otherwise.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    }
  },
  "required": [
    "constraint",
    "sketch"
  ],
  "title": "ConstraintResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
line: id | points: [a, b] (point ids or {midpoint: line_id}; accepted midpoints reuse or create a point with a Midpoint constraint); mode?: horizontal|vertical
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "c_hv",
  "id": "sketch.constraint.horizontal_vertical",
  "label": "Horizontal/Vertical",
  "panel": "CONSTRAINTS",
  "params": "line: id | points: [a, b] (point ids or {midpoint: line_id}; accepted midpoints reuse or create a point with a Midpoint constraint); mode?: horizontal|vertical",
  "shortcut": null,
  "tab": "SKETCH"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/sketch.constraint.horizontal_vertical.md) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/sketch.constraint.horizontal_vertical.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.constraint.horizontal_vertical.md) | unchanged | input: modified |
| [0.54.1](../../0.54.1/commands/sketch.constraint.horizontal_vertical.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.constraint.horizontal_vertical.md) | unchanged | unchanged |
| 0.52.0 (current) | unchanged | output: modified |
| [0.50.0](../../0.50.0/commands/sketch.constraint.horizontal_vertical.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.constraint.horizontal_vertical.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.constraint.horizontal_vertical.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.constraint.horizontal_vertical.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/sketch.constraint.horizontal_vertical.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.constraint.horizontal_vertical.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
