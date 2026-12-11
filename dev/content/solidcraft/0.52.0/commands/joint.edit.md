{
  "referenceBackend": "solidcraft",
  "referenceCategory": "joint",
  "referenceKind": "command",
  "referenceVersion": "0.52.0",
  "title": "joint.edit",
  "type": "reference",
  "url": "/solidcraft/0.52.0/commands/joint.edit.html"
}

[Registry JSON](../../../../solidcraft/0.52.0/commands/joint.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.52.0/describe/joint.edit.json)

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
| ` name ` | ` string \| null ` | No | The joint's new name, at most 128 characters once surrounding spaces are cut (the joint's own name is taken whatever its length). Blank text changes nothing. | default: ` null ` |
| ` offset ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The distance from a's frame to b's along z: a length, or an expression the joint follows. |  |
| ` offset_x ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The lateral offset along a's frame x, in mm or an expression the joint follows. |  |
| ` offset_y ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The lateral offset along a's frame y, in mm or an expression the joint follows. |  |
| ` quiet ` | ` boolean \| null ` | No | Leave out the degrees of freedom and the fixed occurrences in the reply. | default: ` null ` |
| ` suppressed ` | ` boolean \| null ` | No | Suppress the joint (true) or bring it back (false). | default: ` null ` |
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

A joint origin, as joint.create takes a side: a joint origin's name, or an object with occurrence and face, circle, edge or point (world coordinates, or a face's name), with path?, z?, x?, end?, on?, corner?, with \`faces\` (two world points on one occurrence, plus optional \`snap\` projected onto their midplane), or with a frame \{origin, z, x?\}.

- ` anyOf 1 ` — ` string `: minLength: ` 1 `
- ` anyOf 2 ` — ` not specified ` \| ` not specified ` & ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` & ` not specified ` \| ` not specified `
    - ` faces ` — ` array ` of ([` WorldPoint `](#input-json-schema-type-worldpoint)): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — [` WorldPoint `](#input-json-schema-type-worldpoint)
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
      "description": "A joint origin, as joint.create takes a side: a joint origin's name, or an object with occurrence and face, circle, edge or point (world coordinates, or a face's name), with path?, z?, x?, end?, on?, corner?, with `faces` (two world points on one occurrence, plus optional `snap` projected onto their midplane), or with a frame {origin, z, x?}."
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
    "name": {
      "default": null,
      "description": "The joint's new name, at most 128 characters once surrounding spaces are cut (the joint's\nown name is taken whatever its length). Blank text changes nothing.",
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
    "suppressed": {
      "default": null,
      "description": "Suppress the joint (true) or bring it back (false).",
      "type": [
        "boolean",
        "null"
      ]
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

What \`joint.edit\` returns: the edited joint, the joints that disagree with the solved placement, and those the solve could not apply. Unless \`quiet\`, also each occurrence's degrees of freedom and the occurrences fixed in place.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` conflicts ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes |  |  |
| ` errors ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes |  |  |
| ` joint ` | ` integer ` | Yes | The edited joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` dof ` | ` array \| null ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` fixed ` | ` array \| null ` | No |  |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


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

### Referenced types

#### Output JSON Schema type JointProblem

` object `

A joint the solve reports: its id, name and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | The joint's name. |  |
| ` why ` | ` string ` | Yes | Why it conflicts or could not be applied. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
        "name": {
          "description": "The joint's name.",
          "type": "string"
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
  "description": "What `joint.edit` returns: the edited joint, the joints that disagree with the solved\nplacement, and those the solve could not apply. Unless `quiet`, also each occurrence's degrees\nof freedom and the occurrences fixed in place.",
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
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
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
joint; a?, b?: joint origins as joint.create takes them (a side left out keeps its place; the two must stay on different occurrences); type?, flip?, offset_x?, offset_y? (plain joints only; a number, or an expression the joint then follows), offset?, angle? (a number, or an expression the joint then follows), suppressed?, name?; the joint re-solves, keeping its limits and expressions (a relation's values start again where its parts are); an edit that places it again (not a rename alone) meets a loop it closes as joint.create does, turning an angle a half turn where only that meets it
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "joint.edit",
  "label": "Edit Joint",
  "panel": "",
  "params": "joint; a?, b?: joint origins as joint.create takes them (a side left out keeps its place; the two must stay on different occurrences); type?, flip?, offset_x?, offset_y? (plain joints only; a number, or an expression the joint then follows), offset?, angle? (a number, or an expression the joint then follows), suppressed?, name?; the joint re-solves, keeping its limits and expressions (a relation's values start again where its parts are); an edit that places it again (not a rename alone) meets a loop it closes as joint.create does, turning an angle a half turn where only that meets it",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/joint.edit.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/joint.edit.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/joint.edit.md) | metadata changed | input: modified |
| [0.54.1](../../0.54.1/commands/joint.edit.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/joint.edit.md) | metadata changed | input: modified, output: modified |
| 0.52.0 (current) | unchanged | input: modified, output: modified |
| [0.50.0](../../0.50.0/commands/joint.edit.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/joint.edit.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/joint.edit.md) | metadata changed | input: modified, output: modified |
| [0.45.0](../../0.45.0/commands/joint.edit.md) | metadata changed | input: modified |
| [0.43.0](../../0.43.0/commands/joint.edit.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/joint.edit.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
