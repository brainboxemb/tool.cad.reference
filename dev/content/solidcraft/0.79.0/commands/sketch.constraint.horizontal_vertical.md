{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.constraint.horizontal_vertical",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.constraint.horizontal_vertical.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.constraint.horizontal_vertical.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.constraint.horizontal_vertical.json)

## Input JSON Schema

Make a line horizontal or vertical, or points level (same height) or plumb (one above the other), by \`line\` or by \`points\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` if_redundant ` | ` string \| null ` | No | \`refuse\` (in any case) refuses the call when the sketch already determines the new constraint, instead of keeping it as a redundant one (any other text keeps it). Read only when the constraint turns out redundant. | default: ` null ` |
| ` line ` | ` string ` | No | A line's id. Read when \`points\` is not a list; ignored when it is. |  |
| ` mode ` | ` string \| null ` | No | \`horizontal\` or \`vertical\` (in any case). Default, and for any other text: horizontal when the line or the first two points are further apart across than up, else vertical. Every remaining point is aligned along that same direction. | default: ` null ` |
| ` points ` | ` array ` of ([` AlignPoint `](#input-json-schema-type-alignpoint)) | No | Two to 200 distinct points: ids, or a line's middle as \`\{midpoint: line\_id\}\`. When it is a list, \`line\` is ignored; anything else is ignored, as if the key were left out. | minItems: ` 2 `; maxItems: ` 200 ` |
| ` sketch ` | [` SketchKey `](#input-json-schema-type-sketchkey) \| ` null ` | No | The sketch (default: the one being edited). |  |


### Structure: ` points `

- ` Array item ` — [` AlignPoint `](#input-json-schema-type-alignpoint)

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchKey `](#input-json-schema-type-sketchkey)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AlignPoint

` string ` \| ` not specified ` \| ` not specified ` \| ` object ` \| ` object `

A sketch point by its id, a model vertex or external sketch point (projected into the sketch first), or a line's middle \{"midpoint": line\_id\} (it reuses the point a Midpoint constraint ties there, or makes one).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` not specified ` \| ` not specified `
    - ` body ` — ` string `
    - ` point ` — ` string `
    - ` sketch ` — [` SketchKey `](#input-json-schema-type-sketchkey)
    - ` vertex ` — [` Point3 `](#input-json-schema-type-point3)
    - ` anyOf 1 ` — ` not specified `
    - ` anyOf 2 ` — ` not specified `
- ` anyOf 3 ` — ` object `
    - ` midpoint ` — ` string ` (required in this object)
- ` anyOf 4 ` — ` object `
    - ` midpoint ` — ` not specified ` \| ` not specified ` (required in this object)
        - ` body ` — ` string `
        - ` curve ` — ` string `
        - ` edge ` — [` Point3 `](#input-json-schema-type-point3)
        - ` sketch ` — [` SketchKey `](#input-json-schema-type-sketchkey)
        - ` anyOf 1 ` — ` not specified `
        - ` anyOf 2 ` — ` not specified `

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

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
          "anyOf": [
            {
              "required": [
                "vertex"
              ]
            },
            {
              "required": [
                "sketch",
                "point"
              ]
            }
          ],
          "properties": {
            "body": {
              "type": "string"
            },
            "point": {
              "type": "string"
            },
            "sketch": {
              "$ref": "#/$defs/SketchKey"
            },
            "vertex": {
              "$ref": "#/$defs/Point3"
            }
          },
          "type": "object"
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
        },
        {
          "properties": {
            "midpoint": {
              "anyOf": [
                {
                  "required": [
                    "edge"
                  ]
                },
                {
                  "required": [
                    "sketch",
                    "curve"
                  ]
                }
              ],
              "properties": {
                "body": {
                  "type": "string"
                },
                "curve": {
                  "type": "string"
                },
                "edge": {
                  "$ref": "#/$defs/Point3"
                },
                "sketch": {
                  "$ref": "#/$defs/SketchKey"
                }
              },
              "type": "object"
            }
          },
          "required": [
            "midpoint"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point by its id, a model vertex or external sketch point (projected into the sketch first), or a line's middle {\"midpoint\": line_id} (it reuses the point a Midpoint constraint ties there, or makes one)."
    },
    "Point3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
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
  "description": "Make a line horizontal or vertical, or points level (same height) or plumb (one above the\nother), by `line` or by `points`.",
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
      "description": "`horizontal` or `vertical` (in any case). Default, and for any other text: horizontal when\nthe line or the first two points are further apart across than up, else vertical.\nEvery remaining point is aligned along that same direction.",
      "type": [
        "string",
        "null"
      ]
    },
    "points": {
      "description": "Two to 200 distinct points: ids, or a line's middle as `{midpoint: line_id}`. When it is a list,\n`line` is ignored; anything else is ignored, as if the key were left out.",
      "items": {
        "$ref": "#/$defs/AlignPoint"
      },
      "maxItems": 200,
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

What Horizontal/Vertical, Horizontal and Vertical return. A list of more than two points adds one constraint from the first point to each other point in one undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraint ` | ` string ` | Yes | The new constraint's id. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` constraints ` | ` array ` of (` string `) | No | Every alignment constraint added, in selection order. Absent for a line or two points. |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` determined_by ` | ` array \| null ` | No | With \`redundant\`: the constraints that determine it, as "id (Name)". |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` redundant ` | ` boolean \| null ` | No | \`true\` when other constraints already determined it: it is kept, shown as redundant (not when \`if\_redundant\` is \`refuse\`, which refuses the call instead). Absent otherwise. |  |


### Structure: ` constraints `

- ` Array item ` — ` string `

### Structure: ` created `

- ` constraints ` — ` array ` of (` string `) (required in this object): Constraint ids, dimensions not among them.
    - ` Array item ` — ` string `
- ` curves ` — ` array ` of (` string `) (required in this object): Curve ids.
    - ` Array item ` — ` string `
- ` dimensions ` — ` array ` of (` string `) (required in this object): Dimension ids.
    - ` Array item ` — ` string `
- ` points ` — ` array ` of (` string `) (required in this object): Point ids.
    - ` Array item ` — ` string `
- ` wires ` — ` array ` of (` string `): The ids of 3D curves, when the command made any.
    - ` Array item ` — ` string `

### Structure: ` determined_by `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What Horizontal/Vertical, Horizontal and Vertical return. A list of more than two\npoints adds one constraint from the first point to each other point in one undo step.",
  "properties": {
    "constraint": {
      "description": "The new constraint's id.",
      "type": "string"
    },
    "constraints": {
      "description": "Every alignment constraint added, in selection order. Absent for a line or two points.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "created": {
      "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
      "properties": {
        "constraints": {
          "description": "Constraint ids, dimensions not among them.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "curves": {
          "description": "Curve ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "dimensions": {
          "description": "Dimension ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "points": {
          "description": "Point ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "wires": {
          "description": "The ids of 3D curves, when the command made any.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "points",
        "curves",
        "constraints",
        "dimensions"
      ],
      "type": "object"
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
  "title": "AxisAlignResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
line: id | points: [refs] (2 to 200 distinct point ids or {midpoint: line_id}; each point after the first is aligned with the first in one undo step; accepted midpoints reuse or create a point with a Midpoint constraint); mode?: horizontal|vertical (default: the nearer axis of the first two points, used for the whole list); for more than two points, redundant and determined_by in the reply describe only the first pair; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works; if_redundant?: "refuse" (in any case) turns away a constraint the sketch already determines. Without it the constraint is kept, and the reply adds redundant: true and determined_by: the constraints that determine it, as "id (Name)". A constraint on drawn 3D geometry is not checked
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "c_hv",
  "id": "sketch.constraint.horizontal_vertical",
  "label": "Horizontal/Vertical",
  "panel": "CONSTRAINTS",
  "params": "line: id | points: [refs] (2 to 200 distinct point ids or {midpoint: line_id}; each point after the first is aligned with the first in one undo step; accepted midpoints reuse or create a point with a Midpoint constraint); mode?: horizontal|vertical (default: the nearer axis of the first two points, used for the whole list); for more than two points, redundant and determined_by in the reply describe only the first pair; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works; if_redundant?: \"refuse\" (in any case) turns away a constraint the sketch already determines. Without it the constraint is kept, and the reply adds redundant: true and determined_by: the constraints that determine it, as \"id (Name)\". A constraint on drawn 3D geometry is not checked",
  "ribbon": [
    {
      "group": "Constrain",
      "in_menu": false,
      "label": "Horiz./Vert.",
      "tab": "Sketch"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SKETCH"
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
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | input: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
