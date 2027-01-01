{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.constraint.midpoint",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.constraint.midpoint.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.constraint.midpoint.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.constraint.midpoint.json)

## Input JSON Schema

Tie a point to the middle of a line or of an arc (halfway along the arc, not the middle of its chord), or make two lines' middles meet (the first stays, the second moves), by \`point\` and \`line\` or by \`a\` and \`b\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` SketchOperand `](#input-json-schema-type-sketchoperand) | No | A point or a line or arc, in pick order (a point and a line or arc either way round, or two lines). When \`a\` or \`b\` is given (\`null\` too), \`point\` and \`line\` are ignored. |  |
| ` b ` | [` SketchOperand `](#input-json-schema-type-sketchoperand) | No | The other one, as \`a\`. |  |
| ` if_redundant ` | ` string \| null ` | No | \`refuse\` (in any case) refuses the call when the sketch already determines the new constraint, instead of keeping it as a redundant one (any other text keeps it). Read only when the constraint turns out redundant. | default: ` null ` |
| ` line ` | [` SketchOperand `](#input-json-schema-type-sketchoperand) | No | The line or arc it goes to the middle of. Read when neither \`a\` nor \`b\` is given. |  |
| ` point ` | [` SketchOperand `](#input-json-schema-type-sketchoperand) | No | The point. Read when neither \`a\` nor \`b\` is given. |  |
| ` sketch ` | [` SketchKey `](#input-json-schema-type-sketchkey) \| ` null ` | No | The sketch (default: the one being edited). |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchKey `](#input-json-schema-type-sketchkey)
- ` anyOf 2 ` — ` null `

### Referenced types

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

#### Input JSON Schema type SketchOperand

` string ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified `

A sketch point or curve by its id, or a model edge \{"edge": \[x, y, z\], "body"?\} or vertex \{"vertex": \[x, y, z\], "body"?\}, projected into the sketch first.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified `
    - ` axis ` — ` string `: enum: ` ["X", "Y", "Z"] `
    - ` body ` — ` string `
    - ` curve ` — ` string `
    - ` edge ` — [` Point3 `](#input-json-schema-type-point3)
    - ` plane ` — ` string `: An origin plane's name, or a construction plane's name or id: the line where it cuts the sketch.
    - ` point ` — ` string `
    - ` sketch ` — [` SketchKey `](#input-json-schema-type-sketchkey)
    - ` vertex ` — [` Point3 `](#input-json-schema-type-point3)
    - ` anyOf 1 ` — ` not specified `
    - ` anyOf 2 ` — ` not specified `
    - ` anyOf 3 ` — ` not specified `
    - ` anyOf 4 ` — ` not specified `
    - ` anyOf 5 ` — ` not specified `
    - ` anyOf 6 ` — ` not specified `

### Exact Input JSON Schema

```json
{
  "$defs": {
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
    },
    "SketchOperand": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "anyOf": [
            {
              "required": [
                "edge"
              ]
            },
            {
              "required": [
                "vertex"
              ]
            },
            {
              "required": [
                "sketch",
                "curve"
              ]
            },
            {
              "required": [
                "sketch",
                "point"
              ]
            },
            {
              "required": [
                "axis"
              ]
            },
            {
              "required": [
                "plane"
              ]
            }
          ],
          "properties": {
            "axis": {
              "enum": [
                "X",
                "Y",
                "Z"
              ],
              "type": "string"
            },
            "body": {
              "type": "string"
            },
            "curve": {
              "type": "string"
            },
            "edge": {
              "$ref": "#/$defs/Point3"
            },
            "plane": {
              "description": "An origin plane's name, or a construction plane's name or id: the line where it cuts the sketch.",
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
        }
      ],
      "description": "A sketch point or curve by its id, or a model edge {\"edge\": [x, y, z], \"body\"?} or vertex {\"vertex\": [x, y, z], \"body\"?}, projected into the sketch first."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "a",
        "b"
      ]
    },
    {
      "required": [
        "point",
        "line"
      ]
    }
  ],
  "description": "Tie a point to the middle of a line or of an arc (halfway along the arc, not the middle of its\nchord), or make two lines' middles meet (the first stays, the second moves), by `point` and\n`line` or by `a` and `b`.",
  "properties": {
    "a": {
      "$ref": "#/$defs/SketchOperand",
      "description": "A point or a line or arc, in pick order (a point and a line or arc either way round, or two lines). When\n`a` or `b` is given (`null` too), `point` and `line` are ignored."
    },
    "b": {
      "$ref": "#/$defs/SketchOperand",
      "description": "The other one, as `a`."
    },
    "if_redundant": {
      "default": null,
      "description": "`refuse` (in any case) refuses the call when the sketch already determines the new\nconstraint, instead of keeping it as a redundant one (any other text keeps it). Read\nonly when the constraint turns out redundant.",
      "type": [
        "string",
        "null"
      ]
    },
    "line": {
      "$ref": "#/$defs/SketchOperand",
      "description": "The line or arc it goes to the middle of. Read when neither `a` nor `b` is given."
    },
    "point": {
      "$ref": "#/$defs/SketchOperand",
      "description": "The point. Read when neither `a` nor `b` is given."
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
  "title": "MidpointParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.constraint.parallel\`, \`perpendicular\`, \`collinear\`, \`concentric\` and \`midpoint\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraint ` | ` string ` | Yes | The new constraint's id. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` determined_by ` | ` array \| null ` | No | With \`redundant\`: the constraints that determine it, as "id (Name)". |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` redundant ` | ` boolean \| null ` | No | \`true\` when other constraints already determined it: it is kept, shown as redundant (not when \`if\_redundant\` is \`refuse\`, which refuses the call instead). Absent otherwise. |  |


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
  "description": "What `sketch.constraint.parallel`, `perpendicular`, `collinear`,\n`concentric` and `midpoint` return.",
  "properties": {
    "constraint": {
      "description": "The new constraint's id.",
      "type": "string"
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
  "title": "ConstraintResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
point, line | a, b in pick order: a point and a line or an arc (either way round; on an arc the point sits halfway along it, not at the middle of its chord), or two lines whose midpoints meet (the first stays, the second moves); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works; any of them may be a model edge {edge: [x,y,z], body?} or vertex {vertex: [x,y,z], body?}, projected into the sketch first (reported in created); if_redundant?: "refuse" (in any case) turns away a constraint the sketch already determines. Without it the constraint is kept, and the reply adds redundant: true and determined_by: the constraints that determine it, as "id (Name)". A constraint on drawn 3D geometry is not checked
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "c_midpoint",
  "id": "sketch.constraint.midpoint",
  "label": "MidPoint",
  "panel": "CONSTRAINTS",
  "params": "point, line | a, b in pick order: a point and a line or an arc (either way round; on an arc the point sits halfway along it, not at the middle of its chord), or two lines whose midpoints meet (the first stays, the second moves); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works; any of them may be a model edge {edge: [x,y,z], body?} or vertex {vertex: [x,y,z], body?}, projected into the sketch first (reported in created); if_redundant?: \"refuse\" (in any case) turns away a constraint the sketch already determines. Without it the constraint is kept, and the reply adds redundant: true and determined_by: the constraints that determine it, as \"id (Name)\". A constraint on drawn 3D geometry is not checked",
  "ribbon": [
    {
      "group": "Constrain",
      "in_menu": true,
      "label": "MidPoint",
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
| 0.79.0 (current) | unchanged | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | input: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
