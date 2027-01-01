{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.redefine",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.redefine.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.redefine.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.redefine.json)

## Input JSON Schema

Move a sketch to another plane, keeping its geometry and its dimension names: an origin or construction plane, an explicit plane, or a planar face of the model. A face it follows is refused where the sketch's own geometry would depend on later features. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sketch ` | [` SketchKey `](#input-json-schema-type-sketchkey) | Yes | The sketch to move, by feature id or name. |  |
| ` attachment ` | [` AttachmentParams `](#input-json-schema-type-attachmentparams) \| ` null ` | No | Optional local origin, axis alignment, offsets and rotations on the support. |  |
| ` author_path ` | [` AuthorPath `](#input-json-schema-type-authorpath) | No | The placement the sketch is authored in, as occurrence ids from the outermost down. Default: the sketch's saved one, else the active occurrence, else the component's only placement; a component sketch in a design with several placements needs it. |  |
| ` flip ` | [` SketchFlip `](#input-json-schema-type-sketchflip) \| ` null ` | No | Not on a face: \`true\`, \`"x"\` or \`"y"\` turns the new plane half way about that in-plane axis (as \`sketch.create\`'s \`flip\`), \`false\` keeps the new plane's own side. Default: when the new plane faces the other way, it is turned so the sketch keeps facing the way it did and stays upright (the reply's \`flip\` says about which axis). | default: ` null ` |
| ` frame ` | [` PlaneFrame `](#input-json-schema-type-planeframe) \| ` null ` | No | For an explicit plane \`\{origin, x\_dir, y\_dir\}\`: whether it is in the world's or the component's own coordinates. Default: world. A named plane or a face takes none. | default: ` null ` |
| ` offset ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Move the plane this far along its normal (mm or a length expression). Default: 0. |  |
| ` plane ` | [` CanvasPlane `](#input-json-schema-type-canvasplane) | No | The new plane, as \`sketch.create\` takes it. Omit to edit just the attachment on the current support. |  |


### Structure: ` attachment `

- ` anyOf 1 ` — [` AttachmentParams `](#input-json-schema-type-attachmentparams)
- ` anyOf 2 ` — ` null `

### Structure: ` flip `

- ` anyOf 1 ` — [` SketchFlip `](#input-json-schema-type-sketchflip)
- ` anyOf 2 ` — ` null `

### Structure: ` frame `

- ` anyOf 1 ` — [` PlaneFrame `](#input-json-schema-type-planeframe)
- ` anyOf 2 ` — ` null `

### Structure: ` offset `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AngleExpr

` number ` \| ` string `

An angle: a number of degrees, or an expression such as "30 deg" or "a / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type AttachmentAxis

` string `

Which in-plane axis to align with a direction. enum: ` ["x", "y"] `


#### Input JSON Schema type AttachmentParams

` object `

Place the local frame on its support after any offset and flip or reversal.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` along ` | [` GeoRef `](#input-json-schema-type-georef) \| ` null ` | No | Project a line or axis onto the support for the direction. Excludes toward. |  |
| ` axis ` | [` AttachmentAxis `](#input-json-schema-type-attachmentaxis) \| ` null ` | No | Which axis follows along or toward. Defaults to x. |  |
| ` offset ` | ` array \| null ` | No | Translate along local X, Y and Z before rotating. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | [` GeoRef `](#input-json-schema-type-georef) \| ` null ` | No | Project this point onto the support for the local origin. |  |
| ` rotation ` | ` array \| null ` | No | Rotate about successive local X, Y and Z axes at the translated origin, in that order. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` toward ` | [` GeoRef `](#input-json-schema-type-georef) \| ` null ` | No | Aim from the local origin toward this point projected onto the support. Excludes along. |  |


#### Input JSON Schema type AuthorPath

` array ` of (` integer `)

Occurrence ids, outermost first: at most 64 whole numbers above 0. maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 1 `

#### Input JSON Schema type CanvasPlane

` string ` \| ` integer ` \| ` object ` \| ` object `

A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, a picked planar face \{"face": \[x, y, z\], "body"?, "index"?, "path"?, "fixed"?\}, or an explicit plane \{"origin"?, "x\_dir", "y\_dir"\}: two directions \[x, y, z\] that aren't parallel and an origin in mm, numbers only (default: the origin).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
- ` anyOf 3 ` — ` object `
    - ` body ` — ` string `: Goes with \`index\`: give both or neither. minLength: ` 1 `
    - ` face ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
    - ` fixed ` — ` boolean `
    - ` index ` — ` integer `: Goes with \`body\`: give both or neither. minimum: ` 0 `
    - ` path ` — ` array ` of (` integer `): maxItems: ` 64 `
        - ` Array item ` — ` integer `: minimum: ` 1 `
- ` anyOf 4 ` — ` object `
    - ` origin ` — [` Point3 `](#input-json-schema-type-point3) \| ` null `
        - ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
        - ` anyOf 2 ` — ` null `
    - ` x_dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)
    - ` y_dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)

#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type FlipAxis

` string `

The in-plane axis a half turn is about. enum: ` ["x", "y"] `


#### Input JSON Schema type GeoRef

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` not specified ` \| ` not specified ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` string `

Geometry to build from, the first of these forms that fits: a reference as saved (\{"type": …\}, as timeline.inspect gives one back); a point in mm on a face, edge or vertex of a body (\{"face": \[x, y, z\]\}, \{"edge": …\} or \{"vertex": …\}), kept by its persistent name; a sketch's point or curve (\{"sketch": id or name, "point" or "curve": its id\}); a fixed point \{"point": \[x, y, z\]\}; a plane \{"plane": …\}; an axis \{"axis": X, Y, Z or a construction axis's name\}; a construction point \{"construct\_point": name\}; or a plane's name.

- ` anyOf 1 ` — ` object `
    - ` type ` — ` enum ` (required in this object): enum: ` ["point", "datum", "origin", "vertex", "edge", "face", "plane", "world", "axis", "construct_point", "sketch_point", "sketch_curve", "sketch_plane", "snap"] `
- ` anyOf 2 ` — ` object `
    - ` face ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 3 ` — ` object `
    - ` edge ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 4 ` — ` object `
    - ` vertex ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 5 ` — ` not specified ` \| ` not specified `
    - ` sketch ` — [` SketchRef `](#input-json-schema-type-sketchref) (required in this object)
    - ` anyOf 1 ` — ` not specified `
        - ` point ` — ` string ` (required in this object)
    - ` anyOf 2 ` — ` not specified `
        - ` curve ` — ` string ` (required in this object)
- ` anyOf 6 ` — ` object `
    - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 7 ` — ` object `
    - ` plane ` — [` Plane `](#input-json-schema-type-plane) (required in this object)
- ` anyOf 8 ` — ` object `
    - ` axis ` — ` string ` (required in this object)
- ` anyOf 9 ` — ` object `
    - ` construct_point ` — ` string ` (required in this object)
- ` anyOf 10 ` — ` string `

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Plane

` string ` \| ` integer ` \| ` not specified ` \| ` not specified `

A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, or an explicit plane \{"origin"?, "x\_dir", "y\_dir"\} or \{"origin"?, "normal"\}: directions \[x, y, z\] (two that aren't parallel, or a normal that isn't zero; the two directions win over normal when both are points) and an origin in mm, each coordinate a number or a length expression (default: the origin).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
- ` anyOf 3 ` — ` not specified ` \| ` not specified `
    - ` origin ` — [` PointExpr3 `](#input-json-schema-type-pointexpr3)
    - ` anyOf 1 ` — ` not specified `
        - ` x_dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)
        - ` y_dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)
    - ` anyOf 2 ` — ` not specified `
        - ` normal ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)

#### Input JSON Schema type PlaneFrame

` string `

The coordinates an explicit plane \`\{origin, x\_dir, y\_dir\}\` is given in: \`world\` or \`component\`, the component's own. (No doc on the variants: they would make the schema a \`oneOf\` of constants instead of a plain \`enum\`.); enum: ` ["world", "component"] `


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

#### Input JSON Schema type SketchFlip

` boolean ` \| [` FlipAxis `](#input-json-schema-type-flipaxis)

A sketch plane's half turn: \`true\` or either in-plane axis.

- ` anyOf 1 ` — ` boolean `
- ` anyOf 2 ` — [` FlipAxis `](#input-json-schema-type-flipaxis)

#### Input JSON Schema type SketchKey

` number \| string `

A sketch's feature id (a number) or its name.


#### Input JSON Schema type SketchRef

` number \| string `

A sketch's feature id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "AngleExpr": {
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
      "description": "An angle: a number of degrees, or an expression such as \"30 deg\" or \"a / 2\"."
    },
    "AttachmentAxis": {
      "description": "Which in-plane axis to align with a direction.",
      "enum": [
        "x",
        "y"
      ],
      "type": "string"
    },
    "AttachmentParams": {
      "additionalProperties": false,
      "description": "Place the local frame on its support after any offset and flip or reversal.",
      "properties": {
        "along": {
          "anyOf": [
            {
              "$ref": "#/$defs/GeoRef"
            },
            {
              "type": "null"
            }
          ],
          "description": "Project a line or axis onto the support for the direction. Excludes toward."
        },
        "axis": {
          "anyOf": [
            {
              "$ref": "#/$defs/AttachmentAxis"
            },
            {
              "type": "null"
            }
          ],
          "description": "Which axis follows along or toward. Defaults to x."
        },
        "offset": {
          "description": "Translate along local X, Y and Z before rotating.",
          "items": {
            "$ref": "#/$defs/LengthExpr"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "origin": {
          "anyOf": [
            {
              "$ref": "#/$defs/GeoRef"
            },
            {
              "type": "null"
            }
          ],
          "description": "Project this point onto the support for the local origin."
        },
        "rotation": {
          "description": "Rotate about successive local X, Y and Z axes at the translated origin, in that order.",
          "items": {
            "$ref": "#/$defs/AngleExpr"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "toward": {
          "anyOf": [
            {
              "$ref": "#/$defs/GeoRef"
            },
            {
              "type": "null"
            }
          ],
          "description": "Aim from the local origin toward this point projected onto the support. Excludes along."
        }
      },
      "type": "object"
    },
    "AuthorPath": {
      "description": "Occurrence ids, outermost first: at most 64 whole numbers above 0.",
      "items": {
        "minimum": 1,
        "type": "integer"
      },
      "maxItems": 64,
      "type": "array"
    },
    "CanvasPlane": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "maximum": 18446744073709551615,
          "minimum": 0,
          "type": "integer"
        },
        {
          "properties": {
            "body": {
              "description": "Goes with `index`: give both or neither.",
              "minLength": 1,
              "type": "string"
            },
            "face": {
              "$ref": "#/$defs/Point3"
            },
            "fixed": {
              "type": "boolean"
            },
            "index": {
              "description": "Goes with `body`: give both or neither.",
              "minimum": 0,
              "type": "integer"
            },
            "path": {
              "items": {
                "minimum": 1,
                "type": "integer"
              },
              "maxItems": 64,
              "type": "array"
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
              "face"
            ]
          },
          "properties": {
            "origin": {
              "anyOf": [
                {
                  "$ref": "#/$defs/Point3"
                },
                {
                  "type": "null"
                }
              ]
            },
            "x_dir": {
              "$ref": "#/$defs/Direction3"
            },
            "y_dir": {
              "$ref": "#/$defs/Direction3"
            }
          },
          "required": [
            "x_dir",
            "y_dir"
          ],
          "type": "object"
        }
      ],
      "description": "A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, a picked planar face {\"face\": [x, y, z], \"body\"?, \"index\"?, \"path\"?, \"fixed\"?}, or an explicit plane {\"origin\"?, \"x_dir\", \"y_dir\"}: two directions [x, y, z] that aren't parallel and an origin in mm, numbers only (default: the origin)."
    },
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
    "FlipAxis": {
      "description": "The in-plane axis a half turn is about.",
      "enum": [
        "x",
        "y"
      ],
      "type": "string"
    },
    "GeoRef": {
      "anyOf": [
        {
          "properties": {
            "type": {
              "enum": [
                "point",
                "datum",
                "origin",
                "vertex",
                "edge",
                "face",
                "plane",
                "world",
                "axis",
                "construct_point",
                "sketch_point",
                "sketch_curve",
                "sketch_plane",
                "snap"
              ]
            }
          },
          "required": [
            "type"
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
          "not": {
            "required": [
              "type"
            ]
          },
          "properties": {
            "vertex": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "vertex"
          ],
          "type": "object"
        },
        {
          "anyOf": [
            {
              "properties": {
                "point": {
                  "type": "string"
                }
              },
              "required": [
                "point"
              ]
            },
            {
              "properties": {
                "curve": {
                  "type": "string"
                }
              },
              "required": [
                "curve"
              ]
            }
          ],
          "not": {
            "anyOf": [
              {
                "required": [
                  "type"
                ]
              }
            ]
          },
          "properties": {
            "sketch": {
              "$ref": "#/$defs/SketchRef"
            }
          },
          "required": [
            "sketch"
          ],
          "type": "object"
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "type"
                ]
              },
              {
                "required": [
                  "sketch"
                ]
              }
            ]
          },
          "properties": {
            "point": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "point"
          ],
          "type": "object"
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "type"
                ]
              },
              {
                "required": [
                  "sketch"
                ]
              }
            ]
          },
          "properties": {
            "plane": {
              "$ref": "#/$defs/Plane"
            }
          },
          "required": [
            "plane"
          ],
          "type": "object"
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "type"
                ]
              },
              {
                "required": [
                  "sketch"
                ]
              },
              {
                "required": [
                  "plane"
                ]
              }
            ]
          },
          "properties": {
            "axis": {
              "type": "string"
            }
          },
          "required": [
            "axis"
          ],
          "type": "object"
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "type"
                ]
              },
              {
                "required": [
                  "sketch"
                ]
              },
              {
                "required": [
                  "plane"
                ]
              }
            ]
          },
          "properties": {
            "construct_point": {
              "type": "string"
            }
          },
          "required": [
            "construct_point"
          ],
          "type": "object"
        },
        {
          "type": "string"
        }
      ],
      "description": "Geometry to build from, the first of these forms that fits: a reference as saved ({\"type\": …}, as timeline.inspect gives one back); a point in mm on a face, edge or vertex of a body ({\"face\": [x, y, z]}, {\"edge\": …} or {\"vertex\": …}), kept by its persistent name; a sketch's point or curve ({\"sketch\": id or name, \"point\" or \"curve\": its id}); a fixed point {\"point\": [x, y, z]}; a plane {\"plane\": …}; an axis {\"axis\": X, Y, Z or a construction axis's name}; a construction point {\"construct_point\": name}; or a plane's name."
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
    "Plane": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "maximum": 18446744073709551615,
          "minimum": 0,
          "type": "integer"
        },
        {
          "anyOf": [
            {
              "properties": {
                "x_dir": {
                  "$ref": "#/$defs/Direction3"
                },
                "y_dir": {
                  "$ref": "#/$defs/Direction3"
                }
              },
              "required": [
                "x_dir",
                "y_dir"
              ]
            },
            {
              "properties": {
                "normal": {
                  "$ref": "#/$defs/Direction3"
                }
              },
              "required": [
                "normal"
              ]
            }
          ],
          "properties": {
            "origin": {
              "$ref": "#/$defs/PointExpr3"
            }
          },
          "type": "object"
        }
      ],
      "description": "A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, or an explicit plane {\"origin\"?, \"x_dir\", \"y_dir\"} or {\"origin\"?, \"normal\"}: directions [x, y, z] (two that aren't parallel, or a normal that isn't zero; the two directions win over normal when both are points) and an origin in mm, each coordinate a number or a length expression (default: the origin)."
    },
    "PlaneFrame": {
      "description": "The coordinates an explicit plane `{origin, x_dir, y_dir}` is given in: `world` or\n`component`, the component's own. (No doc on the variants: they would make the schema a\n`oneOf` of constants instead of a plain `enum`.)",
      "enum": [
        "world",
        "component"
      ],
      "type": "string"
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
    "SketchFlip": {
      "anyOf": [
        {
          "type": "boolean"
        },
        {
          "$ref": "#/$defs/FlipAxis"
        }
      ],
      "description": "A sketch plane's half turn: `true` or either in-plane axis."
    },
    "SketchKey": {
      "description": "A sketch's feature id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "SketchRef": {
      "description": "A sketch's feature id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "plane"
      ]
    },
    {
      "not": {
        "anyOf": [
          {
            "required": [
              "offset"
            ]
          },
          {
            "required": [
              "flip"
            ]
          },
          {
            "required": [
              "frame"
            ]
          }
        ]
      },
      "required": [
        "attachment"
      ]
    }
  ],
  "description": "Move a sketch to another plane, keeping its geometry and its dimension names: an origin or\nconstruction plane, an explicit plane, or a planar face of the model. A face it follows is\nrefused where the sketch's own geometry would depend on later features. One undo step.",
  "properties": {
    "attachment": {
      "anyOf": [
        {
          "$ref": "#/$defs/AttachmentParams"
        },
        {
          "type": "null"
        }
      ],
      "description": "Optional local origin, axis alignment, offsets and rotations on the support."
    },
    "author_path": {
      "$ref": "#/$defs/AuthorPath",
      "description": "The placement the sketch is authored in, as occurrence ids from the outermost down. Default: the\nsketch's saved one, else the active occurrence, else the component's only placement; a\ncomponent sketch in a design with several placements needs it."
    },
    "flip": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchFlip"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "Not on a face: `true`, `\"x\"` or `\"y\"` turns the new plane half way about that in-plane axis\n(as `sketch.create`'s `flip`), `false` keeps the new plane's own side. Default: when the new\nplane faces the other way, it is turned so the sketch keeps facing the way it did and stays\nupright (the reply's `flip` says about which axis)."
    },
    "frame": {
      "anyOf": [
        {
          "$ref": "#/$defs/PlaneFrame"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "For an explicit plane `{origin, x_dir, y_dir}`: whether it is in the world's or the\ncomponent's own coordinates. Default: world. A named plane or a face takes none."
    },
    "offset": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Move the plane this far along its normal (mm or a length expression). Default: 0."
    },
    "plane": {
      "$ref": "#/$defs/CanvasPlane",
      "description": "The new plane, as `sketch.create` takes it. Omit to edit just the attachment on the current support."
    },
    "sketch": {
      "$ref": "#/$defs/SketchKey",
      "description": "The sketch to move, by feature id or name."
    }
  },
  "required": [
    "sketch"
  ],
  "title": "RedefineSketchParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.redefine\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` attachment ` | [` RedefineAttachment `](#output-json-schema-type-redefineattachment) \| ` null ` | Yes | How it is attached now. |  |
| ` sketch ` | ` integer ` | Yes | The sketch's feature id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` created ` | ` not specified ` | No | What the session reports for every sketch command: the ids of the points, curves, constraints and dimensions the sketch gained, \`\{points, curves, constraints, dimensions\}\`. The handler leaves it out; the session adds it. |  |
| ` failing ` | ` array ` of ([` FailingFeature `](#output-json-schema-type-failingfeature)) | No | Features that worked before and fail with the sketch on its new plane. Absent when there are none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` flip ` | [` FlipAxis `](#output-json-schema-type-flipaxis) \| ` null ` | No | When the new plane was turned half way: the in-plane axis it was turned about. |  |
| ` frame ` | [` PlaneFrame `](#output-json-schema-type-planeframe) \| ` null ` | No | For an explicit plane: the coordinates it was read in. |  |
| ` note ` | ` string \| null ` | No | For a world plane put into a component that is moved or turned: how it was stored. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` attachment `

- ` anyOf 1 ` — [` RedefineAttachment `](#output-json-schema-type-redefineattachment)
- ` anyOf 2 ` — ` null `

### Structure: ` failing `

- ` Array item ` — [` FailingFeature `](#output-json-schema-type-failingfeature)

### Structure: ` flip `

- ` anyOf 1 ` — [` FlipAxis `](#output-json-schema-type-flipaxis)
- ` anyOf 2 ` — ` null `

### Structure: ` frame `

- ` anyOf 1 ` — [` PlaneFrame `](#output-json-schema-type-planeframe)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type FailingFeature

` object `

A feature that worked before a change and now fails to build.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why it fails. |  |
| ` feature ` | ` string ` | Yes | The feature's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FlipAxis

` string `

The in-plane axis a half turn is about. enum: ` ["x", "y"] `


#### Output JSON Schema type PlaneFrame

` string `

The coordinates an explicit plane \`\{origin, x\_dir, y\_dir\}\` is given in: \`world\` or \`component\`, the component's own. (No doc on the variants: they would make the schema a \`oneOf\` of constants instead of a plain \`enum\`.); enum: ` ["world", "component"] `


#### Output JSON Schema type RedefineAttachment

` string `

How a redefined sketch is attached to its plane: \`exact\_face\` (to a face of a body, which it follows) or \`fixed\` (where it is: an origin, construction or explicit plane). enum: ` ["exact_face", "fixed"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FailingFeature": {
      "description": "A feature that worked before a change and now fails to build.",
      "properties": {
        "error": {
          "description": "Why it fails.",
          "type": "string"
        },
        "feature": {
          "description": "The feature's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "feature",
        "error"
      ],
      "type": "object"
    },
    "FlipAxis": {
      "description": "The in-plane axis a half turn is about.",
      "enum": [
        "x",
        "y"
      ],
      "type": "string"
    },
    "PlaneFrame": {
      "description": "The coordinates an explicit plane `{origin, x_dir, y_dir}` is given in: `world` or\n`component`, the component's own. (No doc on the variants: they would make the schema a\n`oneOf` of constants instead of a plain `enum`.)",
      "enum": [
        "world",
        "component"
      ],
      "type": "string"
    },
    "RedefineAttachment": {
      "description": "How a redefined sketch is attached to its plane: `exact_face` (to a face of a body, which it\nfollows) or `fixed` (where it is: an origin, construction or explicit plane).",
      "enum": [
        "exact_face",
        "fixed"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.redefine` returns.",
  "properties": {
    "attachment": {
      "anyOf": [
        {
          "$ref": "#/$defs/RedefineAttachment"
        },
        {
          "type": "null"
        }
      ],
      "description": "How it is attached now."
    },
    "created": {
      "description": "What the session reports for every sketch command: the ids of the points, curves,\nconstraints and dimensions the sketch gained, `{points, curves, constraints, dimensions}`.\nThe handler leaves it out; the session adds it."
    },
    "failing": {
      "description": "Features that worked before and fail with the sketch on its new plane. Absent when there are\nnone.",
      "items": {
        "$ref": "#/$defs/FailingFeature"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "flip": {
      "anyOf": [
        {
          "$ref": "#/$defs/FlipAxis"
        },
        {
          "type": "null"
        }
      ],
      "description": "When the new plane was turned half way: the in-plane axis it was turned about."
    },
    "frame": {
      "anyOf": [
        {
          "$ref": "#/$defs/PlaneFrame"
        },
        {
          "type": "null"
        }
      ],
      "description": "For an explicit plane: the coordinates it was read in."
    },
    "note": {
      "description": "For a world plane put into a component that is moved or turned: how it was stored.",
      "type": [
        "string",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The sketch's feature id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "sketch",
    "attachment"
  ],
  "title": "RedefineSketchResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sketch: id or name; plane?: as sketch.create (omit only to edit the attachment on the current support); attachment?: as sketch.create (omitted keeps it, null clears it); flip?: bool | "x" | "y" as sketch.create (not on a face; default: when the new plane faces the other way, it is turned so the sketch keeps facing the way it did and stays upright, and the reply's `flip` says about which axis; false keeps the new plane's own side); frame?: as sketch.create; author_path?: exact owner occurrence ids; explicitly rebinds or freezes the plane while preserving geometry and dimension names; a construction plane later in the timeline that the sketch can't use where it is moves the sketch to just after that plane in the same step (note says so), refused with why when the plane uses the sketch or the move breaks a feature; the reply's `failing?`: [{feature, error}] lists features that worked before and fail with the sketch on its new plane
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "plane",
  "id": "sketch.redefine",
  "label": "Redefine Sketch Plane",
  "panel": "",
  "params": "sketch: id or name; plane?: as sketch.create (omit only to edit the attachment on the current support); attachment?: as sketch.create (omitted keeps it, null clears it); flip?: bool | \"x\" | \"y\" as sketch.create (not on a face; default: when the new plane faces the other way, it is turned so the sketch keeps facing the way it did and stays upright, and the reply's `flip` says about which axis; false keeps the new plane's own side); frame?: as sketch.create; author_path?: exact owner occurrence ids; explicitly rebinds or freezes the plane while preserving geometry and dimension names; a construction plane later in the timeline that the sketch can't use where it is moves the sketch to just after that plane in the same step (note says so), refused with why when the plane uses the sketch or the move breaks a feature; the reply's `failing?`: [{feature, error}] lists features that worked before and fail with the sketch on its new plane",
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
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | input: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | metadata changed | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | input: modified, output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
