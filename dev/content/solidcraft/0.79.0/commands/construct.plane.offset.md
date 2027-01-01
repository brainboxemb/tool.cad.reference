{
  "referenceBackend": "solidcraft",
  "referenceCategory": "construct",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "construct.plane.offset",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/construct.plane.offset.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/construct.plane.offset.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/construct.plane.offset.json)

## Input JSON Schema

Add a construction plane parallel to \`base\`: \`offset\` away along its normal, or through a point.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` base ` | [` OffsetBase `](#input-json-schema-type-offsetbase) | Yes | The plane it is parallel to: a plane, a planar face (the plane's origin at its middle) or a sketch (its plane, the origin at the middle of its geometry). |  |
| ` attachment ` | [` AttachmentParams `](#input-json-schema-type-attachmentparams) \| ` null ` | No | Optional local origin, axis alignment, offsets and rotations on the support. |  |
| ` centred ` | ` boolean \| null ` | No | With a planar face as \`base\`: true (the default) puts the plane's origin at the face's middle, which it follows as the face changes; false keeps it where the world origin falls on the face, as Offset Planes made before had it, so an edit leaves such a plane where it is. \`null\` counts as not given. | default: ` null ` |
| ` name ` | [` PlaneName `](#input-json-schema-type-planename) \| ` null ` | No |  |  |
| ` offset ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | How far from \`base\`, along its normal (negative: the other way). Required unless \`through\` is given; not with \`through\` (\`null\` counts as not given). |  |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, which every feature records; each an existing body or \`\*\`. A construction feature changes no body, whatever this lists. |  |
| ` reverse ` | ` boolean \| null ` | No | Reverse normal (#30164): the plane, in the same place, faces the other way (its normal and y axis reversed), so a sketch on it turns over and an offset plane from it goes to the other side. Default false. | default: ` null ` |
| ` through ` | [` GeoRef `](#input-json-schema-type-georef) \| ` null ` | No | A point the plane goes through instead: a vertex, a construction point, a sketch point, a fixed point, or the centre of a circular edge, a sketch circle or arc, or a spherical or toroidal face. \`null\` counts as not given. |  |


### Structure: ` attachment `

- ` anyOf 1 ` — [` AttachmentParams `](#input-json-schema-type-attachmentparams)
- ` anyOf 2 ` — ` null `

### Structure: ` name `

- ` anyOf 1 ` — [` PlaneName `](#input-json-schema-type-planename)
- ` anyOf 2 ` — ` null `

### Structure: ` offset `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` through `

- ` anyOf 1 ` — [` GeoRef `](#input-json-schema-type-georef)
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

#### Input JSON Schema type OffsetBase

` object ` \| [` PlaneOrFace `](#input-json-schema-type-planeorface)

A plane or planar face, as PlaneOrFace (a face gives the plane its origin at the face's middle), or a sketch \{"sketch": id or name\}: the plane the sketch lies on, with its origin at the middle of the sketch's geometry, which it follows as the sketch changes.

- ` anyOf 1 ` — ` object `
    - ` sketch ` — ` integer ` \| ` string ` (required in this object)
        - ` anyOf 1 ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `
- ` anyOf 2 ` — [` PlaneOrFace `](#input-json-schema-type-planeorface)
    - ` anyOf 1 ` — [` PlaneOrFace `](#input-json-schema-type-planeorface)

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

#### Input JSON Schema type PlaneName

` string `

The plane's name in the timeline: not XY, XZ, YZ, Top, Front or Right (any case, with or without spaces around it), which name the origin planes.


#### Input JSON Schema type PlaneOrFace

` not specified ` \| ` not specified ` \| [` Plane `](#input-json-schema-type-plane)

A plane, or a planar face of a body \{"face": \[x, y, z\] in world coordinates, "body"?, "index"?, "path"?, "fixed"?\}, which the plane follows as the model changes ("fixed": true keeps it where the face is now). "body" (the picked body's world name) and "index" (the face's index in it) pick the face exactly and go together; "path" is the occurrence path of the body's placement, at most 64 ids.

- ` anyOf 1 ` — ` not specified ` \| ` not specified `
    - ` body ` — ` string `: minLength: ` 1 `
    - ` face ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
    - ` fixed ` — ` boolean `
    - ` index ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
    - ` path ` — ` array ` of (` integer `): maxItems: ` 64 `
        - ` Array item ` — ` integer `: minimum: ` 1 `; maximum: ` 18446744073709551615 `
    - ` anyOf 1 ` — ` not specified `
    - ` anyOf 2 ` — ` not specified `
- ` anyOf 2 ` — [` Plane `](#input-json-schema-type-plane)
    - ` anyOf 1 ` — [` Plane `](#input-json-schema-type-plane)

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

#### Input JSON Schema type SketchRef

` number \| string `

A sketch's feature id (a number) or its name.


#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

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
    "OffsetBase": {
      "anyOf": [
        {
          "additionalProperties": false,
          "properties": {
            "sketch": {
              "anyOf": [
                {
                  "maximum": 18446744073709551615,
                  "minimum": 0,
                  "type": "integer"
                },
                {
                  "minLength": 1,
                  "type": "string"
                }
              ]
            }
          },
          "required": [
            "sketch"
          ],
          "type": "object"
        },
        {
          "anyOf": [
            {
              "$ref": "#/$defs/PlaneOrFace"
            }
          ],
          "not": {
            "required": [
              "sketch"
            ],
            "type": "object"
          }
        }
      ],
      "description": "A plane or planar face, as PlaneOrFace (a face gives the plane its origin at the face's middle), or a sketch {\"sketch\": id or name}: the plane the sketch lies on, with its origin at the middle of the sketch's geometry, which it follows as the sketch changes."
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
    "PlaneName": {
      "description": "The plane's name in the timeline: not XY, XZ, YZ, Top, Front or Right (any case, with or without spaces around it), which name the origin planes.",
      "type": "string"
    },
    "PlaneOrFace": {
      "anyOf": [
        {
          "anyOf": [
            {
              "required": [
                "body",
                "index"
              ]
            },
            {
              "not": {
                "anyOf": [
                  {
                    "required": [
                      "body"
                    ]
                  },
                  {
                    "required": [
                      "index"
                    ]
                  }
                ]
              }
            }
          ],
          "properties": {
            "body": {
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
              "maximum": 18446744073709551615,
              "minimum": 0,
              "type": "integer"
            },
            "path": {
              "items": {
                "maximum": 18446744073709551615,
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
          "anyOf": [
            {
              "$ref": "#/$defs/Plane"
            }
          ],
          "not": {
            "required": [
              "face"
            ],
            "type": "object"
          }
        }
      ],
      "description": "A plane, or a planar face of a body {\"face\": [x, y, z] in world coordinates, \"body\"?, \"index\"?, \"path\"?, \"fixed\"?}, which the plane follows as the model changes (\"fixed\": true keeps it where the face is now). \"body\" (the picked body's world name) and \"index\" (the face's index in it) pick the face exactly and go together; \"path\" is the occurrence path of the body's placement, at most 64 ids."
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
    "SketchRef": {
      "description": "A sketch's feature id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "StringList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Add a construction plane parallel to `base`: `offset` away along its normal, or through a\npoint.",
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
    "base": {
      "$ref": "#/$defs/OffsetBase",
      "description": "The plane it is parallel to: a plane, a planar face (the plane's origin at its middle) or\na sketch (its plane, the origin at the middle of its geometry)."
    },
    "centred": {
      "default": null,
      "description": "With a planar face as `base`: true (the default) puts the plane's origin at the face's\nmiddle, which it follows as the face changes; false keeps it where the world origin falls\non the face, as Offset Planes made before had it, so an edit leaves such a plane where it\nis. `null` counts as not given.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "name": {
      "anyOf": [
        {
          "$ref": "#/$defs/PlaneName"
        },
        {
          "type": "null"
        }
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
      "description": "How far from `base`, along its normal (negative: the other way). Required unless\n`through` is given; not with `through` (`null` counts as not given)."
    },
    "participants": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies taking part, which every feature records; each an existing body or `*`. A\nconstruction feature changes no body, whatever this lists."
    },
    "reverse": {
      "default": null,
      "description": "Reverse normal (#30164): the plane, in the same place, faces the other way (its normal and\ny axis reversed), so a sketch on it turns over and an offset plane from it goes to the\nother side. Default false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "through": {
      "anyOf": [
        {
          "$ref": "#/$defs/GeoRef"
        },
        {
          "type": "null"
        }
      ],
      "description": "A point the plane goes through instead: a vertex, a construction point, a sketch point, a\nfixed point, or the centre of a circular edge, a sketch circle or arc, or a spherical or\ntoroidal face. `null` counts as not given."
    }
  },
  "required": [
    "base"
  ],
  "title": "OffsetPlaneParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What a feature command returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | Every body after the feature. |  |
| ` changed_bodies ` | ` array ` of (` string `) | Yes | Bodies that were there before and now have other geometry. |  |
| ` created_bodies ` | ` array ` of (` string `) | Yes | The bodies the feature made. |  |
| ` feature ` | ` integer ` | Yes | The new feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` ms ` | ` number \| null ` | Yes | How long the feature took to evaluate, in milliseconds; \`null\` when that is not known (its result was taken from a design file that keeps no times, and not evaluated since). | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` removed_bodies ` | ` array ` of (` string `) | Yes | Bodies that are gone. |  |
| ` warning ` | ` string \| null ` | Yes | A warning from the evaluation (a Boolean that needed a retry, a reference found again elsewhere), or \`null\`. |  |
| ` broken ` | ` array \| null ` | No | A fillet or chamfer made with \`after\` and \`allow\_errors: true\`: the later features it broke; empty when it broke none. Left out otherwise. |  |
| ` component ` | ` integer \| null ` | No | The component a feature made with \`operation: new\_component\`. Left out otherwise. | minimum: ` 0 `; format: ` "uint64" ` |
| ` error ` | ` string \| null ` | No | Why the feature fails to build, when it was kept in its failed state (\`Session::set\_keep\_failed\_features\`, #34504). Left out otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | An informational message: a hole's start moved to the first face, or a cut or intersect split a body into pieces (each with its volume; the first keeps the body's name, #29302). |  |
| ` notice ` | [` FeatureNotice `](#output-json-schema-type-featurenotice) \| ` null ` | No | A join that split pieces into bodies of their own because they touch the others only along an edge or at a point (its \`touching: separate\`): what to tell the user, and the edit that makes them one body instead. Left out otherwise, also when the join kept pieces that touch nothing in one body. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` picks ` | ` array ` of ([` PickedEdge `](#output-json-schema-type-pickededge)) | No | A new fillet's or chamfer's edge picks, in the order given: the edge each one took and how far the pick was from it. A pick farther off than a five-hundredth of its body's size (at least 0.001 mm) is also named in \`warning\`. Left out by every other feature. |  |
| ` sides ` | ` array ` of ([` BoundarySide `](#output-json-schema-type-boundaryside)) | No | A boundary surface's sides with g1 or g2, \`u\` before \`v\`: how the surface meets the faces beside each. Left out by every other feature, and where no side has either. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` broken `

- ` Array item ` — [` BrokenFeature `](#output-json-schema-type-brokenfeature)

### Structure: ` changed_bodies `

- ` Array item ` — ` string `

### Structure: ` created_bodies `

- ` Array item ` — ` string `

### Structure: ` notice `

- ` anyOf 1 ` — [` FeatureNotice `](#output-json-schema-type-featurenotice)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` picks `

- ` Array item ` — [` PickedEdge `](#output-json-schema-type-pickededge)

### Structure: ` removed_bodies `

- ` Array item ` — ` string `

### Structure: ` sides `

- ` Array item ` — [` BoundarySide `](#output-json-schema-type-boundaryside)

### Referenced types

#### Output JSON Schema type BoundarySide

` object `

How one side of a boundary surface meets the faces beside it, measured on the surface as built.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body its edges are on. |  |
| ` continuity ` | ` string ` | Yes | The continuity asked for: g1 or g2. |  |
| ` curve ` | ` string ` | Yes | The curve: \`U1\` is the first of \`u\`, \`V2\` the second of \`v\`. |  |
| ` edges ` | ` array ` of ([` EdgeReport `](#output-json-schema-type-edgereport)) | Yes | Each of the curve's edges, as \`inspect.continuity\` reports a seam at its default stations and tolerances: the largest gap, angle and curvature difference, each with its place in the world. Of an edge that runs on past the surface's corners, the part between them. \`edge\` is the edge's index in \`body\`, or with \`operation: join\` in the joined body, where one edge can be several seams. |  |
| ` skipped ` | ` integer ` | Yes | Edges left out of the measurement. | minimum: ` 0 `; format: ` "uint" ` |
| ` unmeasured ` | ` integer ` | Yes | Edges that could not be measured. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type BrokenFeature

` object `

A feature a move broke, which worked before.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why it fails now. |  |
| ` feature ` | ` string ` | Yes | The feature's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type EdgeReport

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curvature_change_jump_per_mm2 ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` curvature_change_rate_jump_per_mm3 ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` curvature_jump_per_mm ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` edge ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` gap_mm ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` length_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` normal_angle_deg ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` order ` | ` string \| null ` | Yes | The highest continuity order met along the whole edge (\`g0\`…\`g4\`), null where the faces do not meet. |  |
| ` samples ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` verdict ` | [` Verdict `](#output-json-schema-type-verdict) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FeatureNotice

` object `

Something a feature's result tells the user without stopping them, with an action to take.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` action ` | [` NoticeAction `](#output-json-schema-type-noticeaction) | Yes | The command that changes the feature as the notice offers. |  |
| ` contact ` | ` string ` | Yes | How the bodies split off touched the others: \`along\_edge\`, \`along\_line\`, \`at\_point\` or \`touching\` (along a line or at a point their boundaries don't hold). |  |
| ` message ` | ` string ` | Yes | The text to show. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Metric

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` edge_fraction ` | ` number ` | Yes |  | format: ` "double" ` |
| ` value ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type NoticeAction

` object `

A command a notice offers to run.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command ` | ` string ` | Yes | The command's id. |  |
| ` label ` | ` string ` | Yes | The action's label. |  |
| ` params ` | ` not specified ` | Yes | Its parameters. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PickedEdge

` object `

Where one edge pick of a fillet or chamfer landed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body the edge is on. |  |
| ` distance ` | ` number \| null ` | Yes | The distance from the pick to the edge, in mm; \`null\` where none is measured (a seam). | format: ` "double" ` |
| ` edge ` | ` string ` | Yes | The edge's name (as \`model.faces\` names its faces); empty when it has none. |  |
| ` index ` | ` integer ` | Yes | The edge's index in its body's edge order (as \`body\_topology\` lists them). | minimum: ` 0 `; format: ` "uint" ` |
| ` pick ` | ` array ` of (` number `) | Yes | The point picked. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Verdict

` string `

enum: ` ["smooth", "curvature_jump", "sharp", "gap"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BoundarySide": {
      "description": "How one side of a boundary surface meets the faces beside it, measured on the surface as built.",
      "properties": {
        "body": {
          "description": "The body its edges are on.",
          "type": "string"
        },
        "continuity": {
          "description": "The continuity asked for: g1 or g2.",
          "type": "string"
        },
        "curve": {
          "description": "The curve: `U1` is the first of `u`, `V2` the second of `v`.",
          "type": "string"
        },
        "edges": {
          "description": "Each of the curve's edges, as `inspect.continuity` reports a seam at its default stations\nand tolerances: the largest gap, angle and curvature difference, each with its place in the\nworld. Of an edge that runs on past the surface's corners, the part between them. `edge` is\nthe edge's index in `body`, or with `operation: join` in the joined body, where one edge can\nbe several seams.",
          "items": {
            "$ref": "#/$defs/EdgeReport"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "skipped": {
          "description": "Edges left out of the measurement.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "unmeasured": {
          "description": "Edges that could not be measured.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "curve",
        "body",
        "continuity",
        "edges",
        "skipped",
        "unmeasured"
      ],
      "type": "object"
    },
    "BrokenFeature": {
      "description": "A feature a move broke, which worked before.",
      "properties": {
        "error": {
          "description": "Why it fails now.",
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
    "EdgeReport": {
      "properties": {
        "curvature_change_jump_per_mm2": {
          "$ref": "#/$defs/Metric"
        },
        "curvature_change_rate_jump_per_mm3": {
          "$ref": "#/$defs/Metric"
        },
        "curvature_jump_per_mm": {
          "$ref": "#/$defs/Metric"
        },
        "edge": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gap_mm": {
          "$ref": "#/$defs/Metric"
        },
        "length_mm": {
          "format": "double",
          "type": "number"
        },
        "normal_angle_deg": {
          "$ref": "#/$defs/Metric"
        },
        "order": {
          "description": "The highest continuity order met along the whole edge (`g0`…`g4`), null where the faces do\nnot meet.",
          "type": [
            "string",
            "null"
          ]
        },
        "samples": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "verdict": {
          "$ref": "#/$defs/Verdict"
        }
      },
      "required": [
        "edge",
        "length_mm",
        "samples",
        "gap_mm",
        "normal_angle_deg",
        "curvature_jump_per_mm",
        "curvature_change_jump_per_mm2",
        "curvature_change_rate_jump_per_mm3",
        "order",
        "verdict"
      ],
      "type": "object"
    },
    "FeatureNotice": {
      "description": "Something a feature's result tells the user without stopping them, with an action to take.",
      "properties": {
        "action": {
          "$ref": "#/$defs/NoticeAction",
          "description": "The command that changes the feature as the notice offers."
        },
        "contact": {
          "description": "How the bodies split off touched the others: `along_edge`, `along_line`, `at_point` or\n`touching` (along a line or at a point their boundaries don't hold).",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "message": {
          "description": "The text to show.",
          "type": "string"
        }
      },
      "required": [
        "message",
        "contact",
        "action"
      ],
      "type": "object"
    },
    "Metric": {
      "properties": {
        "at": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "edge_fraction": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "value": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "value",
        "at",
        "edge_fraction"
      ],
      "type": "object"
    },
    "NoticeAction": {
      "description": "A command a notice offers to run.",
      "properties": {
        "command": {
          "description": "The command's id.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "label": {
          "description": "The action's label.",
          "type": "string"
        },
        "params": {
          "description": "Its parameters."
        }
      },
      "required": [
        "label",
        "command",
        "params"
      ],
      "type": "object"
    },
    "PickedEdge": {
      "description": "Where one edge pick of a fillet or chamfer landed.",
      "properties": {
        "body": {
          "description": "The body the edge is on.",
          "type": "string"
        },
        "distance": {
          "description": "The distance from the pick to the edge, in mm; `null` where none is measured (a seam).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "edge": {
          "description": "The edge's name (as `model.faces` names its faces); empty when it has none.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "description": "The edge's index in its body's edge order (as `body_topology` lists them).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "pick": {
          "description": "The point picked.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "pick",
        "body",
        "edge",
        "index",
        "distance"
      ],
      "type": "object"
    },
    "Verdict": {
      "enum": [
        "smooth",
        "curvature_jump",
        "sharp",
        "gap"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What a feature command returns.",
  "properties": {
    "bodies": {
      "description": "Every body after the feature.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "broken": {
      "description": "A fillet or chamfer made with `after` and `allow_errors: true`: the later features it\nbroke; empty when it broke none. Left out otherwise.",
      "items": {
        "$ref": "#/$defs/BrokenFeature"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "changed_bodies": {
      "description": "Bodies that were there before and now have other geometry.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "component": {
      "description": "The component a feature made with `operation: new_component`. Left out otherwise.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "created_bodies": {
      "description": "The bodies the feature made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "error": {
      "description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.",
      "type": [
        "string",
        "null"
      ]
    },
    "feature": {
      "description": "The new feature's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "ms": {
      "description": "How long the feature took to evaluate, in milliseconds; `null` when that is not known (its\nresult was taken from a design file that keeps no times, and not evaluated since).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "name": {
      "description": "The new feature's name.",
      "type": "string"
    },
    "note": {
      "description": "An informational message: a hole's start moved to the first face, or a cut or intersect\nsplit a body into pieces (each with its volume; the first keeps the body's name, #29302).",
      "type": [
        "string",
        "null"
      ]
    },
    "notice": {
      "anyOf": [
        {
          "$ref": "#/$defs/FeatureNotice"
        },
        {
          "type": "null"
        }
      ],
      "description": "A join that split pieces into bodies of their own because they touch the others only along\nan edge or at a point (its `touching: separate`): what to tell the user, and the edit that\nmakes them one body instead. Left out otherwise, also when the join kept pieces that touch\nnothing in one body."
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "picks": {
      "description": "A new fillet's or chamfer's edge picks, in the order given: the edge each one took and\nhow far the pick was from it. A pick farther off than a five-hundredth of its body's size\n(at least 0.001 mm) is also named in `warning`. Left out by every other feature.",
      "items": {
        "$ref": "#/$defs/PickedEdge"
      },
      "type": "array"
    },
    "removed_bodies": {
      "description": "Bodies that are gone.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sides": {
      "description": "A boundary surface's sides with g1 or g2, `u` before `v`: how the surface meets the faces\nbeside each. Left out by every other feature, and where no side has either.",
      "items": {
        "$ref": "#/$defs/BoundarySide"
      },
      "type": "array"
    },
    "warning": {
      "description": "A warning from the evaluation (a Boolean that needed a retry, a reference found again\nelsewhere), or `null`.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "feature",
    "name",
    "bodies",
    "created_bodies",
    "changed_bodies",
    "removed_bodies",
    "warning",
    "ms"
  ],
  "title": "FeatureResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
attachment?: as sketch.create (applied after reverse); base: XY|XZ|YZ|construction plane name or id, a planar face {face: [x,y,z], body?, index?, path?} (the plane's origin at the face's middle), or a sketch {sketch: id or name} (its plane, the origin at the middle of its geometry); offset: expr, or through: a point ref (vertex, sketch point, construction point) the plane goes through, parallel to base; centred?: bool (a face base: false keeps the origin where the world origin falls on the face, as older Offset Planes have it); reverse?: bool (Reverse normal: the plane faces the other way, in the same place; default false); name?
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "plane",
  "id": "construct.plane.offset",
  "label": "Offset Plane",
  "panel": "CONSTRUCT",
  "params": "attachment?: as sketch.create (applied after reverse); base: XY|XZ|YZ|construction plane name or id, a planar face {face: [x,y,z], body?, index?, path?} (the plane's origin at the face's middle), or a sketch {sketch: id or name} (its plane, the origin at the middle of its geometry); offset: expr, or through: a point ref (vertex, sketch point, construction point) the plane goes through, parallel to base; centred?: bool (a face base: false keeps the origin where the world origin falls on the face, as older Offset Planes have it); reverse?: bool (Reverse normal: the plane faces the other way, in the same place; default false); name?",
  "ribbon": [
    {
      "group": "Construct",
      "in_menu": true,
      "label": "Offset Plane",
      "tab": "Model"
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
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | metadata changed | input: modified, output: modified |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | metadata changed | input: modified, output: modified |
| 0.54.1 | unchanged | input: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
