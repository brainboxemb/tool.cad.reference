{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.constraint.tangent",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.constraint.tangent.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.constraint.tangent.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.constraint.tangent.json)

## Input JSON Schema

Make two curves, a curve and a sketch axis, or a curve's end point and another curve, tangent. Two different curves are needed. In a 3D sketch, also a drawn 3D curve and a 2D curve, a model edge, or a plane.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` ParallelOperand `](#input-json-schema-type-paralleloperand) | Yes | A curve's id, or \`x\` / \`y\` for the sketch's own axis (a curve with that id wins; an axis becomes a linked construction line, reported in \`created\`), or a model edge, or the end point of a line or an arc (such as \`l1.end\`): that end then lies on the other curve, and its curve is tangent there (\`constraints\` lists both). In a 3D sketch also a plane: \`xy\`, \`yz\` or \`xz\`, a construction plane's name, or a planar model face \`\{face: \[x, y, z\], body?\}\`. |  |
| ` b ` | [` ParallelOperand `](#input-json-schema-type-paralleloperand) | Yes | The other curve, end point or plane, as \`a\`. |  |
| ` if_redundant ` | ` string \| null ` | No | \`refuse\` (in any case) refuses the call when the sketch already determines the new constraint, instead of keeping it as a redundant one (any other text keeps it). Read only when the constraint turns out redundant. | default: ` null ` |
| ` sketch ` | [` SketchKey `](#input-json-schema-type-sketchkey) \| ` null ` | No | The sketch (default: the one being edited). |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchKey `](#input-json-schema-type-sketchkey)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type ParallelOperand

` string ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` object `

A sketch line by its id, or a model edge \{"edge": \[x, y, z\], "body"?\} or vertex \{"vertex": \[x, y, z\], "body"?\}, projected into the sketch first. In a 3D sketch also an origin axis \{"axis": "X"\}, or a plane: xy, yz or xz, a construction plane's name, or a planar model face \{"face": \[x, y, z\], "body"?\}.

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
- ` anyOf 3 ` — ` object `
    - ` body ` — ` string `
    - ` face ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)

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
    "ParallelOperand": {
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
        },
        {
          "properties": {
            "body": {
              "type": "string"
            },
            "face": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch line by its id, or a model edge {\"edge\": [x, y, z], \"body\"?} or vertex {\"vertex\": [x, y, z], \"body\"?}, projected into the sketch first. In a 3D sketch also an origin axis {\"axis\": \"X\"}, or a plane: xy, yz or xz, a construction plane's name, or a planar model face {\"face\": [x, y, z], \"body\"?}."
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
  "description": "Make two curves, a curve and a sketch axis, or a curve's end point and another curve,\ntangent. Two different curves are needed. In a 3D sketch, also a drawn 3D curve and a\n2D curve, a model edge, or a plane.",
  "properties": {
    "a": {
      "$ref": "#/$defs/ParallelOperand",
      "description": "A curve's id, or `x` / `y` for the sketch's own axis (a curve with that id wins; an axis becomes a linked construction line, reported in `created`), or a model edge, or the end point of a line or an arc (such as `l1.end`): that end then lies on the other curve, and its curve is tangent there (`constraints` lists both). In a 3D sketch also a plane: `xy`, `yz` or `xz`, a construction plane's name, or a planar model face `{face: [x, y, z], body?}`."
    },
    "b": {
      "$ref": "#/$defs/ParallelOperand",
      "description": "The other curve, end point or plane, as `a`."
    },
    "if_redundant": {
      "default": null,
      "description": "`refuse` (in any case) refuses the call when the sketch already determines the new\nconstraint, instead of keeping it as a redundant one (any other text keeps it).\nRead only when the constraint turns out redundant.",
      "type": [
        "string",
        "null"
      ]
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
  "required": [
    "a",
    "b"
  ],
  "title": "TangentParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.constraint.tangent\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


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

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type Constrained

` object `

What a command that adds one constraint returns: the constraint, the sketch's solve and, when the sketch already determined the constraint, what determines it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraint ` | ` string ` | Yes | The new constraint's id. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` determined_by ` | ` array \| null ` | No | With \`redundant\`: the constraints that determine it, as "id (Name)". |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` redundant ` | ` boolean \| null ` | No | \`true\` when other constraints already determined it: it is kept, shown as redundant (not when \`if\_redundant\` is \`refuse\`, which refuses the call instead). Absent otherwise. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Constrained": {
      "description": "What a command that adds one constraint returns: the constraint, the sketch's solve and, when\nthe sketch already determined the constraint, what determines it.",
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
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/Constrained",
      "description": "Two curves: one Tangent constraint."
    },
    {
      "description": "A curve's end point for `a` or `b` (#12092): the end now lies on the other curve (a\npoint-on-curve or, for two end points, a coincident constraint, left out when the end was\nalready there) and its curve is tangent there.",
      "properties": {
        "constraint": {
          "description": "The Tangent constraint.",
          "type": "string"
        },
        "constraints": {
          "description": "Every constraint added, the Tangent last.",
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
          "description": "With `redundant`: the constraints that determine the Tangent, as \"id (Name)\".",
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
        "redundant": {
          "description": "`true` when they already held and other constraints already determined them: they are\nkept, shown as redundant (not when `if_redundant` is `refuse`, which refuses the call\ninstead). Absent otherwise.",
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
        "constraints",
        "sketch"
      ],
      "type": "object"
    }
  ],
  "description": "What `sketch.constraint.tangent` returns.",
  "properties": {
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
    }
  },
  "title": "TangentResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
a, b: curves or sketch axes (x / y: the sketch's own axes, unless a curve has that id; an axis becomes a linked construction line on it, reported in created), or the end point of a line or an arc: that end then lies on the other curve (or on the other end point), and its curve is tangent there, in one step (`constraints` lists both); in a 3D sketch, a drawn 3D line, arc or control-point spline (or its end) with another curve (a 2D line, circle or arc, a picked or included model edge, or a drawn 3D arc or line; a drawn 3D line and drawn 3D arc given as whole curves must meet at an end) or with a plane (`xy` / `yz` / `xz`, a construction plane's name, or `{face: [x,y,z], body?}` on a planar model face); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works; any of them may be a model edge {edge: [x,y,z], body?} or vertex {vertex: [x,y,z], body?}, projected into the sketch first (reported in created); if_redundant?: "refuse" (in any case) turns away a constraint the sketch already determines. Without it the constraint is kept, and the reply adds redundant: true and determined_by: the constraints that determine it, as "id (Name)". A constraint on drawn 3D geometry is not checked
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "c_tangent",
  "id": "sketch.constraint.tangent",
  "label": "Tangent",
  "panel": "CONSTRAINTS",
  "params": "a, b: curves or sketch axes (x / y: the sketch's own axes, unless a curve has that id; an axis becomes a linked construction line on it, reported in created), or the end point of a line or an arc: that end then lies on the other curve (or on the other end point), and its curve is tangent there, in one step (`constraints` lists both); in a 3D sketch, a drawn 3D line, arc or control-point spline (or its end) with another curve (a 2D line, circle or arc, a picked or included model edge, or a drawn 3D arc or line; a drawn 3D line and drawn 3D arc given as whole curves must meet at an end) or with a plane (`xy` / `yz` / `xz`, a construction plane's name, or `{face: [x,y,z], body?}` on a planar model face); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works; any of them may be a model edge {edge: [x,y,z], body?} or vertex {vertex: [x,y,z], body?}, projected into the sketch first (reported in created); if_redundant?: \"refuse\" (in any case) turns away a constraint the sketch already determines. Without it the constraint is kept, and the reply adds redundant: true and determined_by: the constraints that determine it, as \"id (Name)\". A constraint on drawn 3D geometry is not checked",
  "ribbon": [
    {
      "group": "Constrain",
      "in_menu": false,
      "label": "Tangent",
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
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | input: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
