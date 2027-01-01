{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.create",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.create.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.create.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.create.json)

## Input JSON Schema

The keys of a \`sketch.create\` call.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` activate_part ` | ` boolean \| null ` | No | Only on a face of a body of another component than the active one: activate that component at the picked placement first, as \`component.activate\` would, and make the sketch there. It stays active afterwards and the reply's \`activated\` names it. Default: false. | default: ` null ` |
| ` attachment ` | [` AttachmentParams `](#input-json-schema-type-attachmentparams) \| ` null ` | No | Optional local origin, axis alignment, offsets and rotations on the support. |  |
| ` face ` | [` InsidePlane `](#input-json-schema-type-insideplane) | No | Refused: it belongs inside \`plane\`. |  |
| ` flip ` | [` Flip `](#input-json-schema-type-flip) \| ` null ` | No | Not on a face: sketch the plane from its other side, so the normal and the default extrude direction are reversed. Default: false. |  |
| ` frame ` | [` Frame `](#input-json-schema-type-frame) \| ` null ` | No | Which coordinates an explicit plane is in. Default: world. Only for an explicit plane \`\{origin, x\_dir, y\_dir\}\`; the reply's \`frame\` says which, with a \`note\` when the active component is moved or turned. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The sketch's name. Default: numbered. | default: ` null ` |
| ` offset ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Move the plane this far along its normal (mm or a length expression), before \`flip\`. |  |
| ` origin ` | [` InsidePlane `](#input-json-schema-type-insideplane) | No | Refused: it belongs inside \`plane\`. |  |
| ` plane ` | [` SketchPlane `](#input-json-schema-type-sketchplane) | No | The plane to sketch on: XY, XZ or YZ (also Top, Front, Right), a construction plane's name or id, a picked planar face \`\{face: \[x, y, z\], body?, index?, path?, fixed?\}\`, or an explicit plane \`\{origin?, x\_dir, y\_dir\}\` in mm. Default: XY. On XY, the sketch's x and y run along world +X and +Y; on XZ, +X and -Z; on YZ, +Y and +Z. A face of a sheet metal body attaches to its panel instead, in the flat pattern's coordinates; \`fixed: true\` keeps the plane where the face is now. A named plane is the active component's own. |  |
| ` project_edges ` | ` boolean \| null ` | No | Only on a picked face: project the face's edges into the sketch. Default: the session's Auto Project setting. | default: ` null ` |
| ` view ` | ` integer \| null ` | No | Open Model view to edit in; defaults to the focused or most recent Model view. | default: ` null `; minimum: ` 1 `; maximum: ` 9007199254740992 `; format: ` "uint64" ` |
| ` x_dir ` | [` InsidePlane `](#input-json-schema-type-insideplane) | No | Refused: it belongs inside \`plane\`. |  |
| ` y_dir ` | [` InsidePlane `](#input-json-schema-type-insideplane) | No | Refused: it belongs inside \`plane\`. |  |


### Structure: ` attachment `

- ` anyOf 1 ` — [` AttachmentParams `](#input-json-schema-type-attachmentparams)
- ` anyOf 2 ` — ` null `

### Structure: ` flip `

- ` anyOf 1 ` — [` Flip `](#input-json-schema-type-flip)
- ` anyOf 2 ` — ` null `

### Structure: ` frame `

- ` anyOf 1 ` — [` Frame `](#input-json-schema-type-frame)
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


#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type Flip

` boolean ` \| ` string `

false keeps the plane's own side; true turns it about its y axis (about x when y does not point upward) so the sketch's y axis stays upward; "x" or "y" (any case) turns it about that axis of the plane.

- ` anyOf 1 ` — ` boolean `
- ` anyOf 2 ` — ` string `: pattern: ` "^[xXyY]$" `

#### Input JSON Schema type Frame

` string `

Which coordinates an explicit plane is in: \`world\` (the default) or the active component's own, \`component\`. enum: ` ["world", "component"] `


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

#### Input JSON Schema type InsidePlane

` not specified `

Not taken here, in any form: the call is refused, and the message says where it belongs. Put it inside \`plane\`.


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

#### Input JSON Schema type SketchPlane

` string ` \| ` integer ` \| ` object ` \| ` object `

A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, a picked planar face \{"face": \[x, y, z\], "body"?, "index"?, "path"?, "fixed"?\}, or an explicit plane \{"origin"?, "x\_dir", "y\_dir"\}: two directions \[x, y, z\] that aren't parallel and an origin in mm, each coordinate a number or a length expression (default: the origin); an origin with parameters in it is kept, and the sketch follows them.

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
    - ` origin ` — [` PointExpr3 `](#input-json-schema-type-pointexpr3) \| ` null `
        - ` anyOf 1 ` — [` PointExpr3 `](#input-json-schema-type-pointexpr3)
        - ` anyOf 2 ` — ` null `
    - ` x_dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)
    - ` y_dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)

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
    "Flip": {
      "anyOf": [
        {
          "type": "boolean"
        },
        {
          "pattern": "^[xXyY]$",
          "type": "string"
        }
      ],
      "description": "false keeps the plane's own side; true turns it about its y axis (about x when y does not point upward) so the sketch's y axis stays upward; \"x\" or \"y\" (any case) turns it about that axis of the plane."
    },
    "Frame": {
      "description": "Which coordinates an explicit plane is in: `world` (the default) or the active component's\nown, `component`.",
      "enum": [
        "world",
        "component"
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
    "InsidePlane": {
      "description": "Not taken here, in any form: the call is refused, and the message says where it belongs. Put it inside `plane`.",
      "not": {}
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
    "SketchPlane": {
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
                  "$ref": "#/$defs/PointExpr3"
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
      "description": "A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, a picked planar face {\"face\": [x, y, z], \"body\"?, \"index\"?, \"path\"?, \"fixed\"?}, or an explicit plane {\"origin\"?, \"x_dir\", \"y_dir\"}: two directions [x, y, z] that aren't parallel and an origin in mm, each coordinate a number or a length expression (default: the origin); an origin with parameters in it is kept, and the sketch follows them."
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
  "description": "The keys of a `sketch.create` call.",
  "properties": {
    "activate_part": {
      "default": null,
      "description": "Only on a face of a body of another component than the active one: activate that\ncomponent at the picked placement first, as `component.activate` would, and make the\nsketch there. It stays active afterwards and the reply's `activated` names it. Default:\nfalse.",
      "type": [
        "boolean",
        "null"
      ]
    },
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
    "face": {
      "$ref": "#/$defs/InsidePlane",
      "description": "Refused: it belongs inside `plane`."
    },
    "flip": {
      "anyOf": [
        {
          "$ref": "#/$defs/Flip"
        },
        {
          "type": "null"
        }
      ],
      "description": "Not on a face: sketch the plane from its other side, so the normal and the default\nextrude direction are reversed. Default: false."
    },
    "frame": {
      "anyOf": [
        {
          "$ref": "#/$defs/Frame"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "Which coordinates an explicit plane is in. Default: world. Only for an explicit plane\n`{origin, x_dir, y_dir}`; the reply's `frame` says which, with a `note` when the active\ncomponent is moved or turned."
    },
    "name": {
      "default": null,
      "description": "The sketch's name. Default: numbered.",
      "type": [
        "string",
        "null"
      ]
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
      "description": "Move the plane this far along its normal (mm or a length expression), before `flip`."
    },
    "origin": {
      "$ref": "#/$defs/InsidePlane",
      "description": "Refused: it belongs inside `plane`."
    },
    "plane": {
      "$ref": "#/$defs/SketchPlane",
      "description": "The plane to sketch on: XY, XZ or YZ (also Top, Front, Right), a construction plane's\nname or id, a picked planar face `{face: [x, y, z], body?, index?, path?, fixed?}`, or an\nexplicit plane `{origin?, x_dir, y_dir}` in mm. Default: XY. On XY, the sketch's x and y\nrun along world +X and +Y; on XZ, +X and -Z; on YZ, +Y and +Z. A face of a sheet metal\nbody attaches to its panel instead, in the flat pattern's coordinates; `fixed: true` keeps\nthe plane where the face is now. A named plane is the active component's own."
    },
    "project_edges": {
      "default": null,
      "description": "Only on a picked face: project the face's edges into the sketch. Default: the session's\nAuto Project setting.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "view": {
      "default": null,
      "description": "Open Model view to edit in; defaults to the focused or most recent Model view.",
      "format": "uint64",
      "maximum": 9007199254740992,
      "minimum": 1,
      "type": [
        "integer",
        "null"
      ]
    },
    "x_dir": {
      "$ref": "#/$defs/InsidePlane",
      "description": "Refused: it belongs inside `plane`."
    },
    "y_dir": {
      "$ref": "#/$defs/InsidePlane",
      "description": "Refused: it belongs inside `plane`."
    }
  },
  "title": "CreateParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.create\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` attachment ` | [` Attachment `](#output-json-schema-type-attachment) \| ` null ` | Yes | How the sketch is attached to its plane. |  |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` projected ` | ` string \| null ` | Yes | On a face, the link id of the face's projected edges; null when none were projected. |  |
| ` sketch ` | ` integer ` | Yes | The new sketch's feature id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` sketching_view ` | ` integer ` | Yes | The Model view owning this sketch edit. Runtime identity, not a design feature. | minimum: ` 0 `; format: ` "uint64" ` |
| ` activated ` | [` Activated `](#output-json-schema-type-activated) \| ` null ` | No | With \`activate\_part\`, when it made another component active. |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` frame ` | [` Frame `](#output-json-schema-type-frame) \| ` null ` | No | For an explicit plane: which coordinates it was read in. |  |
| ` note ` | ` string \| null ` | No | With a world \`frame\`, when the active component is moved or turned: that the plane was stored at its world place in the component. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` activated `

- ` anyOf 1 ` — [` Activated `](#output-json-schema-type-activated)
- ` anyOf 2 ` — ` null `

### Structure: ` attachment `

- ` anyOf 1 ` — [` Attachment `](#output-json-schema-type-attachment)
- ` anyOf 2 ` — ` null `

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

### Structure: ` frame `

- ` anyOf 1 ` — [` Frame `](#output-json-schema-type-frame)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type Activated

` object `

The component \`activate\_part\` made active.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` path ` | ` array ` of (` integer `) | Yes | The placement's occurrence path (empty at the root). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Attachment

` string `

How a new sketch is attached to its plane: \`exact\_face\`, \`internal\_legacy\_face\` or \`fixed\`. enum: ` ["exact_face", "internal_legacy_face", "fixed"] `


#### Output JSON Schema type Frame

` string `

Which coordinates an explicit plane is in: \`world\` (the default) or the active component's own, \`component\`. enum: ` ["world", "component"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Activated": {
      "description": "The component `activate_part` made active.",
      "properties": {
        "component": {
          "description": "The component, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "path": {
          "description": "The placement's occurrence path (empty at the root).",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "component",
        "path"
      ],
      "type": "object"
    },
    "Attachment": {
      "description": "How a new sketch is attached to its plane: `exact_face`, `internal_legacy_face` or `fixed`.",
      "enum": [
        "exact_face",
        "internal_legacy_face",
        "fixed"
      ],
      "type": "string"
    },
    "Frame": {
      "description": "Which coordinates an explicit plane is in: `world` (the default) or the active component's\nown, `component`.",
      "enum": [
        "world",
        "component"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.create` returns.",
  "properties": {
    "activated": {
      "anyOf": [
        {
          "$ref": "#/$defs/Activated"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `activate_part`, when it made another component active."
    },
    "attachment": {
      "anyOf": [
        {
          "$ref": "#/$defs/Attachment"
        },
        {
          "type": "null"
        }
      ],
      "description": "How the sketch is attached to its plane."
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
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "frame": {
      "anyOf": [
        {
          "$ref": "#/$defs/Frame"
        },
        {
          "type": "null"
        }
      ],
      "description": "For an explicit plane: which coordinates it was read in."
    },
    "name": {
      "description": "Its name.",
      "type": "string"
    },
    "note": {
      "description": "With a world `frame`, when the active component is moved or turned: that the plane was\nstored at its world place in the component.",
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
    "projected": {
      "description": "On a face, the link id of the face's projected edges; null when none were projected.",
      "type": [
        "string",
        "null"
      ]
    },
    "sketch": {
      "description": "The new sketch's feature id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "sketching_view": {
      "description": "The Model view owning this sketch edit. Runtime identity, not a design feature.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "sketching_view",
    "sketch",
    "name",
    "projected",
    "attachment"
  ],
  "title": "CreateResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
plane: XY|XZ|YZ (sketch x, y along world +X, +Y on XY; +X, -Z on XZ; +Y, +Z on YZ) | construction plane name or id | {origin?: [x,y,z] in mm, default [0,0,0], each a number or a length expression (an origin whose expressions name parameters is kept, and the sketch follows them when they change), x_dir, y_dir} (in world coordinates unless frame says otherwise; a named plane is the active component's own) | {face: [world x,y,z], body?: exact world body, index?: face index, path?: complete occurrence ids, fixed?: bool}; new face attachments require a unique certified source (a flat face of a sheet metal body attaches to its panel instead, in the flat pattern's coordinates), fixed:true explicitly freezes the selected plane; attachment?: {origin?: point ref, along?: line ref or toward?: point ref, axis?: x|y, offset?: [dx,dy,dz], rotation?: [rx,ry,rz]} in local axes after flip; offset?: expr, flip?: bool | "x" | "y" (not on a face: sketch the plane from its other side, so the normal and the default extrude direction are reversed; a half turn about the plane's own x or y axis, true picks the one keeping the sketch's y axis upward; offset still moves along the unflipped normal), frame?: world (default) | component (which coordinates an explicit plane is in; the reply's `frame` says which, with a `note` when the active component is moved or turned), view?: open Model view id (defaults to focused or most recent Model), project_edges?: bool, activate_part?: bool (default false; on a face of a body of another component than the active one: activate that component at the picked placement first, as component.activate would, and make the sketch there; it stays active afterwards and the reply's `activated` names it), name?. The new sketch is left open for editing: the drawing commands work in it until sketch.finish or sketch.cancel
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "sketch",
  "id": "sketch.create",
  "label": "Create Sketch",
  "panel": "CREATE",
  "params": "plane: XY|XZ|YZ (sketch x, y along world +X, +Y on XY; +X, -Z on XZ; +Y, +Z on YZ) | construction plane name or id | {origin?: [x,y,z] in mm, default [0,0,0], each a number or a length expression (an origin whose expressions name parameters is kept, and the sketch follows them when they change), x_dir, y_dir} (in world coordinates unless frame says otherwise; a named plane is the active component's own) | {face: [world x,y,z], body?: exact world body, index?: face index, path?: complete occurrence ids, fixed?: bool}; new face attachments require a unique certified source (a flat face of a sheet metal body attaches to its panel instead, in the flat pattern's coordinates), fixed:true explicitly freezes the selected plane; attachment?: {origin?: point ref, along?: line ref or toward?: point ref, axis?: x|y, offset?: [dx,dy,dz], rotation?: [rx,ry,rz]} in local axes after flip; offset?: expr, flip?: bool | \"x\" | \"y\" (not on a face: sketch the plane from its other side, so the normal and the default extrude direction are reversed; a half turn about the plane's own x or y axis, true picks the one keeping the sketch's y axis upward; offset still moves along the unflipped normal), frame?: world (default) | component (which coordinates an explicit plane is in; the reply's `frame` says which, with a `note` when the active component is moved or turned), view?: open Model view id (defaults to focused or most recent Model), project_edges?: bool, activate_part?: bool (default false; on a face of a body of another component than the active one: activate that component at the picked placement first, as component.activate would, and make the sketch there; it stays active afterwards and the reply's `activated` names it), name?. The new sketch is left open for editing: the drawing commands work in it until sketch.finish or sketch.cancel",
  "ribbon": [
    {
      "group": "Sketch",
      "in_menu": false,
      "label": "New Sketch",
      "tab": "Model"
    },
    {
      "group": "Sketch",
      "in_menu": false,
      "label": "New Sketch",
      "tab": "Surface"
    },
    {
      "group": "Sketch",
      "in_menu": false,
      "label": "New Sketch",
      "tab": "Sheet Metal"
    },
    {
      "group": "Sketch",
      "in_menu": false,
      "label": "New Sketch",
      "tab": "Weldments"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | metadata changed | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | input: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | metadata changed | input: modified |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
