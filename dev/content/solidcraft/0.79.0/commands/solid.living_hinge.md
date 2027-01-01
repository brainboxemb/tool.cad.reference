{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "solid.living_hinge",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/solid.living_hinge.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/solid.living_hinge.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/solid.living_hinge.json)

## Input JSON Schema

Cut rows of staggered slots through a plate inside a sketch's closed profiles, so a laser-cut plywood, MDF or acrylic plate can bend there. A profile's outer loop is the area; a loop inside it is a keep-out no slot crosses. The slots are cut in one operation, a few hundred at most (the command help names the limit); a sheet metal body is refused. The faces cut have no stable names yet.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bridge ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes | The material between two slots in one row, at least 0.001 mm. |  |
| ` row_spacing ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes | Center line to center line between rows: more than \`slot\_width\` by at least 0.001 mm. |  |
| ` slot_length ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes | A slot's length tip to tip, as cut: more than \`slot\_width\` by at least 0.001 mm. |  |
| ` anchor ` | [` PointExpr3 `](#input-json-schema-type-pointexpr3) | No | A slot of row 0 is centered on this point, projected onto the sketch plane. Default: the pattern centered on the area. |  |
| ` angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | The slots' direction, which is the bend axis, from the sketch's X axis. Default: along the area's longer side (0 or 90 deg), stored in the feature when it is made. |  |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` clip ` | [` HingeClipParam `](#input-json-schema-type-hingeclipparam) \| ` null ` | No | Slots the edges cross. Default: run\_out. |  |
| ` margin ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The least material between a slot's end and every edge of the area and its keep-outs, 0 or more. Default: 0. |  |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` profiles ` | [` Profiles `](#input-json-schema-type-profiles) | No | Which of the sketch's profiles hold the area and its keep-outs. Default: every drawn profile, a loop inside another being its keep-out. |  |
| ` sketch ` | [` IdOrName `](#input-json-schema-type-idorname) | No | The sketch holding the area, by id or name. Default: the active sketch, else the last one. |  |
| ` slot_width ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The cut's width, about a laser's kerf, at least 0.001 mm. Default: 0.2 mm. |  |
| ` target_features ` | [` FeatureRefList `](#input-json-schema-type-featurereflist) \| ` null ` | No | Upstream features whose live created bodies are dynamically targeted alongside \`targets\` (by feature id or name). |  |
| ` targets ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The plate to cut. Default: the bodies of the active component (or \`participants\`). |  |


### Structure: ` angle `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` clip `

- ` anyOf 1 ` — [` HingeClipParam `](#input-json-schema-type-hingeclipparam)
- ` anyOf 2 ` — ` null `

### Structure: ` margin `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` slot_width `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` target_features `

- ` anyOf 1 ` — [` FeatureRefList `](#input-json-schema-type-featurereflist)
- ` anyOf 2 ` — ` null `

### Structure: ` targets `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AngleExpr

` number ` \| ` string `

An angle: a number of degrees, or an expression such as "30 deg" or "a / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type FeatureRefList

` integer \| string ` \| ` array ` of (` integer \| string `)

Upstream feature(s), by id or name, whose live created bodies are dynamically selected.

- ` anyOf 1 ` — ` integer \| string `: A feature by id (a whole number) or by name. minimum: ` 0 `
- ` anyOf 2 ` — ` array ` of (` integer \| string `): minItems: ` 0 `; maxItems: ` 10000 `
    - ` Array item ` — ` integer \| string `: A feature by id (a whole number) or by name. minimum: ` 0 `

#### Input JSON Schema type HingeClipParam

` "run_out" ` \| ` "shorten" ` \| ` "whole" `

What happens to slots the edges cross.

- ` oneOf 1 ` — ` "run_out" `: Of two neighboring rows, the one whose slot center is nearer the plate's edge runs out through it; the rest are shortened.
- ` oneOf 2 ` — ` "shorten" `: No slot runs out: a solid border along the plate's edge.
- ` oneOf 3 ` — ` "whole" `: Only whole slots are cut.

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type PointExpr3

` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)) \| ` object `

A point: \[x, y, z\] or \{"x", "y", "z"\}, each a number in mm or a length expression.

- ` anyOf 1 ` — ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` object `
    - ` x ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` y ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` z ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)

#### Input JSON Schema type Profiles

` string ` \| ` integer ` \| ` array ` of (` integer `) \| ` array ` of (` object `) \| ` array ` of (` array ` of (` string `) \| ` object ` \| ` object `) \| ` array ` of (` integer ` \| ` object ` \| ` array ` of (` string `) \| ` object ` \| ` object `) \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

Which sketch profiles to use: "all" (every drawn profile, drawn holes filled, letters keeping their counters; any case), an index, or a list of indices, of \{"point": \[x, y\]\} inside a profile, or of curve selections (a list of curve ids, \{"curves": \[ids\]\} or \{"loops": \[...\]\}), or a list mixing those picks, read with the feature's sketch. Picks by index or point are stored by the curves around the profile. Left out, a solid feature takes every drawn profile, a loop inside another its hole, projected edges neither adding nor cutting; where the sketch has such a loop that is usually saved as \{"type": "drawn\_material\_filled"\}, worked out again on every rebuild (a sketch past the size the nesting is worked out within saves "all", and whole faces a projection outlines keep their face pick).

- ` anyOf 1 ` — ` string `: pattern: ` "^[Aa][Ll][Ll]$" `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
- ` anyOf 3 ` — ` array ` of (` integer `): minItems: ` 1 `; maxItems: ` 10000 `
    - ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
- ` anyOf 4 ` — ` array ` of (` object `): minItems: ` 1 `; maxItems: ` 10000 `
    - ` Array item ` — ` object `
        - ` point ` — [` Point2 `](#input-json-schema-type-point2) (required in this object)
- ` anyOf 5 ` — ` array ` of (` array ` of (` string `) \| ` object ` \| ` object `): minItems: ` 1 `; maxItems: ` 10000 `
    - ` Array item ` — ` array ` of (` string `) \| ` object ` \| ` object `
        - ` anyOf 1 ` — ` array ` of (` string `): minItems: ` 1 `
            - ` Array item ` — ` string `
        - ` anyOf 2 ` — ` object `
            - ` curves ` — ` string ` \| ` array ` of (` string `) (required in this object)
                - Further nesting: see exact JSON Schema.
        - ` anyOf 3 ` — ` object `
            - ` loops ` — ` array ` of (` object `) (required in this object): minItems: ` 1 `
                - Further nesting: see exact JSON Schema.
- ` anyOf 6 ` — ` array ` of (` integer ` \| ` object ` \| ` array ` of (` string `) \| ` object ` \| ` object `): minItems: ` 1 `; maxItems: ` 10000 `
    - ` Array item ` — ` integer ` \| ` object ` \| ` array ` of (` string `) \| ` object ` \| ` object `
        - ` anyOf 1 ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
        - ` anyOf 2 ` — ` object `
            - ` point ` — [` Point2 `](#input-json-schema-type-point2) (required in this object)
        - ` anyOf 3 ` — ` array ` of (` string `): minItems: ` 1 `
            - ` Array item ` — ` string `
        - ` anyOf 4 ` — ` object `
            - ` curves ` — ` string ` \| ` array ` of (` string `) (required in this object)
                - Further nesting: see exact JSON Schema.
        - ` anyOf 5 ` — ` object `
            - ` loops ` — ` array ` of (` object `) (required in this object): minItems: ` 1 `
                - Further nesting: see exact JSON Schema.
- ` anyOf 7 ` — ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `: Internal selections written by the app.
    - ` anyOf 1 ` — ` object `
        - ` type ` — ` enum ` (required in this object): enum: ` ["whole_boundaries"] `
    - ` anyOf 2 ` — ` object `
        - ` type ` — ` enum ` (required in this object): enum: ` ["drawn_material", "drawn_material_filled"] `
    - ` anyOf 3 ` — ` object `
        - ` links ` — ` array ` of (` string `) (required in this object): minItems: ` 1 `; maxItems: ` 128 `
            - ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 512 `
        - ` type ` — ` enum ` (required in this object): enum: ` ["text_regions"] `
    - ` anyOf 4 ` — ` object `
        - ` links ` — ` array ` of (` string `) (required in this object): minItems: ` 1 `; maxItems: ` 128 `
            - ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 512 `
        - ` type ` — ` enum ` (required in this object): enum: ` ["linked_faces"] `
    - ` anyOf 5 ` — ` object `
        - ` loops ` — ` array ` of (` array ` of (` object `)) (required in this object): At most 65,536 curve entries across all loops. minItems: ` 1 `; maxItems: ` 1024 `
            - ` Array item ` — ` array ` of (` object `): minItems: ` 1 `; maxItems: ` 512 `
                - Further nesting: see exact JSON Schema.
        - ` type ` — ` enum ` (required in this object): enum: ` ["sided_curves"] `
    - ` anyOf 6 ` — ` object `
        - ` offset_boundaries ` — ` array ` of (` string `) (required in this object): minItems: ` 1 `; maxItems: ` 128 `
            - ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 512 `
    - ` anyOf 7 ` — ` object `
        - ` associations ` — ` array ` of (` string `) (required in this object): minItems: ` 1 `; maxItems: ` 128 `
            - ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 512 `
        - ` type ` — ` enum ` (required in this object): enum: ` ["offset_boundaries"] `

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
    "FeatureRefList": {
      "anyOf": [
        {
          "description": "A feature by id (a whole number) or by name.",
          "minimum": 0,
          "type": [
            "integer",
            "string"
          ]
        },
        {
          "items": {
            "description": "A feature by id (a whole number) or by name.",
            "minimum": 0,
            "type": [
              "integer",
              "string"
            ]
          },
          "maxItems": 10000,
          "minItems": 0,
          "type": "array"
        }
      ],
      "description": "Upstream feature(s), by id or name, whose live created bodies are dynamically selected."
    },
    "HingeClipParam": {
      "description": "What happens to slots the edges cross.",
      "oneOf": [
        {
          "const": "run_out",
          "description": "Of two neighboring rows, the one whose slot center is nearer the plate's edge runs out\nthrough it; the rest are shortened.",
          "type": "string"
        },
        {
          "const": "shorten",
          "description": "No slot runs out: a solid border along the plate's edge.",
          "type": "string"
        },
        {
          "const": "whole",
          "description": "Only whole slots are cut.",
          "type": "string"
        }
      ]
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
    "Point2": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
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
            }
          },
          "required": [
            "x",
            "y"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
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
    "Profiles": {
      "anyOf": [
        {
          "pattern": "^[Aa][Ll][Ll]$",
          "type": "string"
        },
        {
          "maximum": 18446744073709551615,
          "minimum": 0,
          "type": "integer"
        },
        {
          "items": {
            "maximum": 18446744073709551615,
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 10000,
          "minItems": 1,
          "type": "array"
        },
        {
          "items": {
            "properties": {
              "point": {
                "$ref": "#/$defs/Point2"
              }
            },
            "required": [
              "point"
            ],
            "type": "object"
          },
          "maxItems": 10000,
          "minItems": 1,
          "type": "array"
        },
        {
          "items": {
            "anyOf": [
              {
                "items": {
                  "type": "string"
                },
                "minItems": 1,
                "type": "array"
              },
              {
                "properties": {
                  "curves": {
                    "anyOf": [
                      {
                        "type": "string"
                      },
                      {
                        "items": {
                          "type": "string"
                        },
                        "minItems": 1,
                        "type": "array"
                      }
                    ]
                  }
                },
                "required": [
                  "curves"
                ],
                "type": "object"
              },
              {
                "not": {
                  "required": [
                    "curves"
                  ]
                },
                "properties": {
                  "loops": {
                    "items": {
                      "properties": {
                        "curves": {
                          "anyOf": [
                            {
                              "type": "string"
                            },
                            {
                              "items": {
                                "type": "string"
                              },
                              "minItems": 1,
                              "type": "array"
                            }
                          ]
                        },
                        "outer": {
                          "type": "boolean"
                        }
                      },
                      "required": [
                        "curves"
                      ],
                      "type": "object"
                    },
                    "minItems": 1,
                    "type": "array"
                  }
                },
                "required": [
                  "loops"
                ],
                "type": "object"
              }
            ]
          },
          "maxItems": 10000,
          "minItems": 1,
          "not": {
            "items": {
              "required": [
                "point"
              ],
              "type": "object"
            }
          },
          "type": "array"
        },
        {
          "items": {
            "anyOf": [
              {
                "maximum": 18446744073709551615,
                "minimum": 0,
                "type": "integer"
              },
              {
                "not": {
                  "anyOf": [
                    {
                      "required": [
                        "curves"
                      ]
                    },
                    {
                      "required": [
                        "loops"
                      ]
                    }
                  ]
                },
                "properties": {
                  "point": {
                    "$ref": "#/$defs/Point2"
                  }
                },
                "required": [
                  "point"
                ],
                "type": "object"
              },
              {
                "items": {
                  "type": "string"
                },
                "minItems": 1,
                "type": "array"
              },
              {
                "properties": {
                  "curves": {
                    "anyOf": [
                      {
                        "type": "string"
                      },
                      {
                        "items": {
                          "type": "string"
                        },
                        "minItems": 1,
                        "type": "array"
                      }
                    ]
                  }
                },
                "required": [
                  "curves"
                ],
                "type": "object"
              },
              {
                "not": {
                  "required": [
                    "curves"
                  ]
                },
                "properties": {
                  "loops": {
                    "items": {
                      "properties": {
                        "curves": {
                          "anyOf": [
                            {
                              "type": "string"
                            },
                            {
                              "items": {
                                "type": "string"
                              },
                              "minItems": 1,
                              "type": "array"
                            }
                          ]
                        },
                        "outer": {
                          "type": "boolean"
                        }
                      },
                      "required": [
                        "curves"
                      ],
                      "type": "object"
                    },
                    "minItems": 1,
                    "type": "array"
                  }
                },
                "required": [
                  "loops"
                ],
                "type": "object"
              }
            ]
          },
          "maxItems": 10000,
          "minItems": 1,
          "not": {
            "items": {
              "required": [
                "point"
              ],
              "type": "object"
            }
          },
          "type": "array"
        },
        {
          "anyOf": [
            {
              "properties": {
                "type": {
                  "enum": [
                    "whole_boundaries"
                  ]
                }
              },
              "required": [
                "type"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "type": {
                  "enum": [
                    "drawn_material",
                    "drawn_material_filled"
                  ]
                }
              },
              "required": [
                "type"
              ],
              "type": "object"
            },
            {
              "properties": {
                "links": {
                  "items": {
                    "maxLength": 512,
                    "minLength": 1,
                    "type": "string"
                  },
                  "maxItems": 128,
                  "minItems": 1,
                  "type": "array",
                  "uniqueItems": true
                },
                "type": {
                  "enum": [
                    "text_regions"
                  ]
                }
              },
              "required": [
                "type",
                "links"
              ],
              "type": "object"
            },
            {
              "properties": {
                "links": {
                  "items": {
                    "maxLength": 512,
                    "minLength": 1,
                    "type": "string"
                  },
                  "maxItems": 128,
                  "minItems": 1,
                  "type": "array",
                  "uniqueItems": true
                },
                "type": {
                  "enum": [
                    "linked_faces"
                  ]
                }
              },
              "required": [
                "type",
                "links"
              ],
              "type": "object"
            },
            {
              "properties": {
                "loops": {
                  "description": "At most 65,536 curve entries across all loops.",
                  "items": {
                    "items": {
                      "additionalProperties": false,
                      "properties": {
                        "curve": {
                          "type": "string"
                        },
                        "side": {
                          "enum": [
                            "inside",
                            "outside",
                            "left",
                            "right",
                            "both"
                          ]
                        }
                      },
                      "required": [
                        "curve",
                        "side"
                      ],
                      "type": "object"
                    },
                    "maxItems": 512,
                    "minItems": 1,
                    "type": "array"
                  },
                  "maxItems": 1024,
                  "minItems": 1,
                  "type": "array"
                },
                "type": {
                  "enum": [
                    "sided_curves"
                  ]
                }
              },
              "required": [
                "type",
                "loops"
              ],
              "type": "object"
            },
            {
              "not": {
                "properties": {
                  "type": {
                    "enum": [
                      "whole_boundaries",
                      "drawn_material",
                      "drawn_material_filled"
                    ]
                  }
                },
                "required": [
                  "type"
                ]
              },
              "properties": {
                "offset_boundaries": {
                  "items": {
                    "maxLength": 512,
                    "minLength": 1,
                    "type": "string"
                  },
                  "maxItems": 128,
                  "minItems": 1,
                  "type": "array",
                  "uniqueItems": true
                }
              },
              "required": [
                "offset_boundaries"
              ],
              "type": "object"
            },
            {
              "not": {
                "required": [
                  "offset_boundaries"
                ]
              },
              "properties": {
                "associations": {
                  "items": {
                    "maxLength": 512,
                    "minLength": 1,
                    "type": "string"
                  },
                  "maxItems": 128,
                  "minItems": 1,
                  "type": "array",
                  "uniqueItems": true
                },
                "type": {
                  "enum": [
                    "offset_boundaries"
                  ]
                }
              },
              "required": [
                "type",
                "associations"
              ],
              "type": "object"
            }
          ],
          "description": "Internal selections written by the app."
        }
      ],
      "description": "Which sketch profiles to use: \"all\" (every drawn profile, drawn holes filled, letters keeping their counters; any case), an index, or a list of indices, of {\"point\": [x, y]} inside a profile, or of curve selections (a list of curve ids, {\"curves\": [ids]} or {\"loops\": [...]}), or a list mixing those picks, read with the feature's sketch. Picks by index or point are stored by the curves around the profile. Left out, a solid feature takes every drawn profile, a loop inside another its hole, projected edges neither adding nor cutting; where the sketch has such a loop that is usually saved as {\"type\": \"drawn_material_filled\"}, worked out again on every rebuild (a sketch past the size the nesting is worked out within saves \"all\", and whole faces a projection outlines keep their face pick)."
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
  "description": "Cut rows of staggered slots through a plate inside a sketch's closed profiles, so a laser-cut\nplywood, MDF or acrylic plate can bend there. A profile's outer loop is the area; a loop inside\nit is a keep-out no slot crosses. The slots are cut in one operation, a few hundred at most\n(the command help names the limit); a sheet metal body is refused. The faces cut have no\nstable names yet.",
  "properties": {
    "anchor": {
      "$ref": "#/$defs/PointExpr3",
      "description": "A slot of row 0 is centered on this point, projected onto the sketch plane. Default: the\npattern centered on the area."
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
      "description": "The slots' direction, which is the bend axis, from the sketch's X axis. Default: along the\narea's longer side (0 or 90 deg), stored in the feature when it is made."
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
    "bridge": {
      "$ref": "#/$defs/LengthExpr",
      "description": "The material between two slots in one row, at least 0.001 mm."
    },
    "clip": {
      "anyOf": [
        {
          "$ref": "#/$defs/HingeClipParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "Slots the edges cross. Default: run_out."
    },
    "margin": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The least material between a slot's end and every edge of the area and its keep-outs,\n0 or more. Default: 0."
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
    },
    "profiles": {
      "$ref": "#/$defs/Profiles",
      "description": "Which of the sketch's profiles hold the area and its keep-outs. Default: every drawn\nprofile, a loop inside another being its keep-out."
    },
    "row_spacing": {
      "$ref": "#/$defs/LengthExpr",
      "description": "Center line to center line between rows: more than `slot_width` by at least 0.001 mm."
    },
    "sketch": {
      "$ref": "#/$defs/IdOrName",
      "description": "The sketch holding the area, by id or name. Default: the active sketch, else the last one."
    },
    "slot_length": {
      "$ref": "#/$defs/LengthExpr",
      "description": "A slot's length tip to tip, as cut: more than `slot_width` by at least 0.001 mm."
    },
    "slot_width": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The cut's width, about a laser's kerf, at least 0.001 mm. Default: 0.2 mm."
    },
    "target_features": {
      "anyOf": [
        {
          "$ref": "#/$defs/FeatureRefList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Upstream features whose live created bodies are dynamically targeted alongside `targets`\n(by feature id or name)."
    },
    "targets": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The plate to cut. Default: the bodies of the active component (or `participants`)."
    }
  },
  "required": [
    "slot_length",
    "bridge",
    "row_spacing"
  ],
  "title": "LivingHingeParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`solid.living\_hinge\` returns: the feature, and what its evaluation cut.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` band_width_mm ` | ` number ` | Yes | The band's width across the rows (mm). | format: ` "double" ` |
| ` bodies ` | ` array ` of (` string `) | Yes | Every body after the feature. |  |
| ` changed_bodies ` | ` array ` of (` string `) | Yes | Bodies that were there before and now have other geometry. |  |
| ` created_bodies ` | ` array ` of (` string `) | Yes | The bodies the feature made. |  |
| ` cut_length_mm ` | ` number ` | Yes | The slots' center lines, summed (mm). | format: ` "double" ` |
| ` feature ` | ` integer ` | Yes | The new feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` left_out ` | ` integer ` | Yes | Lattice slots that met the material and were left out. | minimum: ` 0 `; format: ` "uint" ` |
| ` ms ` | ` number \| null ` | Yes | How long the feature took to evaluate, in milliseconds; \`null\` when that is not known (its result was taken from a design file that keeps no times, and not evaluated since). | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` open_area_mm2 ` | ` number ` | Yes | The area the slots open (mm²). | format: ` "double" ` |
| ` outline_length_mm ` | ` number ` | Yes | The slots' outlines, summed (mm). | format: ` "double" ` |
| ` removed_bodies ` | ` array ` of (` string `) | Yes | Bodies that are gone. |  |
| ` rows ` | ` integer ` | Yes | Rows holding at least one slot. | minimum: ` 0 `; format: ` "uint" ` |
| ` run_out ` | ` integer ` | Yes | Slots that run out through the plate's edge. | minimum: ` 0 `; format: ` "uint" ` |
| ` shortened ` | ` integer ` | Yes | Slots shortened by an edge. | minimum: ` 0 `; format: ` "uint" ` |
| ` slots ` | ` integer ` | Yes | Slots cut. | minimum: ` 0 `; format: ` "uint" ` |
| ` warning ` | ` string \| null ` | Yes | A warning from the evaluation (a Boolean that needed a retry, a reference found again elsewhere), or \`null\`. |  |
| ` whole ` | ` integer ` | Yes | Slots cut as the lattice has them. | minimum: ` 0 `; format: ` "uint" ` |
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
  "description": "What `solid.living_hinge` returns: the feature, and what its evaluation cut.",
  "properties": {
    "band_width_mm": {
      "description": "The band's width across the rows (mm).",
      "format": "double",
      "type": "number"
    },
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
    "cut_length_mm": {
      "description": "The slots' center lines, summed (mm).",
      "format": "double",
      "type": "number"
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
    "left_out": {
      "description": "Lattice slots that met the material and were left out.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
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
    "open_area_mm2": {
      "description": "The area the slots open (mm²).",
      "format": "double",
      "type": "number"
    },
    "outline_length_mm": {
      "description": "The slots' outlines, summed (mm).",
      "format": "double",
      "type": "number"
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
    "rows": {
      "description": "Rows holding at least one slot.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "run_out": {
      "description": "Slots that run out through the plate's edge.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "shortened": {
      "description": "Slots shortened by an edge.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "sides": {
      "description": "A boundary surface's sides with g1 or g2, `u` before `v`: how the surface meets the faces\nbeside each. Left out by every other feature, and where no side has either.",
      "items": {
        "$ref": "#/$defs/BoundarySide"
      },
      "type": "array"
    },
    "slots": {
      "description": "Slots cut.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "warning": {
      "description": "A warning from the evaluation (a Boolean that needed a retry, a reference found again\nelsewhere), or `null`.",
      "type": [
        "string",
        "null"
      ]
    },
    "whole": {
      "description": "Slots cut as the lattice has them.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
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
    "slots",
    "rows",
    "whole",
    "shortened",
    "run_out",
    "left_out",
    "cut_length_mm",
    "outline_length_mm",
    "open_area_mm2",
    "band_width_mm"
  ],
  "title": "LivingHingeResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
slot_length: expr (a slot's length tip to tip, as cut); bridge: expr (the material between two slots in one row); row_spacing: expr (center line to center line between rows); slot_width?: expr (the cut's width, about a laser's kerf; default 0.2 mm); angle?: expr (the slots' direction, which is the bend axis, from the sketch's X axis; default: along the area's longer side, 0 or 90 deg, stored in the feature); anchor?: [x,y,z] (a slot's center, projected onto the sketch plane; default: the pattern centered on the area); clip?: run_out|shorten|whole (slots the edges cross: every other row runs out through the plate's edge and the rest are shortened; all shortened, leaving a solid border; or only whole slots; default run_out); margin?: expr (the least material between a slot's end and every edge of the area and its keep-outs; default 0); sketch?: id|name (default: active or last sketch; its closed profiles hold the area: a loop inside another is a keep-out); profiles?: as solid.extrude; targets?: [body] (the plate; default: the one body with a face in the sketch's plane under the area, found when the feature is made and stored in it); target_features?: [id|name] (upstream features whose live bodies are targeted dynamically alongside targets). Cuts through the plate, at most 500 slots in one operation (more are refused with their count). Not for sheet metal yet. The faces cut have no stable names yet; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "living_hinge",
  "id": "solid.living_hinge",
  "label": "Living Hinge",
  "panel": "",
  "params": "slot_length: expr (a slot's length tip to tip, as cut); bridge: expr (the material between two slots in one row); row_spacing: expr (center line to center line between rows); slot_width?: expr (the cut's width, about a laser's kerf; default 0.2 mm); angle?: expr (the slots' direction, which is the bend axis, from the sketch's X axis; default: along the area's longer side, 0 or 90 deg, stored in the feature); anchor?: [x,y,z] (a slot's center, projected onto the sketch plane; default: the pattern centered on the area); clip?: run_out|shorten|whole (slots the edges cross: every other row runs out through the plate's edge and the rest are shortened; all shortened, leaving a solid border; or only whole slots; default run_out); margin?: expr (the least material between a slot's end and every edge of the area and its keep-outs; default 0); sketch?: id|name (default: active or last sketch; its closed profiles hold the area: a loop inside another is a keep-out); profiles?: as solid.extrude; targets?: [body] (the plate; default: the one body with a face in the sketch's plane under the area, found when the feature is made and stored in it); target_features?: [id|name] (upstream features whose live bodies are targeted dynamically alongside targets). Cuts through the plate, at most 500 slots in one operation (more are refused with their count). Not for sheet metal yet. The faces cut have no stable names yet; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": true,
      "label": "Living Hinge",
      "tab": "Model"
    }
  ],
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
