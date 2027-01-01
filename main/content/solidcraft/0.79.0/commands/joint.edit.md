{
  "referenceBackend": "solidcraft",
  "referenceCategory": "joint",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "joint.edit",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/joint.edit.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/joint.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/joint.edit.json)

## Input JSON Schema

Edit a joint in place. The sides \`a\` and \`b\` take a joint origin as joint.create does; a side left out keeps its place, and the two must stay on different occurrences. The joint re-solves and keeps its limits, its drive and the expressions it follows; a relation's values start again where its parts are when its sides, type, offset, angle or flip change.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The joint, by id or name. |  |
| ` a ` | [` JointOrigin `](#input-json-schema-type-jointorigin) \| ` null ` | No | Side a: a joint origin, as joint.create takes it. Default: a keeps its place. |  |
| ` a_alignment ` | [` SecondaryAlignment `](#input-json-schema-type-secondaryalignment) \| ` null ` | No | Secondary reference on side a; null clears it, omission keeps it. | default: ` null ` |
| ` angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | The turn about that distance: an angle, or an expression the joint follows. |  |
| ` b ` | [` JointOrigin `](#input-json-schema-type-jointorigin) \| ` null ` | No | Side b: a joint origin, as joint.create takes it. Default: b keeps its place. |  |
| ` b_alignment ` | [` SecondaryAlignment `](#input-json-schema-type-secondaryalignment) \| ` null ` | No | Secondary reference on side b; null clears it, omission keeps it. | default: ` null ` |
| ` flip ` | ` boolean \| null ` | No | Whether b's z lies along a's instead of against it, as joint.create's \`flip\`. | default: ` null ` |
| ` keep_in_place ` | ` boolean ` | No | Keep both occurrences at their current world placements when changing \`a\`, \`b\`, alignment or \`type\` (default false): derives \`flip\`, \`offset\`, \`offset\_x\`, \`offset\_y\`, \`angle\` and relation values from the current poses instead of moving the ungrounded occurrence. Refuses if combined with explicit placement overrides (\`offset\`, \`offset\_x\`, \`offset\_y\`, \`angle\`, \`flip\`, \`translate\_world\`), expression-driven offsets/angle, or origins/constraints that cannot hold the current poses. |  |
| ` name ` | ` string \| null ` | No | The joint's new name, at most 128 characters once surrounding spaces are cut (the joint's own name is taken whatever its length). Left out or blank, the joint keeps its name, but an automatic one (\`Rigid Joint1\`) follows a changed \`type\`. | default: ` null ` |
| ` offset ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The distance from a's frame to b's along z: a length, or an expression the joint follows. |  |
| ` offset_x ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The lateral offset along a's frame x, in mm or an expression the joint follows. |  |
| ` offset_y ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The lateral offset along a's frame y, in mm or an expression the joint follows. |  |
| ` quiet ` | ` boolean \| null ` | No | Leave out the degrees of freedom and the fixed occurrences in the reply. | default: ` null ` |
| ` reverse ` | ` boolean \| null ` | No | Whether a revolute joint turns the other way for the same values, limits and drives, as joint.create's \`reverse\`. Default: as it is. | default: ` null ` |
| ` suppressed ` | ` boolean \| null ` | No | Suppress the joint (true) or bring it back (false). | default: ` null ` |
| ` translate_world ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | Shift b relative to a by this vector \`\[dx, dy, dz\]\`, in mm in WORLD coordinates (#24112), including off the joint's offset axis: the joint's \`offset\` and \`offset\_x\` / \`offset\_y\` change by the vector's parts along a's frame. A plain rigid joint only; not with \`a\`, \`b\`, \`type\`, \`offset\`, \`offset\_x\` or \`offset\_y\`. An offset that follows an expression keeps it, with the shift added to it (\`(expression) + 5 mm\`). |  |
| ` type ` | ` string \| null ` | No | The joint's type, as joint.create takes it (rigid, revolute, slider, ...). | default: ` null ` |


### Structure: ` a `

- ` anyOf 1 ` — [` JointOrigin `](#input-json-schema-type-jointorigin)
- ` anyOf 2 ` — ` null `

### Structure: ` a_alignment `

- ` anyOf 1 ` — [` SecondaryAlignment `](#input-json-schema-type-secondaryalignment)
- ` anyOf 2 ` — ` null `

### Structure: ` angle `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` b `

- ` anyOf 1 ` — [` JointOrigin `](#input-json-schema-type-jointorigin)
- ` anyOf 2 ` — ` null `

### Structure: ` b_alignment `

- ` anyOf 1 ` — [` SecondaryAlignment `](#input-json-schema-type-secondaryalignment)
- ` anyOf 2 ` — ` null `

### Structure: ` offset `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` offset_x `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` offset_y `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` translate_world `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AngleExpr

` number ` \| ` string `

An angle: a number of degrees, or an expression such as "30 deg" or "a / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type BetweenFacesSnap

` string ` \| ` object `

A snap reference on the same occurrence whose resolved point is projected onto the midplane between \`faces\`: a named joint origin or an origin object (face, circle, edge, point, sketch, plane, axis or frame), not another \`faces\`.

- ` anyOf 1 ` — ` string `: minLength: ` 1 `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


#### Input JSON Schema type JointOrigin

` string ` \| ` not specified ` \| ` not specified ` & ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` & ` not specified ` \| ` not specified `

A joint origin, as joint.create takes a side: a joint origin's name, or an object with occurrence and face, circle, edge or point (world coordinates, or a face's name), with path?, z?, x?, end?, past\_chamfer?, on?, corner?, with \`faces\` (two world points on one occurrence, plus optional \`snap\` projected onto their midplane), or with a frame \{origin, z, x?\}.

- ` anyOf 1 ` — ` string `: minLength: ` 1 `
- ` anyOf 2 ` — ` not specified ` \| ` not specified ` & ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` & ` not specified ` \| ` not specified `
    - ` faces ` — ` array ` of ([` WorldPoint `](#input-json-schema-type-worldpoint)): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — [` WorldPoint `](#input-json-schema-type-worldpoint)
    - ` past_chamfer ` — ` boolean `: default: ` false `
    - ` snap ` — [` BetweenFacesSnap `](#input-json-schema-type-betweenfacessnap) \| ` null `
        - ` anyOf 1 ` — [` BetweenFacesSnap `](#input-json-schema-type-betweenfacessnap)
        - ` anyOf 2 ` — ` null `
    - ` allOf 1 ` — ` not specified ` \| ` not specified ` & ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified `
        - ` anyOf 1 ` — ` not specified `
        - ` anyOf 2 ` — ` not specified ` & ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified `
            - ` allOf 1 ` — ` not specified `
                - Further nesting: see exact JSON Schema.
            - ` allOf 2 ` — ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified `
                - Further nesting: see exact JSON Schema.
    - ` allOf 2 ` — ` not specified ` \| ` not specified `
        - ` anyOf 1 ` — ` not specified `
            - ` snap ` — ` null `
        - ` anyOf 2 ` — ` not specified `
            - ` x ` — ` null `
            - ` z ` — ` null `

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

#### Input JSON Schema type SecondaryAlignment

` null ` \| ` object ` \| ` object `



- ` anyOf 1 ` — ` null `
- ` anyOf 2 ` — ` object `
    - ` face ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `
    - ` occurrence ` — ` integer ` \| ` string `
        - ` anyOf 1 ` — ` integer `: minimum: ` 0 `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `
    - ` reverse ` — ` boolean `
- ` anyOf 3 ` — ` object `
    - ` occurrence ` — ` integer ` \| ` string `
        - ` anyOf 1 ` — ` integer `: minimum: ` 0 `
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `
    - ` reference ` — ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` (required in this object)
        - ` anyOf 1 ` — ` object `
            - ` name ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `
            - ` type ` — ` enum ` (required in this object): enum: ` ["edge"] `
        - ` anyOf 2 ` — ` object `
            - ` name ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `
            - ` type ` — ` enum ` (required in this object): enum: ` ["cylinder"] `
        - ` anyOf 3 ` — ` object `
            - ` end ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `
            - ` name ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `
            - ` type ` — ` enum ` (required in this object): enum: ` ["circle_center"] `
        - ` anyOf 4 ` — ` object `
            - ` feature ` — ` integer ` (required in this object): minimum: ` 1 `
            - ` type ` — ` enum ` (required in this object): enum: ` ["construction"] `
        - ` anyOf 5 ` — ` object `
            - ` feature ` — ` integer ` (required in this object): minimum: ` 1 `
            - ` type ` — ` enum ` (required in this object): enum: ` ["construction_plane"] `
        - ` anyOf 6 ` — ` object `
            - ` curve ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 512 `
            - ` sketch ` — ` integer ` (required in this object): minimum: ` 1 `
            - ` type ` — ` enum ` (required in this object): enum: ` ["sketch_line"] `
        - ` anyOf 7 ` — ` object `
            - ` axis ` — ` enum ` (required in this object): enum: ` ["X", "Y", "Z"] `
            - ` type ` — ` enum ` (required in this object): enum: ` ["origin_axis"] `
        - ` anyOf 8 ` — ` object `
            - ` plane ` — ` enum ` (required in this object): enum: ` ["XY", "XZ", "YZ"] `
            - ` type ` — ` enum ` (required in this object): enum: ` ["origin_plane"] `
    - ` reverse ` — ` boolean `

#### Input JSON Schema type WorldPoint

` array ` of (` number `) \| ` object `

A point \[x, y, z\] in mm, or \{x, y, z\}, each number below 1e9 in size.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object)
    - ` y ` — ` number ` (required in this object)
    - ` z ` — ` number ` (required in this object)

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
    "BetweenFacesSnap": {
      "anyOf": [
        {
          "minLength": 1,
          "type": "string"
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "faces"
                ]
              },
              {
                "required": [
                  "snap"
                ]
              }
            ]
          },
          "type": "object"
        }
      ],
      "description": "A snap reference on the same occurrence whose resolved point is projected onto the midplane between `faces`: a named joint origin or an origin object (face, circle, edge, point, sketch, plane, axis or frame), not another `faces`."
    },
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "JointOrigin": {
      "anyOf": [
        {
          "minLength": 1,
          "type": "string"
        },
        {
          "allOf": [
            {
              "anyOf": [
                {
                  "not": {
                    "properties": {
                      "x": {
                        "anyOf": [
                          {
                            "required": [
                              "reference"
                            ]
                          },
                          {
                            "required": [
                              "planar_face"
                            ]
                          }
                        ],
                        "type": "object"
                      }
                    },
                    "required": [
                      "x"
                    ],
                    "type": "object"
                  }
                },
                {
                  "allOf": [
                    {
                      "properties": {
                        "x": {
                          "anyOf": [
                            {
                              "additionalProperties": false,
                              "properties": {
                                "reference": {
                                  "anyOf": [
                                    {
                                      "additionalProperties": false,
                                      "properties": {
                                        "name": {
                                          "maxLength": 512,
                                          "minLength": 1,
                                          "type": "string"
                                        },
                                        "type": {
                                          "enum": [
                                            "edge"
                                          ]
                                        }
                                      },
                                      "required": [
                                        "type",
                                        "name"
                                      ],
                                      "type": "object"
                                    },
                                    {
                                      "additionalProperties": false,
                                      "properties": {
                                        "name": {
                                          "maxLength": 512,
                                          "minLength": 1,
                                          "type": "string"
                                        },
                                        "type": {
                                          "enum": [
                                            "cylinder"
                                          ]
                                        }
                                      },
                                      "required": [
                                        "type",
                                        "name"
                                      ],
                                      "type": "object"
                                    },
                                    {
                                      "additionalProperties": false,
                                      "properties": {
                                        "end": {
                                          "maxLength": 512,
                                          "minLength": 1,
                                          "type": "string"
                                        },
                                        "name": {
                                          "maxLength": 512,
                                          "minLength": 1,
                                          "type": "string"
                                        },
                                        "type": {
                                          "enum": [
                                            "circle_center"
                                          ]
                                        }
                                      },
                                      "required": [
                                        "type",
                                        "name",
                                        "end"
                                      ],
                                      "type": "object"
                                    },
                                    {
                                      "additionalProperties": false,
                                      "properties": {
                                        "feature": {
                                          "minimum": 1,
                                          "type": "integer"
                                        },
                                        "type": {
                                          "enum": [
                                            "construction"
                                          ]
                                        }
                                      },
                                      "required": [
                                        "type",
                                        "feature"
                                      ],
                                      "type": "object"
                                    },
                                    {
                                      "additionalProperties": false,
                                      "properties": {
                                        "feature": {
                                          "minimum": 1,
                                          "type": "integer"
                                        },
                                        "type": {
                                          "enum": [
                                            "construction_plane"
                                          ]
                                        }
                                      },
                                      "required": [
                                        "type",
                                        "feature"
                                      ],
                                      "type": "object"
                                    },
                                    {
                                      "additionalProperties": false,
                                      "properties": {
                                        "curve": {
                                          "maxLength": 512,
                                          "minLength": 1,
                                          "type": "string"
                                        },
                                        "sketch": {
                                          "minimum": 1,
                                          "type": "integer"
                                        },
                                        "type": {
                                          "enum": [
                                            "sketch_line"
                                          ]
                                        }
                                      },
                                      "required": [
                                        "type",
                                        "sketch",
                                        "curve"
                                      ],
                                      "type": "object"
                                    },
                                    {
                                      "additionalProperties": false,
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
                                            "origin_axis"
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
                                      "additionalProperties": false,
                                      "properties": {
                                        "plane": {
                                          "enum": [
                                            "XY",
                                            "XZ",
                                            "YZ"
                                          ]
                                        },
                                        "type": {
                                          "enum": [
                                            "origin_plane"
                                          ]
                                        }
                                      },
                                      "required": [
                                        "type",
                                        "plane"
                                      ],
                                      "type": "object"
                                    }
                                  ]
                                },
                                "reverse": {
                                  "type": "boolean"
                                }
                              },
                              "required": [
                                "reference"
                              ],
                              "type": "object"
                            },
                            {
                              "additionalProperties": false,
                              "properties": {
                                "planar_face": {
                                  "maxLength": 512,
                                  "minLength": 1,
                                  "type": "string"
                                },
                                "reverse": {
                                  "type": "boolean"
                                }
                              },
                              "required": [
                                "planar_face"
                              ],
                              "type": "object"
                            }
                          ]
                        }
                      }
                    },
                    {
                      "anyOf": [
                        {
                          "required": [
                            "sketch"
                          ]
                        },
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
                                  "edge"
                                ]
                              },
                              {
                                "required": [
                                  "point"
                                ]
                              }
                            ]
                          },
                          "required": [
                            "axis"
                          ]
                        },
                        {
                          "properties": {
                            "face": {
                              "anyOf": [
                                {
                                  "items": {
                                    "type": "number"
                                  },
                                  "maxItems": 3,
                                  "minItems": 3,
                                  "type": "array"
                                },
                                {
                                  "properties": {
                                    "x": {
                                      "type": "number"
                                    },
                                    "y": {
                                      "type": "number"
                                    },
                                    "z": {
                                      "type": "number"
                                    }
                                  },
                                  "required": [
                                    "x",
                                    "y",
                                    "z"
                                  ],
                                  "type": "object"
                                },
                                {
                                  "type": "string"
                                }
                              ]
                            }
                          },
                          "required": [
                            "face"
                          ]
                        },
                        {
                          "properties": {
                            "circle": {
                              "anyOf": [
                                {
                                  "items": {
                                    "type": "number"
                                  },
                                  "maxItems": 3,
                                  "minItems": 3,
                                  "type": "array"
                                },
                                {
                                  "properties": {
                                    "x": {
                                      "type": "number"
                                    },
                                    "y": {
                                      "type": "number"
                                    },
                                    "z": {
                                      "type": "number"
                                    }
                                  },
                                  "required": [
                                    "x",
                                    "y",
                                    "z"
                                  ],
                                  "type": "object"
                                },
                                {
                                  "type": "string"
                                }
                              ]
                            }
                          },
                          "required": [
                            "circle"
                          ]
                        }
                      ]
                    }
                  ]
                }
              ]
            },
            {
              "anyOf": [
                {
                  "not": {
                    "required": [
                      "faces"
                    ]
                  },
                  "properties": {
                    "snap": {
                      "type": "null"
                    }
                  }
                },
                {
                  "not": {
                    "anyOf": [
                      {
                        "required": [
                          "face"
                        ]
                      },
                      {
                        "required": [
                          "circle"
                        ]
                      },
                      {
                        "required": [
                          "edge"
                        ]
                      },
                      {
                        "required": [
                          "point"
                        ]
                      },
                      {
                        "required": [
                          "frame"
                        ]
                      },
                      {
                        "required": [
                          "plane"
                        ]
                      },
                      {
                        "required": [
                          "axis"
                        ]
                      },
                      {
                        "required": [
                          "sketch"
                        ]
                      },
                      {
                        "required": [
                          "curve"
                        ]
                      },
                      {
                        "required": [
                          "end"
                        ]
                      }
                    ]
                  },
                  "properties": {
                    "x": {
                      "type": "null"
                    },
                    "z": {
                      "type": "null"
                    }
                  },
                  "required": [
                    "faces"
                  ]
                }
              ]
            }
          ],
          "properties": {
            "faces": {
              "items": {
                "$ref": "#/$defs/WorldPoint"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "past_chamfer": {
              "default": false,
              "type": "boolean"
            },
            "snap": {
              "anyOf": [
                {
                  "$ref": "#/$defs/BetweenFacesSnap"
                },
                {
                  "type": "null"
                }
              ]
            }
          },
          "type": "object"
        }
      ],
      "description": "A joint origin, as joint.create takes a side: a joint origin's name, or an object with occurrence and face, circle, edge or point (world coordinates, or a face's name), with path?, z?, x?, end?, past_chamfer?, on?, corner?, with `faces` (two world points on one occurrence, plus optional `snap` projected onto their midplane), or with a frame {origin, z, x?}."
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
    "SecondaryAlignment": {
      "anyOf": [
        {
          "type": "null"
        },
        {
          "additionalProperties": false,
          "properties": {
            "face": {
              "maxLength": 512,
              "minLength": 1,
              "type": "string"
            },
            "occurrence": {
              "anyOf": [
                {
                  "minimum": 0,
                  "type": "integer"
                },
                {
                  "minLength": 1,
                  "type": "string"
                }
              ]
            },
            "reverse": {
              "type": "boolean"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "occurrence": {
              "anyOf": [
                {
                  "minimum": 0,
                  "type": "integer"
                },
                {
                  "minLength": 1,
                  "type": "string"
                }
              ]
            },
            "reference": {
              "anyOf": [
                {
                  "additionalProperties": false,
                  "properties": {
                    "name": {
                      "maxLength": 512,
                      "minLength": 1,
                      "type": "string"
                    },
                    "type": {
                      "enum": [
                        "edge"
                      ]
                    }
                  },
                  "required": [
                    "type",
                    "name"
                  ],
                  "type": "object"
                },
                {
                  "additionalProperties": false,
                  "properties": {
                    "name": {
                      "maxLength": 512,
                      "minLength": 1,
                      "type": "string"
                    },
                    "type": {
                      "enum": [
                        "cylinder"
                      ]
                    }
                  },
                  "required": [
                    "type",
                    "name"
                  ],
                  "type": "object"
                },
                {
                  "additionalProperties": false,
                  "properties": {
                    "end": {
                      "maxLength": 512,
                      "minLength": 1,
                      "type": "string"
                    },
                    "name": {
                      "maxLength": 512,
                      "minLength": 1,
                      "type": "string"
                    },
                    "type": {
                      "enum": [
                        "circle_center"
                      ]
                    }
                  },
                  "required": [
                    "type",
                    "name",
                    "end"
                  ],
                  "type": "object"
                },
                {
                  "additionalProperties": false,
                  "properties": {
                    "feature": {
                      "minimum": 1,
                      "type": "integer"
                    },
                    "type": {
                      "enum": [
                        "construction"
                      ]
                    }
                  },
                  "required": [
                    "type",
                    "feature"
                  ],
                  "type": "object"
                },
                {
                  "additionalProperties": false,
                  "properties": {
                    "feature": {
                      "minimum": 1,
                      "type": "integer"
                    },
                    "type": {
                      "enum": [
                        "construction_plane"
                      ]
                    }
                  },
                  "required": [
                    "type",
                    "feature"
                  ],
                  "type": "object"
                },
                {
                  "additionalProperties": false,
                  "properties": {
                    "curve": {
                      "maxLength": 512,
                      "minLength": 1,
                      "type": "string"
                    },
                    "sketch": {
                      "minimum": 1,
                      "type": "integer"
                    },
                    "type": {
                      "enum": [
                        "sketch_line"
                      ]
                    }
                  },
                  "required": [
                    "type",
                    "sketch",
                    "curve"
                  ],
                  "type": "object"
                },
                {
                  "additionalProperties": false,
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
                        "origin_axis"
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
                  "additionalProperties": false,
                  "properties": {
                    "plane": {
                      "enum": [
                        "XY",
                        "XZ",
                        "YZ"
                      ]
                    },
                    "type": {
                      "enum": [
                        "origin_plane"
                      ]
                    }
                  },
                  "required": [
                    "type",
                    "plane"
                  ],
                  "type": "object"
                }
              ]
            },
            "reverse": {
              "type": "boolean"
            }
          },
          "required": [
            "reference"
          ],
          "type": "object"
        }
      ]
    },
    "WorldPoint": {
      "anyOf": [
        {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "type": "number"
            },
            "y": {
              "type": "number"
            },
            "z": {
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
      "description": "A point [x, y, z] in mm, or {x, y, z}, each number below 1e9 in size."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Edit a joint in place. The sides `a` and `b` take a joint origin as joint.create does; a side\nleft out keeps its place, and the two must stay on different occurrences. The joint re-solves\nand keeps its limits, its drive and the expressions it follows; a relation's values start\nagain where its parts are when its sides, type, offset, angle or flip change.",
  "properties": {
    "a": {
      "anyOf": [
        {
          "$ref": "#/$defs/JointOrigin"
        },
        {
          "type": "null"
        }
      ],
      "description": "Side a: a joint origin, as joint.create takes it. Default: a keeps its place."
    },
    "a_alignment": {
      "anyOf": [
        {
          "$ref": "#/$defs/SecondaryAlignment"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "Secondary reference on side a; null clears it, omission keeps it."
    },
    "angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The turn about that distance: an angle, or an expression the joint follows."
    },
    "b": {
      "anyOf": [
        {
          "$ref": "#/$defs/JointOrigin"
        },
        {
          "type": "null"
        }
      ],
      "description": "Side b: a joint origin, as joint.create takes it. Default: b keeps its place."
    },
    "b_alignment": {
      "anyOf": [
        {
          "$ref": "#/$defs/SecondaryAlignment"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "Secondary reference on side b; null clears it, omission keeps it."
    },
    "flip": {
      "default": null,
      "description": "Whether b's z lies along a's instead of against it, as joint.create's `flip`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "joint": {
      "$ref": "#/$defs/IdOrName",
      "description": "The joint, by id or name."
    },
    "keep_in_place": {
      "description": "Keep both occurrences at their current world placements when changing `a`, `b`,\nalignment or `type` (default false): derives `flip`, `offset`, `offset_x`, `offset_y`,\n`angle` and relation values from the current poses instead of moving the ungrounded\noccurrence. Refuses if combined with explicit placement overrides (`offset`, `offset_x`,\n`offset_y`, `angle`, `flip`, `translate_world`), expression-driven offsets/angle, or\norigins/constraints that cannot hold the current poses.",
      "type": "boolean"
    },
    "name": {
      "default": null,
      "description": "The joint's new name, at most 128 characters once surrounding spaces are cut (the joint's\nown name is taken whatever its length). Left out or blank, the joint keeps its name, but an\nautomatic one (`Rigid Joint1`) follows a changed `type`.",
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
      "description": "The distance from a's frame to b's along z: a length, or an expression the joint follows."
    },
    "offset_x": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The lateral offset along a's frame x, in mm or an expression the joint follows."
    },
    "offset_y": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The lateral offset along a's frame y, in mm or an expression the joint follows."
    },
    "quiet": {
      "default": null,
      "description": "Leave out the degrees of freedom and the fixed occurrences in the reply.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "reverse": {
      "default": null,
      "description": "Whether a revolute joint turns the other way for the same values, limits and drives, as\njoint.create's `reverse`. Default: as it is.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "suppressed": {
      "default": null,
      "description": "Suppress the joint (true) or bring it back (false).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "translate_world": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "Shift b relative to a by this vector `[dx, dy, dz]`, in mm in WORLD coordinates (#24112),\nincluding off the joint's offset axis: the joint's `offset` and `offset_x` / `offset_y`\nchange by the vector's parts along a's frame. A plain rigid joint only; not with `a`, `b`,\n`type`, `offset`, `offset_x` or `offset_y`. An offset that follows an expression keeps it,\nwith the shift added to it (`(expression) + 5 mm`)."
    },
    "type": {
      "default": null,
      "description": "The joint's type, as joint.create takes it (rigid, revolute, slider, ...).",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "joint"
  ],
  "title": "EditJointParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`joint.edit\` returns: the edited joint, the joints that disagree with the solved placement, and those the solve could not apply. Unless \`quiet\`, also each occurrence's degrees of freedom and the occurrences fixed in place. Its \`warnings\` also name each value that a drawing view's position or a kept motion trace had and the joint's new type has not.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` conflicts ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes |  |  |
| ` errors ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes |  |  |
| ` joint ` | ` integer ` | Yes | The edited joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` dof ` | ` array \| null ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` fixed ` | ` array \| null ` | No |  |  |
| ` name ` | ` string \| null ` | No | The joint's new name, when its automatic name followed its new type. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warnings ` | ` array ` of (` string `) | No | Both sides moved to other faces with \`flip\` left out while the joint has \`flip: true\`: that flip was set for the old faces and may turn b over on the new ones. Also each motion study key that a changed type moved to another value of the joint, or dropped. Left out when there is none. |  |


### Structure: ` conflicts `

- ` Array item ` — [` JointProblem `](#output-json-schema-type-jointproblem)

### Structure: ` dof `

- ` Array item ` — [` OccurrenceDof `](#output-json-schema-type-occurrencedof)

### Structure: ` errors `

- ` Array item ` — [` JointProblem `](#output-json-schema-type-jointproblem)

### Structure: ` fixed `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ConflictJoint

` object `

A joint of a conflicting loop.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ConflictKind

` "both_parts_held" ` \| ` "over_constrained_loop" ` \| ` "loop_cannot_stay_closed" `

What a conflict is.

- ` oneOf 1 ` — ` "both_parts_held" `: The joint joins two held parts (grounded, or the root): nothing can move to close it.
- ` oneOf 2 ` — ` "over_constrained_loop" `: The joint closes a loop of joints that places its parts elsewhere: the loop is over-constrained.
- ` oneOf 3 ` — ` "loop_cannot_stay_closed" `: The loop meets at the values but would have to come apart on the way to them.

#### Output JSON Schema type ConflictOccurrence

` object `

An occurrence of a conflicting loop.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | The occurrence, by id (0 is the root). | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name (\`root\` for the root). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ConflictOrigin

` object `

An origin of a conflicting loop's joint, with the persistent names it holds.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint the origin belongs to, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` occurrence ` | ` integer ` | Yes | The occurrence the origin is on, by id (0 is the root). | minimum: ` 0 `; format: ` "uint64" ` |
| ` occurrence_name ` | ` string ` | Yes | That occurrence's name. |  |
| ` references ` | ` array ` of (` string `) | Yes | The faces and edges the origin is made on, by persistent name with the feature that made each: \`Feature (F3:top)\`. |  |
| ` side ` | ` string ` | Yes | The joint's side: \`a\` or \`b\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type JointProblem

` object `

A joint the solve reports: its id, name and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | The joint's name. |  |
| ` why ` | ` string ` | Yes | Why it conflicts or could not be applied. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` joints ` | ` array ` of ([` ConflictJoint `](#output-json-schema-type-conflictjoint)) | No | For a conflict: the joints of the loop it closes, around it, the conflicting joint last. |  |
| ` kind ` | [` ConflictKind `](#output-json-schema-type-conflictkind) \| ` null ` | No | For a conflict: what kind it is. Left out for an error, and in quiet replies. |  |
| ` message ` | ` string \| null ` | No | For a conflict: the joint's loop in words with the names of its joints and occurrences, and why it conflicts (\`why\` as before). Left out for an error, and in quiet replies. |  |
| ` occurrences ` | ` array ` of ([` ConflictOccurrence `](#output-json-schema-type-conflictoccurrence)) | No | For a conflict: the occurrences of that loop, around it. |  |
| ` origins ` | ` array ` of ([` ConflictOrigin `](#output-json-schema-type-conflictorigin)) | No | For a conflict: the origins of the loop's joints that hold persistent face or edge names, with the feature that made each. Left out when they hold none. |  |


#### Output JSON Schema type OccurrenceDof

` object `

The degrees of freedom one occurrence keeps (6 free, 0 fixed).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dof ` | ` integer ` | Yes | Its remaining degrees of freedom. | minimum: ` 0 `; format: ` "uint" ` |
| ` occurrence ` | ` integer ` | Yes | The occurrence, by id (0 is the root). | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ConflictJoint": {
      "description": "A joint of a conflicting loop.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The joint, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name.",
          "type": "string"
        }
      },
      "required": [
        "id",
        "name"
      ],
      "type": "object"
    },
    "ConflictKind": {
      "description": "What a conflict is.",
      "oneOf": [
        {
          "const": "both_parts_held",
          "description": "The joint joins two held parts (grounded, or the root): nothing can move to close it.",
          "type": "string"
        },
        {
          "const": "over_constrained_loop",
          "description": "The joint closes a loop of joints that places its parts elsewhere: the loop is over-constrained.",
          "type": "string"
        },
        {
          "const": "loop_cannot_stay_closed",
          "description": "The loop meets at the values but would have to come apart on the way to them.",
          "type": "string"
        }
      ]
    },
    "ConflictOccurrence": {
      "description": "An occurrence of a conflicting loop.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The occurrence, by id (0 is the root).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name (`root` for the root).",
          "type": "string"
        }
      },
      "required": [
        "id",
        "name"
      ],
      "type": "object"
    },
    "ConflictOrigin": {
      "description": "An origin of a conflicting loop's joint, with the persistent names it holds.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint the origin belongs to, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "occurrence": {
          "description": "The occurrence the origin is on, by id (0 is the root).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "occurrence_name": {
          "description": "That occurrence's name.",
          "type": "string"
        },
        "references": {
          "description": "The faces and edges the origin is made on, by persistent name with the feature that made\neach: `Feature (F3:top)`.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "side": {
          "description": "The joint's side: `a` or `b`.",
          "type": "string"
        }
      },
      "required": [
        "joint",
        "side",
        "occurrence",
        "occurrence_name",
        "references"
      ],
      "type": "object"
    },
    "JointProblem": {
      "description": "A joint the solve reports: its id, name and why.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "joints": {
          "description": "For a conflict: the joints of the loop it closes, around it, the conflicting joint last.",
          "items": {
            "$ref": "#/$defs/ConflictJoint"
          },
          "type": "array"
        },
        "kind": {
          "anyOf": [
            {
              "$ref": "#/$defs/ConflictKind"
            },
            {
              "type": "null"
            }
          ],
          "description": "For a conflict: what kind it is. Left out for an error, and in quiet replies."
        },
        "message": {
          "description": "For a conflict: the joint's loop in words with the names of its joints and occurrences, and\nwhy it conflicts (`why` as before). Left out for an error, and in quiet replies.",
          "type": [
            "string",
            "null"
          ]
        },
        "name": {
          "description": "The joint's name.",
          "type": "string"
        },
        "occurrences": {
          "description": "For a conflict: the occurrences of that loop, around it.",
          "items": {
            "$ref": "#/$defs/ConflictOccurrence"
          },
          "type": "array"
        },
        "origins": {
          "description": "For a conflict: the origins of the loop's joints that hold persistent face or edge names,\nwith the feature that made each. Left out when they hold none.",
          "items": {
            "$ref": "#/$defs/ConflictOrigin"
          },
          "type": "array"
        },
        "why": {
          "description": "Why it conflicts or could not be applied.",
          "type": "string"
        }
      },
      "required": [
        "joint",
        "name",
        "why"
      ],
      "type": "object"
    },
    "OccurrenceDof": {
      "description": "The degrees of freedom one occurrence keeps (6 free, 0 fixed).",
      "properties": {
        "dof": {
          "description": "Its remaining degrees of freedom.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occurrence": {
          "description": "The occurrence, by id (0 is the root).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "occurrence",
        "dof"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `joint.edit` returns: the edited joint, the joints that disagree with the solved\nplacement, and those the solve could not apply. Unless `quiet`, also each occurrence's degrees\nof freedom and the occurrences fixed in place. Its `warnings` also name each value that a\ndrawing view's position or a kept motion trace had and the joint's new type has not.",
  "properties": {
    "conflicts": {
      "items": {
        "$ref": "#/$defs/JointProblem"
      },
      "type": "array"
    },
    "dof": {
      "items": {
        "$ref": "#/$defs/OccurrenceDof"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "errors": {
      "items": {
        "$ref": "#/$defs/JointProblem"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "fixed": {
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
    "joint": {
      "description": "The edited joint, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "description": "The joint's new name, when its automatic name followed its new type.",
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
    "warnings": {
      "description": "Both sides moved to other faces with `flip` left out while the joint has `flip: true`: that\nflip was set for the old faces and may turn b over on the new ones. Also each motion study\nkey that a changed type moved to another value of the joint, or dropped. Left out when there\nis none.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "joint",
    "conflicts",
    "errors"
  ],
  "title": "EditJointResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
joint; a?, b?: joint origins as joint.create takes them (a side left out keeps its place; the two must stay on different occurrences); translate_world?: [dx,dy,dz] mm in world coordinates, shifting b relative to a (plain rigid joint only; not with a, b, type or offsets; an offset that follows an expression keeps it, with the shift added), keep_in_place?: bool (default false; true derives flip, offset, offset_x/offset_y, angle and relation values from the current world poses so moving a/b or changing alignment/type keeps the parts in place; refuses if combined with offset/offset_x/offset_y/angle/flip/translate_world, expression-driven offsets/angle, or incompatible origins), type? (a motion study's keys on the joint keep their meaning: a slider's distance goes on as a cylindrical joint's; one the new type has no value for is dropped; the reply's warnings name each key moved or dropped), flip? (left out, the joint keeps its own; when a and b both move to other faces and it keeps flip: true, the reply's warnings say so), offset_x?, offset_y? (plain joints only; a number, or an expression the joint then follows), offset?, angle? (a number, or an expression the joint then follows), reverse? (a joint that only turns: it turns the other way for the same values, limits and drives; may go with keep_in_place), suppressed?, name? (left out, an automatic name such as Rigid Joint1 follows a changed type and the reply gives the new one; any other stays); the joint re-solves, keeping its limits and expressions (a relation's values start again where its parts are); an edit that places it again (not a rename alone) meets a loop it closes as joint.create does, turning an angle a half turn where only that meets it
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "joint.edit",
  "label": "Edit Joint",
  "panel": "",
  "params": "joint; a?, b?: joint origins as joint.create takes them (a side left out keeps its place; the two must stay on different occurrences); translate_world?: [dx,dy,dz] mm in world coordinates, shifting b relative to a (plain rigid joint only; not with a, b, type or offsets; an offset that follows an expression keeps it, with the shift added), keep_in_place?: bool (default false; true derives flip, offset, offset_x/offset_y, angle and relation values from the current world poses so moving a/b or changing alignment/type keeps the parts in place; refuses if combined with offset/offset_x/offset_y/angle/flip/translate_world, expression-driven offsets/angle, or incompatible origins), type? (a motion study's keys on the joint keep their meaning: a slider's distance goes on as a cylindrical joint's; one the new type has no value for is dropped; the reply's warnings name each key moved or dropped), flip? (left out, the joint keeps its own; when a and b both move to other faces and it keeps flip: true, the reply's warnings say so), offset_x?, offset_y? (plain joints only; a number, or an expression the joint then follows), offset?, angle? (a number, or an expression the joint then follows), reverse? (a joint that only turns: it turns the other way for the same values, limits and drives; may go with keep_in_place), suppressed?, name? (left out, an automatic name such as Rigid Joint1 follows a changed type and the reply gives the new one; any other stays); the joint re-solves, keeping its limits and expressions (a relation's values start again where its parts are); an edit that places it again (not a rename alone) meets a loop it closes as joint.create does, turning an angle a half turn where only that meets it",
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
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | input: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | input: modified, output: modified |
| 0.52.0 | unchanged | input: modified, output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | metadata changed | input: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
