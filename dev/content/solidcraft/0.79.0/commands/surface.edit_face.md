{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "surface.edit_face",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/surface.edit_face.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/surface.edit_face.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/surface.edit_face.json)

## Input JSON Schema

Edit one B-spline face of a body in place: the control points \`moves\` names moved, kept as an offset field over the face and added again whenever the design is evaluated, so the edit follows the face through upstream changes. Analytic faces are refused (not supported yet). One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` face ` | [` EditFacePick `](#input-json-schema-type-editfacepick) | Yes |  |  |
| ` moves ` | [` EditMoves `](#input-json-schema-type-editmoves) | Yes |  |  |
| ` body ` | ` string \| null ` | No | The body the face is on; else the body the pick finds. | default: ` null `; minLength: ` 1 ` |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` freeform ` | ` boolean \| null ` | No | Convert to freeform: edit an analytic face (plane, cylinder, cone, sphere, torus) on its exact NURBS form, which the face then keeps. Without it such a face is refused. | default: ` null ` |
| ` locks ` | [` EditLocks `](#input-json-schema-type-editlocks) \| ` null ` | No |  |  |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |


### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` locks `

- ` anyOf 1 ` — [` EditLocks `](#input-json-schema-type-editlocks)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type EditFacePick

[` Point3 `](#input-json-schema-type-point3) \| ` object `

The face to edit: a point on it, or \{"name": face name\} (model.faces).

- ` oneOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` oneOf 2 ` — ` object `
    - ` name ` — ` string ` (required in this object): minLength: ` 1 `

#### Input JSON Schema type EditLocks

` object \| null `

What each side of the face keeps: free (moves with the edit), g0 (its edge stays), g1 (and the tangent across it), g2 (and the curvature). u\_min is the side at net row 0.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` u_max ` | ` enum ` | No |  | default: ` "free" `; enum: ` ["free", "g0", "g1", "g2", null] ` |
| ` u_min ` | ` enum ` | No |  | default: ` "free" `; enum: ` ["free", "g0", "g1", "g2", null] ` |
| ` v_max ` | ` enum ` | No |  | default: ` "free" `; enum: ` ["free", "g0", "g1", "g2", null] ` |
| ` v_min ` | ` enum ` | No |  | default: ` "free" `; enum: ` ["free", "g0", "g1", "g2", null] ` |


#### Input JSON Schema type EditMoves

` array ` of (` object ` \| ` object ` \| ` object ` \| ` object `)

The control points moved: one point, a whole row or column, or a region of the face's net (inspect.control\_net), and its displacement, in the body's frame. A point in two moves takes both. A displacement given as text is kept as length expressions and follows the design's parameters. minItems: ` 1 `; maxItems: ` 4096 `

- ` Array item ` — ` object ` \| ` object ` \| ` object ` \| ` object `
    - ` oneOf 1 ` — ` object `: One point: its u and v index.
        - ` at ` — ` array ` of (` integer `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` integer `: minimum: ` 0 `
        - ` by ` — [` PointExpr3 `](#input-json-schema-type-pointexpr3) (required in this object)
        - ` falloff ` — ` object \| null `: The points around the picked ones move too, less at each step on the net, to none past \`radius\` steps. A side held by a lock stays.
            - ` radius ` — ` integer ` (required in this object): The most steps from a picked point. minimum: ` 0 `; maximum: ` 4096 `
            - ` shape ` — ` enum `: smooth (default) is flat at the picked points and at the end, linear goes straight down. enum: ` ["smooth", "linear", null] `
    - ` oneOf 2 ` — ` object `: Every point of one u index.
        - ` by ` — [` PointExpr3 `](#input-json-schema-type-pointexpr3) (required in this object)
        - ` falloff ` — ` object \| null `: The points around the picked ones move too, less at each step on the net, to none past \`radius\` steps. A side held by a lock stays.
            - ` radius ` — ` integer ` (required in this object): The most steps from a picked point. minimum: ` 0 `; maximum: ` 4096 `
            - ` shape ` — ` enum `: smooth (default) is flat at the picked points and at the end, linear goes straight down. enum: ` ["smooth", "linear", null] `
        - ` row ` — ` integer ` (required in this object): minimum: ` 0 `
    - ` oneOf 3 ` — ` object `: Every point of one v index.
        - ` by ` — [` PointExpr3 `](#input-json-schema-type-pointexpr3) (required in this object)
        - ` column ` — ` integer ` (required in this object): minimum: ` 0 `
        - ` falloff ` — ` object \| null `: The points around the picked ones move too, less at each step on the net, to none past \`radius\` steps. A side held by a lock stays.
            - ` radius ` — ` integer ` (required in this object): The most steps from a picked point. minimum: ` 0 `; maximum: ` 4096 `
            - ` shape ` — ` enum `: smooth (default) is flat at the picked points and at the end, linear goes straight down. enum: ` ["smooth", "linear", null] `
    - ` oneOf 4 ` — ` object `: Every point between two corners, both included, by index: it does not go on over a closed face's seam.
        - ` by ` — [` PointExpr3 `](#input-json-schema-type-pointexpr3) (required in this object)
        - ` falloff ` — ` object \| null `: The points around the picked ones move too, less at each step on the net, to none past \`radius\` steps. A side held by a lock stays.
            - ` radius ` — ` integer ` (required in this object): The most steps from a picked point. minimum: ` 0 `; maximum: ` 4096 `
            - ` shape ` — ` enum `: smooth (default) is flat at the picked points and at the end, linear goes straight down. enum: ` ["smooth", "linear", null] `
        - ` region ` — ` array ` of (` array ` of (` integer `)) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` array ` of (` integer `): minItems: ` 2 `; maxItems: ` 2 `
                - Further nesting: see exact JSON Schema.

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
    "EditFacePick": {
      "description": "The face to edit: a point on it, or {\"name\": face name} (model.faces).",
      "oneOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "additionalProperties": false,
          "properties": {
            "name": {
              "minLength": 1,
              "type": "string"
            }
          },
          "required": [
            "name"
          ],
          "type": "object"
        }
      ]
    },
    "EditLocks": {
      "additionalProperties": false,
      "description": "What each side of the face keeps: free (moves with the edit), g0 (its edge stays), g1 (and the tangent across it), g2 (and the curvature). u_min is the side at net row 0.",
      "properties": {
        "u_max": {
          "default": "free",
          "enum": [
            "free",
            "g0",
            "g1",
            "g2",
            null
          ]
        },
        "u_min": {
          "default": "free",
          "enum": [
            "free",
            "g0",
            "g1",
            "g2",
            null
          ]
        },
        "v_max": {
          "default": "free",
          "enum": [
            "free",
            "g0",
            "g1",
            "g2",
            null
          ]
        },
        "v_min": {
          "default": "free",
          "enum": [
            "free",
            "g0",
            "g1",
            "g2",
            null
          ]
        }
      },
      "type": [
        "object",
        "null"
      ]
    },
    "EditMoves": {
      "description": "The control points moved: one point, a whole row or column, or a region of the face's net (inspect.control_net), and its displacement, in the body's frame. A point in two moves takes both. A displacement given as text is kept as length expressions and follows the design's parameters.",
      "items": {
        "oneOf": [
          {
            "additionalProperties": false,
            "description": "One point: its u and v index.",
            "properties": {
              "at": {
                "items": {
                  "minimum": 0,
                  "type": "integer"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "by": {
                "$ref": "#/$defs/PointExpr3"
              },
              "falloff": {
                "additionalProperties": false,
                "description": "The points around the picked ones move too, less at each step on the net, to none past `radius` steps. A side held by a lock stays.",
                "properties": {
                  "radius": {
                    "description": "The most steps from a picked point.",
                    "maximum": 4096,
                    "minimum": 0,
                    "type": "integer"
                  },
                  "shape": {
                    "description": "smooth (default) is flat at the picked points and at the end, linear goes straight down.",
                    "enum": [
                      "smooth",
                      "linear",
                      null
                    ]
                  }
                },
                "required": [
                  "radius"
                ],
                "type": [
                  "object",
                  "null"
                ]
              }
            },
            "required": [
              "at",
              "by"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "Every point of one u index.",
            "properties": {
              "by": {
                "$ref": "#/$defs/PointExpr3"
              },
              "falloff": {
                "additionalProperties": false,
                "description": "The points around the picked ones move too, less at each step on the net, to none past `radius` steps. A side held by a lock stays.",
                "properties": {
                  "radius": {
                    "description": "The most steps from a picked point.",
                    "maximum": 4096,
                    "minimum": 0,
                    "type": "integer"
                  },
                  "shape": {
                    "description": "smooth (default) is flat at the picked points and at the end, linear goes straight down.",
                    "enum": [
                      "smooth",
                      "linear",
                      null
                    ]
                  }
                },
                "required": [
                  "radius"
                ],
                "type": [
                  "object",
                  "null"
                ]
              },
              "row": {
                "minimum": 0,
                "type": "integer"
              }
            },
            "required": [
              "row",
              "by"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "Every point of one v index.",
            "properties": {
              "by": {
                "$ref": "#/$defs/PointExpr3"
              },
              "column": {
                "minimum": 0,
                "type": "integer"
              },
              "falloff": {
                "additionalProperties": false,
                "description": "The points around the picked ones move too, less at each step on the net, to none past `radius` steps. A side held by a lock stays.",
                "properties": {
                  "radius": {
                    "description": "The most steps from a picked point.",
                    "maximum": 4096,
                    "minimum": 0,
                    "type": "integer"
                  },
                  "shape": {
                    "description": "smooth (default) is flat at the picked points and at the end, linear goes straight down.",
                    "enum": [
                      "smooth",
                      "linear",
                      null
                    ]
                  }
                },
                "required": [
                  "radius"
                ],
                "type": [
                  "object",
                  "null"
                ]
              }
            },
            "required": [
              "column",
              "by"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "Every point between two corners, both included, by index: it does not go on over a closed face's seam.",
            "properties": {
              "by": {
                "$ref": "#/$defs/PointExpr3"
              },
              "falloff": {
                "additionalProperties": false,
                "description": "The points around the picked ones move too, less at each step on the net, to none past `radius` steps. A side held by a lock stays.",
                "properties": {
                  "radius": {
                    "description": "The most steps from a picked point.",
                    "maximum": 4096,
                    "minimum": 0,
                    "type": "integer"
                  },
                  "shape": {
                    "description": "smooth (default) is flat at the picked points and at the end, linear goes straight down.",
                    "enum": [
                      "smooth",
                      "linear",
                      null
                    ]
                  }
                },
                "required": [
                  "radius"
                ],
                "type": [
                  "object",
                  "null"
                ]
              },
              "region": {
                "items": {
                  "items": {
                    "minimum": 0,
                    "type": "integer"
                  },
                  "maxItems": 2,
                  "minItems": 2,
                  "type": "array"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              }
            },
            "required": [
              "region",
              "by"
            ],
            "type": "object"
          }
        ]
      },
      "maxItems": 4096,
      "minItems": 1,
      "type": "array"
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
  "description": "Edit one B-spline face of a body in place: the control points `moves` names moved, kept as an\noffset field over the face and added again whenever the design is evaluated, so the edit\nfollows the face through upstream changes. Analytic faces are refused (not supported yet). One\nundo step.",
  "properties": {
    "body": {
      "default": null,
      "description": "The body the face is on; else the body the pick finds.",
      "minLength": 1,
      "type": [
        "string",
        "null"
      ]
    },
    "body_name": {
      "default": null,
      "description": "The new body's name.",
      "type": [
        "string",
        "null"
      ]
    },
    "body_names": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Names for the new bodies, in order."
    },
    "face": {
      "$ref": "#/$defs/EditFacePick"
    },
    "freeform": {
      "default": null,
      "description": "Convert to freeform: edit an analytic face (plane, cylinder, cone, sphere, torus) on its\nexact NURBS form, which the face then keeps. Without it such a face is refused.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "locks": {
      "anyOf": [
        {
          "$ref": "#/$defs/EditLocks"
        },
        {
          "type": "null"
        }
      ]
    },
    "moves": {
      "$ref": "#/$defs/EditMoves"
    },
    "name": {
      "default": null,
      "description": "The feature's name in the timeline.",
      "type": [
        "string",
        "null"
      ]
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
      "description": "The bodies taking part, each an existing body or `*`; what that changes depends on the\nfeature."
    }
  },
  "required": [
    "face",
    "moves"
  ],
  "title": "EditFaceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`surface.edit\_face\` returns: \[\`FeatureResult\`\]'s fields, plus the face edited and the field kept.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | Every body after the feature. |  |
| ` body ` | ` string ` | Yes | The body edited. |  |
| ` changed_bodies ` | ` array ` of (` string `) | Yes | Bodies that were there before and now have other geometry. |  |
| ` count ` | [` Uv `](#output-json-schema-type-uv) | Yes |  |  |
| ` created_bodies ` | ` array ` of (` string `) | Yes | The bodies the feature made. |  |
| ` degree ` | [` Uv `](#output-json-schema-type-uv) | Yes | The field's degree and number of points along u and v: the face's net when it was made. |  |
| ` face ` | ` integer ` | Yes | The face's index in the body (the same before and after). | minimum: ` 0 `; format: ` "uint" ` |
| ` face_name ` | ` string \| null ` | Yes | The face's persistent name (\`model.faces\`), when it has one. |  |
| ` feature ` | ` integer ` | Yes | The new feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` largest_move_mm ` | ` number ` | Yes | The largest displacement of a field point, in mm. | format: ` "double" ` |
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


#### Output JSON Schema type Uv

` object `

One value for u and one for v.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` u ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` v ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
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
    "Uv": {
      "description": "One value for u and one for v.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "u": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "v": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "u",
        "v"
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
  "description": "What `surface.edit_face` returns: [`FeatureResult`]'s fields, plus the face edited and the\nfield kept.",
  "properties": {
    "bodies": {
      "description": "Every body after the feature.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "body": {
      "description": "The body edited.",
      "type": "string"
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
    "count": {
      "$ref": "#/$defs/Uv"
    },
    "created_bodies": {
      "description": "The bodies the feature made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "degree": {
      "$ref": "#/$defs/Uv",
      "description": "The field's degree and number of points along u and v: the face's net when it was made."
    },
    "error": {
      "description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.",
      "type": [
        "string",
        "null"
      ]
    },
    "face": {
      "description": "The face's index in the body (the same before and after).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "face_name": {
      "description": "The face's persistent name (`model.faces`), when it has one.",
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
    "largest_move_mm": {
      "description": "The largest displacement of a field point, in mm.",
      "format": "double",
      "type": "number"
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
    "ms",
    "body",
    "face",
    "face_name",
    "degree",
    "count",
    "largest_move_mm"
  ],
  "title": "EditFaceResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
face: [x,y,z] a point on the face | {"name": face name from model.faces}; body?: name (narrows the pick to its faces); moves: [{at: [i, j] the point's u and v index in the face's net (inspect.control_net) | row: i every point of a u index | column: j every point of a v index | region: [[i, j], [i, j]] every point between two corners, by: [x,y,z] its displacement in the body's frame, each a number in mm or a length expression (kept, so the edit follows the design's parameters), falloff?: {radius: steps on the net (0…4096), shape?: smooth (default) | linear} the points around move too, less at each step, none that a lock holds}] (1…4096, a point in two of them takes both); locks?: {u_min?, u_max?, v_min?, v_max?: free (default) | g0 (the side's edge stays) | g1 (and the tangent across it) | g2 (and the curvature)}, u_min being net row 0; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab). Keeps the moves as an offset field over the face, added again whenever the design is evaluated, so the edit follows the face through upstream changes, and fails naming what changed where it cannot (the face gone, split, merged, reversed, trimmed, or its net changed under a moved side another face shares: net_changed). An analytic face (plane, cylinder, cone, sphere, torus) needs freeform: true (Convert to freeform, the user's choice; else refused not_spline) and is then edited on its exact NURBS form (model.control_net with edit: true reads its points), which the face keeps. A neighbour follows a moved edge where it can (a spline on the edge's row, a plane the edge stays in); else refused naming it. Refuses a face with no net (not_spline: a blend by its definition), a trimmed spline face (trimmed), a move outside the net or held by a lock. → the feature's result, plus body, face, face_name, degree {u,v}, count {u,v} and largest_move_mm
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_fair",
  "id": "surface.edit_face",
  "label": "Edit Face",
  "panel": "",
  "params": "face: [x,y,z] a point on the face | {\"name\": face name from model.faces}; body?: name (narrows the pick to its faces); moves: [{at: [i, j] the point's u and v index in the face's net (inspect.control_net) | row: i every point of a u index | column: j every point of a v index | region: [[i, j], [i, j]] every point between two corners, by: [x,y,z] its displacement in the body's frame, each a number in mm or a length expression (kept, so the edit follows the design's parameters), falloff?: {radius: steps on the net (0…4096), shape?: smooth (default) | linear} the points around move too, less at each step, none that a lock holds}] (1…4096, a point in two of them takes both); locks?: {u_min?, u_max?, v_min?, v_max?: free (default) | g0 (the side's edge stays) | g1 (and the tangent across it) | g2 (and the curvature)}, u_min being net row 0; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab). Keeps the moves as an offset field over the face, added again whenever the design is evaluated, so the edit follows the face through upstream changes, and fails naming what changed where it cannot (the face gone, split, merged, reversed, trimmed, or its net changed under a moved side another face shares: net_changed). An analytic face (plane, cylinder, cone, sphere, torus) needs freeform: true (Convert to freeform, the user's choice; else refused not_spline) and is then edited on its exact NURBS form (model.control_net with edit: true reads its points), which the face keeps. A neighbour follows a moved edge where it can (a spline on the edge's row, a plane the edge stays in); else refused naming it. Refuses a face with no net (not_spline: a blend by its definition), a trimmed spline face (trimmed), a move outside the net or held by a lock. → the feature's result, plus body, face, face_name, degree {u,v}, count {u,v} and largest_move_mm",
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
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
