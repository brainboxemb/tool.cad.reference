{
  "referenceBackend": "solidcraft",
  "referenceCategory": "form",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "form.revolve",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/form.revolve.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/form.revolve.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/form.revolve.json)

## Input JSON Schema

One profile of sketch curves or CAD edges, open or closed, turned about an axis in its plane. At most 128 curves or edges in one half-plane beside the axis. The profile may meet the axis at its ends, or along one whole side when it is closed; a curve that lies on the axis is the axis drawn beside the profile and is left out.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle ` | ` number \| null ` | No | Degrees, 0.001..360 either way (360). A positive angle turns a profile drawn in a sketch out of the sketch plane towards the side the sketch's normal points, whichever way the axis points, as \`solid.revolve\` does; a profile of CAD edges or 3D sketch curves turns right-handed about the axis. 360 closes on itself. | format: ` "double" ` |
| ` around ` | ` integer \| null ` | No | Segments around the axis, 1..256 (16), and at least 3 for a full turn. A profile that meets the axis takes the next multiple of 8 for a full turn, and of two for each started quarter of a partial one. Each segment spans less than a half turn, so a profile off the axis takes at least 2 from a half turn up. The cage has at most 1875 faces. | minimum: ` 0 `; format: ` "uint" ` |
| ` axis ` | [` RevolveAxis `](#input-json-schema-type-revolveaxis) \| ` null ` | No | The axis to turn about, as \`solid.revolve\` takes its own, a construction line of the sketch included. A profile drawn in a sketch takes an axis in the sketch's plane. A profile of CAD edges or 3D sketch curves has no such plane: it takes an edge or face, a construction axis, X, Y, Z, \`\{sketch, curve\}\` or \`\{origin, dir\}\`. Without an axis, the open Form keeps the one it has. \`\{origin, dir\}\` and the point of \`\{edge\|face\}\` are read in the world, as a new feature's geometry is, and kept in the Form's component. The reply's \`pipe\` gives the picks of edges and faces in the world, and a stated line in that component, as the design saves it: in a component placed elsewhere, send no axis to keep the Form's rather than sending that line back. |  |
| ` body ` | ` string \| null ` | No |  |  |
| ` caps ` | ` boolean \| null ` | No | Close both ends of a partial turn of a closed profile (true). |  |
| ` corner_angle ` | ` number \| null ` | No | The change of direction in degrees above which the profile has a sharp corner, and above which a profile that leaves the axis makes a pointed tip, 1..180 (30). | format: ` "double" ` |
| ` curves ` | ` array \| null ` | No |  |  |
| ` edges ` | ` array \| null ` | No |  |  |
| ` regenerate ` | ` boolean ` | No |  | default: ` false ` |
| ` segments ` | ` integer \| null ` | No | Segments along the profile, 1..256 (16), and at least 3 for a closed profile and for one that meets the axis at both ends. Closed ends raise an odd number by one. | minimum: ` 0 `; format: ` "uint" ` |
| ` sketch ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` symmetric ` | ` boolean \| null ` | No | Half of the angle to each side of the profile (false). |  |


### Structure: ` axis `

- ` anyOf 1 ` — [` RevolveAxis `](#input-json-schema-type-revolveaxis)
- ` anyOf 2 ` — ` null `

### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` edges `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Referenced types

#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type PointExpr3

` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)) \| ` object `

A point: \[x, y, z\] or \{"x", "y", "z"\}, each a number in mm or a length expression.

- ` anyOf 1 ` — ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` object `
    - ` x ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` y ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` z ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)

#### Input JSON Schema type RevolveAxis

` string ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

The axis to turn about: a sketch line's id or name (a line of the profile's sketch wins over a construction axis of the same name); \{"sketch"?: an id or name, "curve": an id\} — a line of that sketch, which the revolve follows when that sketch is edited; x or y, the sketch's own axes; X, Y or Z, the world axes (any other case is a name); a construction axis's name, which the revolve follows when it is edited; \{"type": "world", "axis": X, Y or Z\}, as timeline.inspect gives one back; \{"origin"?: \[x, y, z\] (numbers or length expressions; default: the world origin), "dir": \[x, y, z\]\}, which the revolve follows when parameters change; or an edge or face of a body (\{"edge": \[x, y, z\]\} or \{"face": \[x, y, z\]\}, a point on a straight or circular edge, or on a cylinder, cone or torus face, or as saved: \{"type": "edge" or "face", "at", "name"?\}), about whose axis it turns, followed as the model changes.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` object `
    - ` axis ` — ` enum ` (required in this object): enum: ` ["x", "y"] `
    - ` type ` — ` enum ` (required in this object): enum: ` ["sketch_axis"] `
- ` anyOf 3 ` — ` object `
    - ` axis ` — ` enum ` (required in this object): enum: ` ["X", "Y", "Z"] `
    - ` type ` — ` enum ` (required in this object): enum: ` ["world"] `
- ` anyOf 4 ` — ` object `
    - ` curve ` — ` string ` (required in this object)
    - ` sketch ` — [` IdOrName `](#input-json-schema-type-idorname)
- ` anyOf 5 ` — ` object `
    - ` dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)
    - ` origin ` — [` PointExpr3 `](#input-json-schema-type-pointexpr3)
- ` anyOf 6 ` — ` object `
    - ` face ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 7 ` — ` object `
    - ` edge ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 8 ` — ` object `
    - ` type ` — ` enum ` (required in this object): enum: ` ["edge", "face"] `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "Direction3": {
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
      "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
    },
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "LengthExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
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
    "PointExpr3": {
      "anyOf": [
        {
          "items": {
            "$ref": "#/$defs/LengthExpr"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "$ref": "#/$defs/LengthExpr"
            },
            "y": {
              "$ref": "#/$defs/LengthExpr"
            },
            "z": {
              "$ref": "#/$defs/LengthExpr"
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
      "description": "A point: [x, y, z] or {\"x\", \"y\", \"z\"}, each a number in mm or a length expression."
    },
    "RevolveAxis": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "edge"
                ]
              },
              {
                "required": [
                  "face"
                ]
              }
            ]
          },
          "properties": {
            "axis": {
              "enum": [
                "x",
                "y"
              ]
            },
            "type": {
              "enum": [
                "sketch_axis"
              ]
            }
          },
          "required": [
            "type",
            "axis"
          ],
          "type": "object"
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "edge"
                ]
              },
              {
                "required": [
                  "face"
                ]
              }
            ]
          },
          "properties": {
            "axis": {
              "enum": [
                "X",
                "Y",
                "Z"
              ]
            },
            "type": {
              "enum": [
                "world"
              ]
            }
          },
          "required": [
            "type",
            "axis"
          ],
          "type": "object"
        },
        {
          "not": {
            "anyOf": [
              {
                "anyOf": [
                  {
                    "required": [
                      "edge"
                    ]
                  },
                  {
                    "required": [
                      "face"
                    ]
                  }
                ]
              },
              {
                "properties": {
                  "type": {
                    "enum": [
                      "edge",
                      "face",
                      "sketch_axis",
                      "world"
                    ]
                  }
                },
                "required": [
                  "type"
                ]
              }
            ]
          },
          "properties": {
            "curve": {
              "type": "string"
            },
            "sketch": {
              "$ref": "#/$defs/IdOrName"
            }
          },
          "required": [
            "curve"
          ],
          "type": "object"
        },
        {
          "not": {
            "anyOf": [
              {
                "anyOf": [
                  {
                    "required": [
                      "edge"
                    ]
                  },
                  {
                    "required": [
                      "face"
                    ]
                  }
                ]
              },
              {
                "properties": {
                  "type": {
                    "enum": [
                      "edge",
                      "face",
                      "sketch_axis",
                      "world"
                    ]
                  }
                },
                "required": [
                  "type"
                ]
              }
            ]
          },
          "properties": {
            "dir": {
              "$ref": "#/$defs/Direction3"
            },
            "origin": {
              "$ref": "#/$defs/PointExpr3"
            }
          },
          "required": [
            "dir"
          ],
          "type": "object"
        },
        {
          "not": {
            "required": [
              "type"
            ]
          },
          "properties": {
            "face": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        },
        {
          "not": {
            "required": [
              "type"
            ]
          },
          "properties": {
            "edge": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "edge"
          ],
          "type": "object"
        },
        {
          "properties": {
            "type": {
              "enum": [
                "edge",
                "face"
              ]
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        }
      ],
      "description": "The axis to turn about: a sketch line's id or name (a line of the profile's sketch wins over a construction axis of the same name); {\"sketch\"?: an id or name, \"curve\": an id} — a line of that sketch, which the revolve follows when that sketch is edited; x or y, the sketch's own axes; X, Y or Z, the world axes (any other case is a name); a construction axis's name, which the revolve follows when it is edited; {\"type\": \"world\", \"axis\": X, Y or Z}, as timeline.inspect gives one back; {\"origin\"?: [x, y, z] (numbers or length expressions; default: the world origin), \"dir\": [x, y, z]}, which the revolve follows when parameters change; or an edge or face of a body ({\"edge\": [x, y, z]} or {\"face\": [x, y, z]}, a point on a straight or circular edge, or on a cylinder, cone or torus face, or as saved: {\"type\": \"edge\" or \"face\", \"at\", \"name\"?}), about whose axis it turns, followed as the model changes."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "One profile of sketch curves or CAD edges, open or closed, turned about an axis in its plane.\nAt most 128 curves or edges in one half-plane beside the axis. The profile may meet the axis\nat its ends, or along one whole side when it is closed; a curve that lies on the axis is the\naxis drawn beside the profile and is left out.",
  "properties": {
    "angle": {
      "description": "Degrees, 0.001..360 either way (360). A positive angle turns a profile drawn in a sketch\nout of the sketch plane towards the side the sketch's normal points, whichever way the\naxis points, as `solid.revolve` does; a profile of CAD edges or 3D sketch curves turns\nright-handed about the axis. 360 closes on itself.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "around": {
      "description": "Segments around the axis, 1..256 (16), and at least 3 for a full turn. A profile that\nmeets the axis takes the next multiple of 8 for a full turn, and of two for each started\nquarter of a partial one. Each segment spans less than a half turn, so a profile off the\naxis takes at least 2 from a half turn up. The cage has at most 1875 faces.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "axis": {
      "anyOf": [
        {
          "$ref": "#/$defs/RevolveAxis"
        },
        {
          "type": "null"
        }
      ],
      "description": "The axis to turn about, as `solid.revolve` takes its own, a construction line of the\nsketch included. A profile drawn in a sketch takes an axis in the sketch's plane. A\nprofile of CAD edges or 3D sketch curves has no such plane: it takes an edge or face, a\nconstruction axis, X, Y, Z, `{sketch, curve}` or `{origin, dir}`. Without an axis, the\nopen Form keeps the one it has. `{origin, dir}` and the point of `{edge|face}` are read in\nthe world, as a new feature's geometry is, and kept in the Form's component. The reply's\n`pipe` gives the picks of edges and faces in the world, and a stated line in that\ncomponent, as the design saves it: in a component placed elsewhere, send no axis to keep\nthe Form's rather than sending that line back."
    },
    "body": {
      "type": [
        "string",
        "null"
      ]
    },
    "caps": {
      "description": "Close both ends of a partial turn of a closed profile (true).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "corner_angle": {
      "description": "The change of direction in degrees above which the profile has a sharp corner, and above\nwhich a profile that leaves the axis makes a pointed tip, 1..180 (30).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "curves": {
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "edges": {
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
    "regenerate": {
      "default": false,
      "type": "boolean"
    },
    "segments": {
      "description": "Segments along the profile, 1..256 (16), and at least 3 for a closed profile and for one\nthat meets the axis at both ends. Closed ends raise an odd number by one.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "sketch": {
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "symmetric": {
      "description": "Half of the angle to each side of the profile (false).",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "Revolve",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` boolean ` | Yes |  |  |
| ` consumed_features ` | ` array \| null ` | No |  |  |
| ` edge_creases ` | ` any ` | No |  |  |
| ` edit_curve ` | [` EditCurveReply `](#output-json-schema-type-editcurvereply) \| ` null ` | No | The curve of Edit by Curve, in its own reply and in its preview's: its handles, the chain's points in order and the curve to draw. |  |
| ` editing_feature ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` faces ` | ` array \| null ` | No |  |  |
| ` finish_options ` | [` FinishOptions `](#output-json-schema-type-finishoptions) \| ` null ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` frozen ` | ` array \| null ` | No | Frozen points: logical point IDs that edits leave where they are. |  |
| ` hierarchy ` | ` any ` | No |  |  |
| ` imported ` | ` any ` | No |  |  |
| ` interpolate ` | [` InterpolateReply `](#output-json-schema-type-interpolatereply) \| ` null ` | No | What Interpolate did, in its own reply and in its preview's: how many points the surface now passes through, how far they moved and what is left. |  |
| ` isolated ` | ` boolean \| null ` | No | Only the active Form is shown while sculpting. |  |
| ` levels ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |
| ` loop_seams ` | ` array \| null ` | No | Logical seam edges created by base cage Insert Loop. |  |
| ` make_circular ` | ` not specified ` | No | What Make Circular did: groups (of one point per sector), fixed (points on the axis), moved, largest\_move, mismatched, deviation. |  |
| ` make_symmetric ` | ` not specified ` | No | What Make Symmetric did: groups (mirrored pairs), fixed (points on the plane), moved, largest\_move, mismatched, deviation. |  |
| ` match_report ` | ` any ` | No |  |  |
| ` matching ` | ` any ` | No |  |  |
| ` parameters ` | ` any ` | No |  |  |
| ` parts ` | ` array \| null ` | No |  |  |
| ` pipe ` | ` any ` | No |  |  |
| ` pipe_segments ` | ` array \| null ` | No |  |  |
| ` placement ` | ` any ` | No |  |  |
| ` points ` | ` array \| null ` | No |  |  |
| ` profile ` | ` any ` | No |  |  |
| ` pull ` | [` PullReply `](#output-json-schema-type-pullreply) \| ` null ` | No | What Pull did, in its own reply and in its preview's: the points it moved and left, and whether the evaluated Form keeps the offset. |  |
| ` redo ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |
| ` repair ` | ` string \| null ` | No | Retained authoring data whose external support needs explicit reattachment (null when there is none). |  |
| ` result ` | [` ResultKind `](#output-json-schema-type-resultkind) \| ` null ` | No | What Finish makes, solid or surface; null for a Form saved before the choice (a closed cage makes a solid, an open one a surface). |  |
| ` revision ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` spun_edges ` | ` array \| null ` | No | Where the edges turned by Spin Edge went, in the order they were given. |  |
| ` symmetry ` | ` integer \| null ` | No | The Form's own mirror plane through its origin (0 YZ, 1 XZ, 2 XY); null with symmetry off, but also with circular symmetry and a mirror about another plane, an offset one included. | minimum: ` 0 `; format: ` "uint" ` |
| ` symmetry_axis ` | ` not specified ` | No | The axis of circular symmetry: \{origin, dir, sectors\}, origin and dir in the editor's frame (mm); absent with a mirror or symmetry off. |  |
| ` symmetry_off ` | ` boolean \| null ` | No | true when this Weld or Unweld, or its preview, turned symmetry off because the result can't keep it; absent otherwise. |  |
| ` symmetry_plane ` | ` not specified ` | No | The mirror plane whenever the Form is mirrored (not with circular symmetry): \{origin, normal\} in mm in the editor's frame. |  |
| ` tool_preview ` | ` boolean \| null ` | No |  |  |
| ` triangles ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |
| ` undo ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint" ` |
| ` vertex_creases ` | ` any ` | No |  |  |
| ` weld ` | [` WeldReply `](#output-json-schema-type-weldreply) \| ` null ` | No | What a Weld within a distance joined, in its own reply and in its preview's. |  |


### Structure: ` consumed_features `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` edit_curve `

- ` anyOf 1 ` — [` EditCurveReply `](#output-json-schema-type-editcurvereply)
- ` anyOf 2 ` — ` null `

### Structure: ` faces `

- ` Array item ` — ` array ` of (` integer `)
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` finish_options `

- ` anyOf 1 ` — [` FinishOptions `](#output-json-schema-type-finishoptions)
- ` anyOf 2 ` — ` null `

### Structure: ` frozen `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` interpolate `

- ` anyOf 1 ` — [` InterpolateReply `](#output-json-schema-type-interpolatereply)
- ` anyOf 2 ` — ` null `

### Structure: ` loop_seams `

- ` Array item ` — ` array ` of (` integer `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` parts `

- ` Array item ` — ` any `

### Structure: ` pipe_segments `

- ` Array item ` — ` any `

### Structure: ` points `

- ` Array item ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` pull `

- ` anyOf 1 ` — [` PullReply `](#output-json-schema-type-pullreply)
- ` anyOf 2 ` — ` null `

### Structure: ` result `

- ` anyOf 1 ` — [` ResultKind `](#output-json-schema-type-resultkind)
- ` anyOf 2 ` — ` null `

### Structure: ` spun_edges `

- ` Array item ` — ` array ` of (` integer `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` weld `

- ` anyOf 1 ` — [` WeldReply `](#output-json-schema-type-weldreply)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type EditCurveReply

` object `

The curve of Edit by Curve: \`edit\_curve\` in the reply of \`form.prototype.edit\_curve\` and of its preview.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` closed ` | ` boolean ` | Yes | The chain goes on from its last point to its first. |  |
| ` curve ` | ` array ` of (` array ` of (` number `)) | Yes | The curve as a polyline (mm), from the first handle; a closed curve ends where it begins. |  |
| ` handles ` | ` array ` of (` array ` of (` number `)) | Yes | The handles the curve passes through (mm), in the chain's order. |  |
| ` held ` | ` array ` of (` integer `) | Yes | Points of the chain that the curve does not move: frozen points and the fixed rim of a Form Surface. A frozen point keeps its control point, as in every edit; the surface there still follows the points moved beside it, with \`points: surface\` too. |  |
| ` stations ` | ` array ` of (` integer `) | Yes | For each handle, the index in \`vertices\` of the point whose place along the chain it has. |  |
| ` vertices ` | ` array ` of (` integer `) | Yes | The chain's points in order, by ID. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FinishOptions

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` operation ` | ` string \| null ` | No |  |  |
| ` result ` | [` ResultKind `](#output-json-schema-type-resultkind) \| ` null ` | No | What Finish makes. Kept on the Form itself, not among the staged options. |  |
| ` tolerance ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type InterpolateReply

` object `

What an Interpolate did: \`interpolate\` in the reply of \`form.prototype.interpolate\` and of its preview.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` before ` | ` number ` | Yes | How far the surface was from the worst of the points before (mm). | format: ` "double" ` |
| ` deviation ` | ` number ` | Yes | The largest distance left between the surface and one of the points (mm), at most 1e-6. | format: ` "double" ` |
| ` held ` | ` integer ` | Yes | How many of the given points and their partners are frozen: they stay where they were, and the surface is not solved for them. | minimum: ` 0 `; format: ` "uint" ` |
| ` largest_move ` | ` number ` | Yes | The farthest a control point went (mm). | format: ` "double" ` |
| ` moved ` | ` integer ` | Yes | How many control points moved. | minimum: ` 0 `; format: ` "uint" ` |
| ` points ` | ` integer ` | Yes | How many points the surface now passes through: the given ones and their symmetry partners, without the frozen ones. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PullClearance

[` PullMeasured `](#output-json-schema-type-pullmeasured) \| [` PullNotMeasured `](#output-json-schema-type-pullnotmeasured)

How the evaluated Form stands against the target after a Pull.

- ` anyOf 1 ` — [` PullMeasured `](#output-json-schema-type-pullmeasured)
- ` anyOf 2 ` — [` PullNotMeasured `](#output-json-schema-type-pullnotmeasured)

#### Output JSON Schema type PullMeasured

` object `

The part of the Form the pull moves, judged over its whole evaluated surface.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array \| null ` | Yes | Where that was measured (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` largest_raise ` | ` number ` | Yes | The largest of those raises (mm); 0 with none. | format: ` "double" ` |
| ` looks ` | ` integer ` | Yes | The work spent, of the kernel's limit for one pull. | minimum: ` 0 `; format: ` "uint" ` |
| ` minimum ` | ` number \| null ` | Yes | The smallest signed distance from the target's material measured on the part (mm). | format: ` "double" ` |
| ` offset ` | ` number ` | Yes | The offset asked for (mm). | format: ` "double" ` |
| ` raised ` | ` integer ` | Yes | How many pulled points were raised beyond their offset. | minimum: ` 0 `; format: ` "uint" ` |
| ` reached ` | ` boolean ` | Yes | True only where the offset is proved for every point of the part (\`kept\`). |  |
| ` rest ` | [` PullStanding `](#output-json-schema-type-pullstanding) \| ` null ` | Yes | The rest of the Form, judged the same way; null where the pull moves all of it. |  |
| ` rounds ` | ` integer ` | Yes | How often the raise search looked at the whole part. | minimum: ` 0 `; format: ` "uint" ` |
| ` tolerance ` | ` number ` | Yes | How much of the offset (mm) may be missing for \`kept\`. | format: ` "double" ` |
| ` verdict ` | [` PullVerdict `](#output-json-schema-type-pullverdict) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` reason ` | [` PullReason `](#output-json-schema-type-pullreason) \| ` null ` | No | Why the verdict is \`unproven\` or \`not\_measured\`. |  |
| ` tried ` | [` PullTried `](#output-json-schema-type-pulltried) \| ` null ` | No | Raises that were tried and not kept: with them the offset was still measured to be missed, or one of them would have passed through a surface body (then \`minimum\` is null). |  |


#### Output JSON Schema type PullNotMeasured

` object `

A Form whose surface between the points is not measured: one with refinement, Match or a Form Surface.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` offset ` | ` number ` | Yes | The offset asked for (mm). | format: ` "double" ` |
| ` reached ` | ` boolean ` | Yes |  |  |
| ` reason ` | [` PullReason `](#output-json-schema-type-pullreason) | Yes |  |  |
| ` verdict ` | [` PullVerdict `](#output-json-schema-type-pullverdict) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PullReason

` string `

Why a verdict is \`unproven\` or \`not\_measured\`. \`work\_limit\`: the kernel's work limit for one pull was reached. \`target\_surface\`: a face of the target has a surface the proof does not bound, or no boundary (a whole sphere or torus without a loop). \`target\_tolerance\`: the target's own tolerance is too coarse for the offset's tolerance. \`side\`: the side of the target's material could not be decided at a place. \`sheet\`: a surface body without an offset, which has no side to keep to. \`failed\`: the kernel failed on the Form or the target. \`form\_kind\`: the Form has refinement, Match or is a Form Surface. enum: ` ["work_limit", "target_surface", "target_tolerance", "side", "sheet", "failed", "form_kind"] `


#### Output JSON Schema type PullReply

` object `

What a Pull did: \`pull\` in the reply of \`form.prototype.pull\` and of its preview.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clearance ` | [` PullClearance `](#output-json-schema-type-pullclearance) | Yes | How the evaluated Form stands against the target. |  |
| ` distance ` | ` array \| null ` | Yes | The smallest and the largest signed distance of the pulled points from the target's material now (mm); null where one of them could not be measured. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` largest_move ` | ` number ` | Yes | The farthest a pulled point went (mm). | format: ` "double" ` |
| ` offset ` | ` number ` | Yes | The offset asked for (mm). | format: ` "double" ` |
| ` points ` | ` array ` of (` array ` of (` number `)) | Yes | Where each of them is now (mm), in the order of \`vertices\`. |  |
| ` pulled ` | ` integer ` | Yes | How many points were pulled. | minimum: ` 0 `; format: ` "uint" ` |
| ` skipped ` | ` integer ` | Yes | How many selected points stay where they were. | minimum: ` 0 `; format: ` "uint" ` |
| ` skipped_points ` | ` array ` of ([` PullSkipped `](#output-json-schema-type-pullskipped)) | Yes | Each point that stays, with the reason. |  |
| ` vertices ` | ` array ` of (` integer `) | Yes | The pulled Form points, by id. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PullSkip

` string `

Why a selected point was not pulled. \`unmeasured\`: the target could not be measured there. \`no\_direction\`: the Form has no normal there to pull along. \`no\_crossing\`: the line meets no face of the target. \`occluded\`: another face of the target lies in front of the picked ones along the line. \`out\_of\_reach\`: it would land farther away than \`max\_distance\`. \`unclassified\`: the kernel could not tell the target's inside from its outside there. \`touching\`: the line only touches the target. \`no\_normal\`: the target has no normal at the point lying on it. \`offset\_unreachable\`: no place at the offset was found (a gap too narrow, a line along a face, or a way that passes through the target before it comes to the offset: the place found lies behind a thin part of it). \`across\_sheet\`: the place at the offset lies across a surface body, so the point would change sides. \`mirror\_plane\`: the point lies on the Form's mirror plane and stays on it, and its place at the offset is straight off the plane, so the plane lets it go nowhere (a point the plane lets go part of its way is pulled that far, and \`distance\` tells how far from the target the pulled points are). \`locked\`: a point of a Form Surface's fixed rim. \`frozen\`: a frozen point, which edits leave where it is; unfreeze it to pull it. enum: ` ["unmeasured", "no_direction", "no_crossing", "occluded", "out_of_reach", "unclassified", "touching", "no_normal", "offset_unreachable", "across_sheet", "mirror_plane", "locked", "frozen"] `


#### Output JSON Schema type PullSkipped

` object `

A selected point a Pull left where it was.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` reason ` | [` PullSkip `](#output-json-schema-type-pullskip) | Yes |  |  |
| ` vertex ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` distance ` | ` number \| null ` | No | With \`offset\_unreachable\`: the signed distance from the target's material (mm) where the point came nearest the offset; left out where its way passes through the target before it comes to the offset. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PullStanding

` object `

How a part of the Form stands against the target.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array \| null ` | Yes | Where that was measured (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` minimum ` | ` number \| null ` | Yes | The smallest signed distance from the target's material measured on the part (mm). | format: ` "double" ` |
| ` reached ` | ` boolean ` | Yes | True only where the offset is proved for every point of the part (\`kept\`). |  |
| ` verdict ` | [` PullVerdict `](#output-json-schema-type-pullverdict) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` reason ` | [` PullReason `](#output-json-schema-type-pullreason) \| ` null ` | No | Why the verdict is \`unproven\` or \`not\_measured\`. |  |


#### Output JSON Schema type PullTried

` object `

Raises a Pull tried and did not keep.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` largest_raise ` | ` number ` | Yes | The largest of them (mm). | format: ` "double" ` |
| ` minimum ` | ` number \| null ` | Yes | The smallest distance measured with them (mm); null where they were not made, because one of them would have passed through a surface body. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PullVerdict

` string `

\`kept\` is proved for the whole part, \`broken\` is measured at \`at\`; \`unproven\` is neither; \`not\_measured\` where there is nothing to prove against. enum: ` ["kept", "broken", "unproven", "not_measured"] `


#### Output JSON Schema type ResultKind

` string `

What a Form makes when it is finished: a solid (its cage must be closed) or a surface body. enum: ` ["solid", "surface"] `


#### Output JSON Schema type WeldReply

` object `

What a Weld within a distance joined: \`weld\` in the reply of \`form.prototype.topology\` and \`form.prototype.weld\`, and of their previews. \`points\` points became \`into\` points.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` into ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` points ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "EditCurveReply": {
      "description": "The curve of Edit by Curve: `edit_curve` in the reply of `form.prototype.edit_curve` and of\nits preview.",
      "properties": {
        "closed": {
          "description": "The chain goes on from its last point to its first.",
          "type": "boolean"
        },
        "curve": {
          "description": "The curve as a polyline (mm), from the first handle; a closed curve ends where it begins.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "handles": {
          "description": "The handles the curve passes through (mm), in the chain's order.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "type": "array"
        },
        "held": {
          "description": "Points of the chain that the curve does not move: frozen points and the fixed rim of a\nForm Surface. A frozen point keeps its control point, as in every edit; the surface there\nstill follows the points moved beside it, with `points: surface` too.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "stations": {
          "description": "For each handle, the index in `vertices` of the point whose place along the chain it has.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "vertices": {
          "description": "The chain's points in order, by ID.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "vertices",
        "closed",
        "handles",
        "stations",
        "curve",
        "held"
      ],
      "type": "object"
    },
    "FinishOptions": {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "operation": {
          "type": [
            "string",
            "null"
          ]
        },
        "result": {
          "anyOf": [
            {
              "$ref": "#/$defs/ResultKind"
            },
            {
              "type": "null"
            }
          ],
          "description": "What Finish makes. Kept on the Form itself, not among the staged options."
        },
        "tolerance": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "InterpolateReply": {
      "description": "What an Interpolate did: `interpolate` in the reply of `form.prototype.interpolate` and of its\npreview.",
      "properties": {
        "before": {
          "description": "How far the surface was from the worst of the points before (mm).",
          "format": "double",
          "type": "number"
        },
        "deviation": {
          "description": "The largest distance left between the surface and one of the points (mm), at most 1e-6.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "held": {
          "description": "How many of the given points and their partners are frozen: they stay where they were, and\nthe surface is not solved for them.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "largest_move": {
          "description": "The farthest a control point went (mm).",
          "format": "double",
          "type": "number"
        },
        "moved": {
          "description": "How many control points moved.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "points": {
          "description": "How many points the surface now passes through: the given ones and their symmetry\npartners, without the frozen ones.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "points",
        "held",
        "moved",
        "largest_move",
        "before",
        "deviation"
      ],
      "type": "object"
    },
    "PullClearance": {
      "anyOf": [
        {
          "$ref": "#/$defs/PullMeasured"
        },
        {
          "$ref": "#/$defs/PullNotMeasured"
        }
      ],
      "description": "How the evaluated Form stands against the target after a Pull."
    },
    "PullMeasured": {
      "description": "The part of the Form the pull moves, judged over its whole evaluated surface.",
      "properties": {
        "at": {
          "description": "Where that was measured (mm).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "largest_raise": {
          "description": "The largest of those raises (mm); 0 with none.",
          "format": "double",
          "type": "number"
        },
        "looks": {
          "description": "The work spent, of the kernel's limit for one pull.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "minimum": {
          "description": "The smallest signed distance from the target's material measured on the part (mm).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "offset": {
          "description": "The offset asked for (mm).",
          "format": "double",
          "type": "number"
        },
        "raised": {
          "description": "How many pulled points were raised beyond their offset.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "reached": {
          "description": "True only where the offset is proved for every point of the part (`kept`).",
          "type": "boolean"
        },
        "reason": {
          "anyOf": [
            {
              "$ref": "#/$defs/PullReason"
            },
            {
              "type": "null"
            }
          ],
          "description": "Why the verdict is `unproven` or `not_measured`."
        },
        "rest": {
          "anyOf": [
            {
              "$ref": "#/$defs/PullStanding"
            },
            {
              "type": "null"
            }
          ],
          "description": "The rest of the Form, judged the same way; null where the pull moves all of it."
        },
        "rounds": {
          "description": "How often the raise search looked at the whole part.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "tolerance": {
          "description": "How much of the offset (mm) may be missing for `kept`.",
          "format": "double",
          "type": "number"
        },
        "tried": {
          "anyOf": [
            {
              "$ref": "#/$defs/PullTried"
            },
            {
              "type": "null"
            }
          ],
          "description": "Raises that were tried and not kept: with them the offset was still measured to be\nmissed, or one of them would have passed through a surface body (then `minimum` is null)."
        },
        "verdict": {
          "$ref": "#/$defs/PullVerdict"
        }
      },
      "required": [
        "verdict",
        "reached",
        "minimum",
        "at",
        "offset",
        "tolerance",
        "rounds",
        "raised",
        "largest_raise",
        "looks",
        "rest"
      ],
      "type": "object"
    },
    "PullNotMeasured": {
      "description": "A Form whose surface between the points is not measured: one with refinement, Match or a\nForm Surface.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "offset": {
          "description": "The offset asked for (mm).",
          "format": "double",
          "type": "number"
        },
        "reached": {
          "type": "boolean"
        },
        "reason": {
          "$ref": "#/$defs/PullReason"
        },
        "verdict": {
          "$ref": "#/$defs/PullVerdict"
        }
      },
      "required": [
        "verdict",
        "reached",
        "reason",
        "offset"
      ],
      "type": "object"
    },
    "PullReason": {
      "description": "Why a verdict is `unproven` or `not_measured`. `work_limit`: the kernel's work limit for one\npull was reached. `target_surface`: a face of the target has a surface the proof does not\nbound, or no boundary (a whole sphere or torus without a loop). `target_tolerance`: the target's own tolerance is too coarse for the offset's\ntolerance. `side`: the side of the target's material could not be decided at a place.\n`sheet`: a surface body without an offset, which has no side to keep to. `failed`: the kernel\nfailed on the Form or the target. `form_kind`: the Form has refinement, Match or is a Form\nSurface.",
      "enum": [
        "work_limit",
        "target_surface",
        "target_tolerance",
        "side",
        "sheet",
        "failed",
        "form_kind"
      ],
      "type": "string"
    },
    "PullReply": {
      "description": "What a Pull did: `pull` in the reply of `form.prototype.pull` and of its preview.",
      "properties": {
        "clearance": {
          "$ref": "#/$defs/PullClearance",
          "description": "How the evaluated Form stands against the target."
        },
        "distance": {
          "description": "The smallest and the largest signed distance of the pulled points from the target's\nmaterial now (mm); null where one of them could not be measured.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "largest_move": {
          "description": "The farthest a pulled point went (mm).",
          "format": "double",
          "type": "number"
        },
        "offset": {
          "description": "The offset asked for (mm).",
          "format": "double",
          "type": "number"
        },
        "points": {
          "description": "Where each of them is now (mm), in the order of `vertices`.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "type": "array"
        },
        "pulled": {
          "description": "How many points were pulled.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "skipped": {
          "description": "How many selected points stay where they were.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "skipped_points": {
          "description": "Each point that stays, with the reason.",
          "items": {
            "$ref": "#/$defs/PullSkipped"
          },
          "type": "array"
        },
        "vertices": {
          "description": "The pulled Form points, by id.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "vertices",
        "points",
        "pulled",
        "skipped",
        "skipped_points",
        "largest_move",
        "offset",
        "distance",
        "clearance"
      ],
      "type": "object"
    },
    "PullSkip": {
      "description": "Why a selected point was not pulled. `unmeasured`: the target could not be measured there.\n`no_direction`: the Form has no normal there to pull along. `no_crossing`: the line meets no\nface of the target. `occluded`: another face of the target lies in front of the picked ones\nalong the line. `out_of_reach`: it would land farther away than `max_distance`.\n`unclassified`: the kernel could not tell the target's inside from its outside there.\n`touching`: the line only touches the target. `no_normal`: the target has no normal at the\npoint lying on it. `offset_unreachable`: no place at the offset was found (a gap too narrow,\na line along a face, or a way that passes through the target before it comes to the\noffset: the place found lies behind a thin part of it). `across_sheet`: the place at the offset lies across a surface body, so the point\nwould change sides. `mirror_plane`: the point lies on the Form's mirror plane and stays on\nit, and its place at the offset is straight off the plane, so the plane lets it go nowhere\n(a point the plane lets go part of its way is pulled that far, and `distance` tells how far\nfrom the target the pulled points are). `locked`: a point of a Form Surface's\nfixed rim. `frozen`: a frozen point, which edits leave where it is; unfreeze it to pull it.",
      "enum": [
        "unmeasured",
        "no_direction",
        "no_crossing",
        "occluded",
        "out_of_reach",
        "unclassified",
        "touching",
        "no_normal",
        "offset_unreachable",
        "across_sheet",
        "mirror_plane",
        "locked",
        "frozen"
      ],
      "type": "string"
    },
    "PullSkipped": {
      "description": "A selected point a Pull left where it was.",
      "properties": {
        "distance": {
          "description": "With `offset_unreachable`: the signed distance from the target's material (mm) where the\npoint came nearest the offset; left out where its way passes through the target before\nit comes to the offset.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "$ref": "#/$defs/PullSkip"
        },
        "vertex": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "vertex",
        "reason"
      ],
      "type": "object"
    },
    "PullStanding": {
      "description": "How a part of the Form stands against the target.",
      "properties": {
        "at": {
          "description": "Where that was measured (mm).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "minimum": {
          "description": "The smallest signed distance from the target's material measured on the part (mm).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "reached": {
          "description": "True only where the offset is proved for every point of the part (`kept`).",
          "type": "boolean"
        },
        "reason": {
          "anyOf": [
            {
              "$ref": "#/$defs/PullReason"
            },
            {
              "type": "null"
            }
          ],
          "description": "Why the verdict is `unproven` or `not_measured`."
        },
        "verdict": {
          "$ref": "#/$defs/PullVerdict"
        }
      },
      "required": [
        "verdict",
        "reached",
        "minimum",
        "at"
      ],
      "type": "object"
    },
    "PullTried": {
      "description": "Raises a Pull tried and did not keep.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "largest_raise": {
          "description": "The largest of them (mm).",
          "format": "double",
          "type": "number"
        },
        "minimum": {
          "description": "The smallest distance measured with them (mm); null where they were not made, because\none of them would have passed through a surface body.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "minimum",
        "largest_raise"
      ],
      "type": "object"
    },
    "PullVerdict": {
      "description": "`kept` is proved for the whole part, `broken` is measured at `at`; `unproven` is neither;\n`not_measured` where there is nothing to prove against.",
      "enum": [
        "kept",
        "broken",
        "unproven",
        "not_measured"
      ],
      "type": "string"
    },
    "ResultKind": {
      "description": "What a Form makes when it is finished: a solid (its cage must be closed) or a surface body.",
      "enum": [
        "solid",
        "surface"
      ],
      "type": "string"
    },
    "WeldReply": {
      "description": "What a Weld within a distance joined: `weld` in the reply of `form.prototype.topology` and\n`form.prototype.weld`, and of their previews. `points` points became `into` points.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "into": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "points": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "points",
        "into"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "active": {
      "type": "boolean"
    },
    "consumed_features": {
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "edge_creases": true,
    "edit_curve": {
      "anyOf": [
        {
          "$ref": "#/$defs/EditCurveReply"
        },
        {
          "type": "null"
        }
      ],
      "description": "The curve of Edit by Curve, in its own reply and in its preview's: its handles, the\nchain's points in order and the curve to draw."
    },
    "editing_feature": {
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "faces": {
      "items": {
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "finish_options": {
      "anyOf": [
        {
          "$ref": "#/$defs/FinishOptions"
        },
        {
          "type": "null"
        }
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "frozen": {
      "description": "Frozen points: logical point IDs that edits leave where they are.",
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
    "hierarchy": true,
    "imported": true,
    "interpolate": {
      "anyOf": [
        {
          "$ref": "#/$defs/InterpolateReply"
        },
        {
          "type": "null"
        }
      ],
      "description": "What Interpolate did, in its own reply and in its preview's: how many points the surface\nnow passes through, how far they moved and what is left."
    },
    "isolated": {
      "description": "Only the active Form is shown while sculpting.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "levels": {
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "loop_seams": {
      "description": "Logical seam edges created by base cage Insert Loop.",
      "items": {
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "make_circular": {
      "description": "What Make Circular did: groups (of one point per sector), fixed (points on the axis), moved,\nlargest_move, mismatched, deviation."
    },
    "make_symmetric": {
      "description": "What Make Symmetric did: groups (mirrored pairs), fixed (points on the plane), moved,\nlargest_move, mismatched, deviation."
    },
    "match_report": true,
    "matching": true,
    "parameters": true,
    "parts": {
      "items": true,
      "type": [
        "array",
        "null"
      ]
    },
    "pipe": true,
    "pipe_segments": {
      "items": true,
      "type": [
        "array",
        "null"
      ]
    },
    "placement": true,
    "points": {
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "profile": true,
    "pull": {
      "anyOf": [
        {
          "$ref": "#/$defs/PullReply"
        },
        {
          "type": "null"
        }
      ],
      "description": "What Pull did, in its own reply and in its preview's: the points it moved and left, and\nwhether the evaluated Form keeps the offset."
    },
    "redo": {
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "repair": {
      "description": "Retained authoring data whose external support needs explicit reattachment (null when\nthere is none).",
      "type": [
        "string",
        "null"
      ]
    },
    "result": {
      "anyOf": [
        {
          "$ref": "#/$defs/ResultKind"
        },
        {
          "type": "null"
        }
      ],
      "description": "What Finish makes, solid or surface; null for a Form saved before the choice (a closed\ncage makes a solid, an open one a surface)."
    },
    "revision": {
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "spun_edges": {
      "description": "Where the edges turned by Spin Edge went, in the order they were given.",
      "items": {
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "symmetry": {
      "description": "The Form's own mirror plane through its origin (0 YZ, 1 XZ, 2 XY); null with symmetry off,\nbut also with circular symmetry and a mirror about another plane, an offset one included.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "symmetry_axis": {
      "description": "The axis of circular symmetry: {origin, dir, sectors}, origin and dir in the editor's frame\n(mm); absent with a mirror or symmetry off."
    },
    "symmetry_off": {
      "description": "true when this Weld or Unweld, or its preview, turned symmetry off because the result can't\nkeep it; absent otherwise.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "symmetry_plane": {
      "description": "The mirror plane whenever the Form is mirrored (not with circular symmetry): {origin,\nnormal} in mm in the editor's frame."
    },
    "tool_preview": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "triangles": {
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "undo": {
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "vertex_creases": true,
    "weld": {
      "anyOf": [
        {
          "$ref": "#/$defs/WeldReply"
        },
        {
          "type": "null"
        }
      ],
      "description": "What a Weld within a distance joined, in its own reply and in its preview's."
    }
  },
  "required": [
    "active"
  ],
  "title": "Reply",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sketch and optional curves, or body and optional edges: one open or closed profile of at most 128 curves in one half-plane beside the axis; axis: as solid.revolve takes it, a line of the profile's sketch (a construction line too), {sketch, curve}, x|y, X|Y|Z, a construction axis, {origin?, dir} or {edge|face: [x,y,z]}, in the sketch plane of a sketched profile, kept by the open Form when left out; angle?: degrees, 0.001..360 either way (360), positive towards the sketch normal's side as solid.revolve turns, right-handed about the axis for a profile of edges or 3D curves; symmetric?: false; segments?: 1..256 along the profile (16); around?: 1..256 around the axis (16), where the profile meets the axis raised to the next multiple of 8 for a full turn, and of 2 for each started quarter of a partial one, at most 1875 cage faces in all; corner_angle?: degrees, 1..180 (30), a sharper turn of the profile stays a sharp edge and a profile that leaves the axis at more makes a pointed tip; caps?: true, close a partial turn of a closed profile. regenerate?: false, required to replace a sculpted cage.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "form.revolve",
  "label": "Form Revolve",
  "panel": "FORMS",
  "params": "sketch and optional curves, or body and optional edges: one open or closed profile of at most 128 curves in one half-plane beside the axis; axis: as solid.revolve takes it, a line of the profile's sketch (a construction line too), {sketch, curve}, x|y, X|Y|Z, a construction axis, {origin?, dir} or {edge|face: [x,y,z]}, in the sketch plane of a sketched profile, kept by the open Form when left out; angle?: degrees, 0.001..360 either way (360), positive towards the sketch normal's side as solid.revolve turns, right-handed about the axis for a profile of edges or 3D curves; symmetric?: false; segments?: 1..256 along the profile (16); around?: 1..256 around the axis (16), where the profile meets the axis raised to the next multiple of 8 for a full turn, and of 2 for each started quarter of a partial one, at most 1875 cage faces in all; corner_angle?: degrees, 1..180 (30), a sharper turn of the profile stays a sharp edge and a profile that leaves the axis at more makes a pointed tip; caps?: true, close a partial turn of a closed profile. regenerate?: false, required to replace a sculpted cage.",
  "ribbon": [
    {
      "group": "Forms",
      "in_menu": true,
      "label": "Form Revolve",
      "tab": "Surface"
    },
    {
      "group": "Create",
      "in_menu": false,
      "label": "Form Revolve",
      "tab": "Form"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SURFACE"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
