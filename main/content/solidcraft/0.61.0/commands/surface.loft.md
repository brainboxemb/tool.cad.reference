{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "surface.loft",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/surface.loft.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/surface.loft.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/surface.loft.json)

## Input JSON Schema

A surface body through sections in order, ruled between two and smooth through three or more, with no caps. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sections ` | ` array ` of (` object ` \| ` object `) | Yes | The sections in order, 2 to 50, all open or all closed. Each is one chain: \{"sketch", "curves"?, "profiles"?\} (a profile without holes, or curves meeting end to end) or \{"body", "edges"\} (points on a chain of a body's edges; the face the chain bounds is the surface that end repeats). | minItems: ` 2 `; maxItems: ` 50 ` |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` connectors ` | ` array \| null ` | No | Points the walls join (at most 64): each connector one point on every section, in the sections' order. The vertices between two connectors pair as the loft pairs them without connectors. Planar sketch sections, both ends g0. | maxItems: ` 64 ` |
| ` continuity ` | ` array ` of (` string `) | No | How much of the surface at the first and at the last section the loft repeats: g0 (the default), g1 the tangent plane, g2 also the curvature, g3 also how that curvature changes. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` crown ` | ` array \| null ` | No | How full each end leaves, -0.9 flattest to 3 fullest. Default: 0 at both. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` faced ` | ` boolean \| null ` | No | Through planar sketch sections, the walls face out of the region closed sections bound, as \`solid.loft\`'s faces do, and along an open section's direction crossed with its sketch normal, as \`surface.extrude\`'s. Default: true. False keeps each wall along its skinned surface's normal, as surface lofts saved before it build. | default: ` null ` |
| ` leave ` | ` array \| null ` | No | How the loft leaves its first section and arrives at its last: two entries, each null (as without it) or \{angle, strength\}. Planar sketch sections, both ends g0, no rails. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` rail_fit ` | [` RailFit `](#input-json-schema-type-railfit) \| ` null ` | No | How the rails reshape the sections. Default: scale. Used only with \`rails\`. A side whose edge lies in one plane in every section (within 1e-9 of the loft's size) stays in that plane when one of one or two rails lies in it: the sections are sized along and across the plane instead of turned. With one rail \`rail\_fit\` still decides both ways (scale: the rail's size both ways; stretch: each way its share of the stretch toward the rail); with two rails each way is sized by the rails and \`rail\_fit\` only decides a way they do not set. Where that sizing cannot keep every such plane and follow the rails, the sections turn as without the plane: a rail crossing a kept plane, two rails almost level (under 1/1000 of their distance) along a way they move apart, or two kept planes almost parallel (within 1e-6 rad) that the rails size differently across and along (stretch). |  |
| ` rails ` | [` LoftRails `](#input-json-schema-type-loftrails) \| ` null ` | No |  |  |
| ` sampled_ends ` | ` boolean \| null ` | No | Ends above g0 through planar sketch sections leave towards the next section's centre, sampled, as surface lofts saved before #20545 build them. Default: false, each such end square to its section's plane, meeting the straight extrusion of the section with the continuity asked, exactly, as \`solid.loft\`'s. | default: ` null ` |
| ` stays_surface ` | ` boolean \| null ` | No | A result whose shells close stays a surface body, which Stitch makes a solid. Default: true. False makes a solid of it, as features saved before it keep. | default: ` null ` |


### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` connectors `

- ` Array item ` — ` array ` of (` object `): minItems: ` 2 `; maxItems: ` 50 `
    - ` Array item ` — ` object `
        - ` at ` — ` number ` (required in this object): The fraction of the curve's own parameter in its drawn direction, 0 at its start and 1 at its end. minimum: ` 0 `; maximum: ` 1 `
        - ` curve ` — ` string ` (required in this object): The id of a curve of the section's sketch. minLength: ` 1 `; maxLength: ` 256 `

### Structure: ` continuity `

- ` Array item ` — ` string `: pattern: ` "^\\s*[gG][0-3]\\s*$" `

### Structure: ` crown `

- ` Array item ` — ` number `: minimum: ` -0.9 `; maximum: ` 3.0 `

### Structure: ` leave `

- ` Array item ` — ` null ` \| ` object `
    - ` anyOf 1 ` — ` null `
    - ` anyOf 2 ` — ` object `
        - ` angle ` — ` number `: Degrees the direction the loft leaves the section in turns, positive outwards. Default 0. minimum: ` -85 `; maximum: ` 85 `
        - ` strength ` — ` number `: How strongly the loft holds that direction against the loft without it, above 0 and below 3. Default 1. exclusiveMinimum: ` 0 `; exclusiveMaximum: ` 3 `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` rail_fit `

- ` anyOf 1 ` — [` RailFit `](#input-json-schema-type-railfit)
- ` anyOf 2 ` — ` null `

### Structure: ` rails `

- ` anyOf 1 ` — [` LoftRails `](#input-json-schema-type-loftrails)
- ` anyOf 2 ` — ` null `

### Structure: ` sections `

- ` Array item ` — ` object ` \| ` object `
    - ` anyOf 1 ` — ` object `
        - ` curves ` — ` string ` \| ` array ` of (` string `) \| ` null `
            - ` anyOf 1 ` — ` string `
            - ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 1000 `
                - Further nesting: see exact JSON Schema.
            - ` anyOf 3 ` — ` null `
        - ` profiles ` — [` Profiles `](#input-json-schema-type-profiles)
        - ` sketch ` — [` SketchRef `](#input-json-schema-type-sketchref) (required in this object)
    - ` anyOf 2 ` — ` object `
        - ` body ` — ` string ` (required in this object)
        - ` edges ` — ` array ` of ([` Point3 `](#input-json-schema-type-point3)) (required in this object): minItems: ` 1 `; maxItems: ` 10000 `
            - ` Array item ` — [` Point3 `](#input-json-schema-type-point3)

### Referenced types

#### Input JSON Schema type LoftRails

` array ` of (` object `)

Guide rails (the command checks how many a loft takes), each \{"sketch": the sketch its curves are in, "curves": its curve ids in order, 1 to 1000 (one id may be given as text)\}. A piece of the rail drawn in another sketch is given as \{"sketch": \<sketch\>, "curve": \<id\>\}; the pieces must meet end to end. Sketch sections only, both ends g0. minItems: ` 1 `

- ` Array item ` — ` object `
    - ` curves ` — ` string ` \| ` array ` of (` string ` \| ` object `) (required in this object)
        - ` anyOf 1 ` — ` string `
        - ` anyOf 2 ` — ` array ` of (` string ` \| ` object `): minItems: ` 1 `; maxItems: ` 1000 `
            - ` Array item ` — ` string ` \| ` object `
                - Further nesting: see exact JSON Schema.
    - ` sketch ` — [` SketchRef `](#input-json-schema-type-sketchref) (required in this object)

#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type Profiles

` string ` \| ` integer ` \| ` array ` of (` integer `) \| ` array ` of (` object `) \| ` array ` of (` array ` of (` string `) \| ` object ` \| ` object `) \| ` array ` of (` integer ` \| ` object ` \| ` array ` of (` string `) \| ` object ` \| ` object `) \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

Which sketch profiles to use: "all" (the default, any case), an index, or a list of indices, of \{"point": \[x, y\]\} inside a profile, or of curve selections (a list of curve ids, \{"curves": \[ids\]\} or \{"loops": \[...\]\}), or a list mixing those picks, read with the feature's sketch. Picks by index or point are stored by the curves around the profile.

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
- ` anyOf 7 ` — ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `: Internal selections written by the app.
    - ` anyOf 1 ` — ` object `
        - ` type ` — ` enum ` (required in this object): enum: ` ["whole_boundaries"] `
    - ` anyOf 2 ` — ` object `
        - ` links ` — ` array ` of (` string `) (required in this object): minItems: ` 1 `; maxItems: ` 128 `
            - ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 512 `
        - ` type ` — ` enum ` (required in this object): enum: ` ["text_regions"] `
    - ` anyOf 3 ` — ` object `
        - ` links ` — ` array ` of (` string `) (required in this object): minItems: ` 1 `; maxItems: ` 128 `
            - ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 512 `
        - ` type ` — ` enum ` (required in this object): enum: ` ["linked_faces"] `
    - ` anyOf 4 ` — ` object `
        - ` loops ` — ` array ` of (` array ` of (` object `)) (required in this object): minItems: ` 1 `; maxItems: ` 128 `
            - ` Array item ` — ` array ` of (` object `): minItems: ` 1 `; maxItems: ` 512 `
                - Further nesting: see exact JSON Schema.
        - ` type ` — ` enum ` (required in this object): enum: ` ["sided_curves"] `
    - ` anyOf 5 ` — ` object `
        - ` offset_boundaries ` — ` array ` of (` string `) (required in this object): minItems: ` 1 `; maxItems: ` 128 `
            - ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 512 `
    - ` anyOf 6 ` — ` object `
        - ` associations ` — ` array ` of (` string `) (required in this object): minItems: ` 1 `; maxItems: ` 128 `
            - ` Array item ` — ` string `: minLength: ` 1 `; maxLength: ` 512 `
        - ` type ` — ` enum ` (required in this object): enum: ` ["offset_boundaries"] `

#### Input JSON Schema type RailFit

` string `

How guide rails reshape the profile: scale (the default) grows and shrinks it evenly with the distance from the path to the rail (between the rails); stretch only across to the rail (between the rails). Matching ignores case. enum: ` ["scale", "stretch"] `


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
    "LoftRails": {
      "description": "Guide rails (the command checks how many a loft takes), each {\"sketch\": the sketch its curves are in, \"curves\": its curve ids in order, 1 to 1000 (one id may be given as text)}. A piece of the rail drawn in another sketch is given as {\"sketch\": <sketch>, \"curve\": <id>}; the pieces must meet end to end. Sketch sections only, both ends g0.",
      "items": {
        "additionalProperties": false,
        "properties": {
          "curves": {
            "anyOf": [
              {
                "type": "string"
              },
              {
                "items": {
                  "anyOf": [
                    {
                      "type": "string"
                    },
                    {
                      "properties": {
                        "curve": {
                          "type": "string"
                        },
                        "sketch": {
                          "description": "The sketch the curve is in.",
                          "type": [
                            "number",
                            "string"
                          ]
                        }
                      },
                      "required": [
                        "sketch",
                        "curve"
                      ],
                      "type": "object"
                    }
                  ]
                },
                "maxItems": 1000,
                "minItems": 1,
                "type": "array"
              }
            ]
          },
          "sketch": {
            "$ref": "#/$defs/SketchRef"
          }
        },
        "required": [
          "sketch",
          "curves"
        ],
        "type": "object"
      },
      "minItems": 1,
      "type": "array"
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
                  "maxItems": 128,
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
                      "whole_boundaries"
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
      "description": "Which sketch profiles to use: \"all\" (the default, any case), an index, or a list of indices, of {\"point\": [x, y]} inside a profile, or of curve selections (a list of curve ids, {\"curves\": [ids]} or {\"loops\": [...]}), or a list mixing those picks, read with the feature's sketch. Picks by index or point are stored by the curves around the profile."
    },
    "RailFit": {
      "description": "How guide rails reshape the profile: scale (the default) grows and shrinks it evenly with the distance from the path to the rail (between the rails); stretch only across to the rail (between the rails). Matching ignores case.",
      "enum": [
        "scale",
        "stretch"
      ],
      "type": "string"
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
  "description": "A surface body through sections in order, ruled between two and smooth through three or more,\nwith no caps. One undo step.",
  "properties": {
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
    "connectors": {
      "description": "Points the walls join (at most 64): each connector one point on every section, in the sections' order. The vertices between two connectors pair as the loft pairs them without connectors. Planar sketch sections, both ends g0.",
      "items": {
        "items": {
          "additionalProperties": false,
          "properties": {
            "at": {
              "description": "The fraction of the curve's own parameter in its drawn direction, 0 at its start and 1 at its end.",
              "maximum": 1,
              "minimum": 0,
              "type": "number"
            },
            "curve": {
              "description": "The id of a curve of the section's sketch.",
              "maxLength": 256,
              "minLength": 1,
              "type": "string"
            }
          },
          "required": [
            "curve",
            "at"
          ],
          "type": "object"
        },
        "maxItems": 50,
        "minItems": 2,
        "type": "array"
      },
      "maxItems": 64,
      "type": [
        "array",
        "null"
      ]
    },
    "continuity": {
      "description": "How much of the surface at the first and at the last section the loft repeats: g0 (the default), g1 the tangent plane, g2 also the curvature, g3 also how that curvature changes.",
      "items": {
        "pattern": "^\\s*[gG][0-3]\\s*$",
        "type": "string"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "crown": {
      "description": "How full each end leaves, -0.9 flattest to 3 fullest. Default: 0 at both.",
      "items": {
        "maximum": 3.0,
        "minimum": -0.9,
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": [
        "array",
        "null"
      ]
    },
    "faced": {
      "default": null,
      "description": "Through planar sketch sections, the walls face out of the region closed sections bound,\nas `solid.loft`'s faces do, and along an open section's direction crossed with its sketch\nnormal, as `surface.extrude`'s. Default: true. False keeps each wall along its skinned\nsurface's normal, as surface lofts saved before it build.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "leave": {
      "description": "How the loft leaves its first section and arrives at its last: two entries, each null (as without it) or {angle, strength}. Planar sketch sections, both ends g0, no rails.",
      "items": {
        "anyOf": [
          {
            "type": "null"
          },
          {
            "additionalProperties": false,
            "properties": {
              "angle": {
                "description": "Degrees the direction the loft leaves the section in turns, positive outwards. Default 0.",
                "maximum": 85,
                "minimum": -85,
                "type": "number"
              },
              "strength": {
                "description": "How strongly the loft holds that direction against the loft without it, above 0 and below 3. Default 1.",
                "exclusiveMaximum": 3,
                "exclusiveMinimum": 0,
                "type": "number"
              }
            },
            "type": "object"
          }
        ]
      },
      "maxItems": 2,
      "minItems": 2,
      "type": [
        "array",
        "null"
      ]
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
    "rail_fit": {
      "anyOf": [
        {
          "$ref": "#/$defs/RailFit"
        },
        {
          "type": "null"
        }
      ],
      "description": "How the rails reshape the sections. Default: scale. Used only with `rails`. A side whose\nedge lies in one plane in every section (within 1e-9 of the loft's size) stays in that\nplane when one of one or two rails lies in it: the sections are sized along and across the\nplane instead of turned. With one rail `rail_fit` still decides both ways (scale: the\nrail's size both ways; stretch: each way its share of the stretch toward the rail); with\ntwo rails each way is sized by the rails and `rail_fit` only decides a way they do not set.\nWhere that sizing cannot keep every such plane and follow the rails, the sections turn\nas without the plane: a rail crossing a kept plane, two rails almost level (under 1/1000\nof their distance) along a way they move apart, or two kept planes almost parallel\n(within 1e-6 rad) that the rails size differently across and along (stretch)."
    },
    "rails": {
      "anyOf": [
        {
          "$ref": "#/$defs/LoftRails"
        },
        {
          "type": "null"
        }
      ]
    },
    "sampled_ends": {
      "default": null,
      "description": "Ends above g0 through planar sketch sections leave towards the next section's centre,\nsampled, as surface lofts saved before #20545 build them. Default: false, each such end\nsquare to its section's plane, meeting the straight extrusion of the section with the\ncontinuity asked, exactly, as `solid.loft`'s.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "sections": {
      "description": "The sections in order, 2 to 50, all open or all closed. Each is one chain: {\"sketch\", \"curves\"?, \"profiles\"?} (a profile without holes, or curves meeting end to end) or {\"body\", \"edges\"} (points on a chain of a body's edges; the face the chain bounds is the surface that end repeats).",
      "items": {
        "anyOf": [
          {
            "additionalProperties": false,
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
                    "maxItems": 1000,
                    "type": "array"
                  },
                  {
                    "type": "null"
                  }
                ]
              },
              "profiles": {
                "$ref": "#/$defs/Profiles"
              },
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
            "additionalProperties": false,
            "properties": {
              "body": {
                "type": "string"
              },
              "edges": {
                "items": {
                  "$ref": "#/$defs/Point3"
                },
                "maxItems": 10000,
                "minItems": 1,
                "type": "array"
              }
            },
            "required": [
              "body",
              "edges"
            ],
            "type": "object"
          }
        ]
      },
      "maxItems": 50,
      "minItems": 2,
      "type": "array"
    },
    "stays_surface": {
      "default": null,
      "description": "A result whose shells close stays a surface body, which Stitch makes a solid. Default:\ntrue. False makes a solid of it, as features saved before it keep.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "sections"
  ],
  "title": "SurfaceLoftParams",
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
| ` ms ` | ` number \| null ` | Yes | How long the feature took to evaluate, in milliseconds. | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` removed_bodies ` | ` array ` of (` string `) | Yes | Bodies that are gone. |  |
| ` warning ` | ` string \| null ` | Yes | A warning from the evaluation (a Boolean that needed a retry, a reference found again elsewhere), or \`null\`. |  |
| ` component ` | ` integer \| null ` | No | The component a feature made with \`operation: new\_component\`. Left out otherwise. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | An informational message: a hole's start moved to the first face, or a cut or intersect split a body into pieces (each with its volume; the first keeps the body's name, #29302). |  |
| ` notice ` | [` FeatureNotice `](#output-json-schema-type-featurenotice) \| ` null ` | No | A join that split pieces into bodies of their own because they touch the others only along an edge or at a point (its \`touching: separate\`): what to tell the user, and the edit that makes them one body instead. Left out otherwise, also when the join kept pieces that touch nothing in one body. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` changed_bodies `

- ` Array item ` — ` string `

### Structure: ` created_bodies `

- ` Array item ` — ` string `

### Structure: ` notice `

- ` anyOf 1 ` — [` FeatureNotice `](#output-json-schema-type-featurenotice)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` removed_bodies `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type FeatureNotice

` object `

Something a feature's result tells the user without stopping them, with an action to take.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` action ` | [` NoticeAction `](#output-json-schema-type-noticeaction) | Yes | The command that changes the feature as the notice offers. |  |
| ` contact ` | ` string ` | Yes | How the bodies split off touched the others: \`along\_edge\`, \`at\_point\` or \`touching\` (along a line or at a point their boundaries don't hold). |  |
| ` message ` | ` string ` | Yes | The text to show. |  |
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


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FeatureNotice": {
      "description": "Something a feature's result tells the user without stopping them, with an action to take.",
      "properties": {
        "action": {
          "$ref": "#/$defs/NoticeAction",
          "description": "The command that changes the feature as the notice offers."
        },
        "contact": {
          "description": "How the bodies split off touched the others: `along_edge`, `at_point` or `touching` (along\na line or at a point their boundaries don't hold).",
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
      "description": "How long the feature took to evaluate, in milliseconds.",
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
    "removed_bodies": {
      "description": "Bodies that are gone.",
      "items": {
        "type": "string"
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
sections: [{sketch, curves?: [curve ids], profiles?} | {body, edges: [[x,y,z]]}] (2…50 in order; each one chain: a profile without holes, or curves meeting end to end, planar or of a 3D sketch; all open or all closed (all open with a 3D sketch curve); a body edge chain takes the face the chain bounds as the surface the end repeats); continuity?: [g0|g1|g2|g3, g0|g1|g2|g3] (each end, default g0: how much of the surface at the first and last section the loft repeats — the tangent plane, the curvature, or how that curvature changes); crown?: [number, number] (default 0: how full each end leaves, -0.9 flattest to 3 fullest); rails?, rail_fit? (as solid.loft; sketch sections, both ends g0); connectors?, leave? (as solid.loft; planar sketch sections, both ends g0; on open sections each connector also splits the sections into strips that pair); faced?: bool (default true: through planar sketch sections, the walls face out of the region closed sections bound, as solid.loft's faces do, and an open section's direction crossed with its sketch normal, as surface.extrude's; false: each wall along its skinned surface's normal, as surface lofts saved before it keep); sampled_ends?: bool (default false: ends above g0 through planar sketch sections leave square to their sections' planes, meeting the straight extrusion of the section with the continuity asked, exactly, as solid.loft's; true: towards the next section's centre, sampled, as surface lofts saved before it keep); name?, body_name? (a surface body: ruled between two sections, smooth through three or more; no caps); stays_surface?: bool (default true: a result whose shells close stays a surface body, which Stitch makes a solid; false: it becomes a solid, as features saved before it keep)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_loft",
  "id": "surface.loft",
  "label": "Surface Loft",
  "panel": "CREATE",
  "params": "sections: [{sketch, curves?: [curve ids], profiles?} | {body, edges: [[x,y,z]]}] (2…50 in order; each one chain: a profile without holes, or curves meeting end to end, planar or of a 3D sketch; all open or all closed (all open with a 3D sketch curve); a body edge chain takes the face the chain bounds as the surface the end repeats); continuity?: [g0|g1|g2|g3, g0|g1|g2|g3] (each end, default g0: how much of the surface at the first and last section the loft repeats — the tangent plane, the curvature, or how that curvature changes); crown?: [number, number] (default 0: how full each end leaves, -0.9 flattest to 3 fullest); rails?, rail_fit? (as solid.loft; sketch sections, both ends g0); connectors?, leave? (as solid.loft; planar sketch sections, both ends g0; on open sections each connector also splits the sections into strips that pair); faced?: bool (default true: through planar sketch sections, the walls face out of the region closed sections bound, as solid.loft's faces do, and an open section's direction crossed with its sketch normal, as surface.extrude's; false: each wall along its skinned surface's normal, as surface lofts saved before it keep); sampled_ends?: bool (default false: ends above g0 through planar sketch sections leave square to their sections' planes, meeting the straight extrusion of the section with the continuity asked, exactly, as solid.loft's; true: towards the next section's centre, sampled, as surface lofts saved before it keep); name?, body_name? (a surface body: ruled between two sections, smooth through three or more; no caps); stays_surface?: bool (default true: a result whose shells close stays a surface body, which Stitch makes a solid; false: it becomes a solid, as features saved before it keep)",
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
| 0.61.0 (current) | metadata changed | input: modified, output: modified |
| [0.57.0](../../0.57.0/commands/surface.loft.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/surface.loft.md) | metadata changed | input: modified, output: modified |
| [0.54.1](../../0.54.1/commands/surface.loft.md) | unchanged | input: modified |
| [0.53.0](../../0.53.0/commands/surface.loft.md) | unchanged | input: modified |
| [0.52.0](../../0.52.0/commands/surface.loft.md) | metadata changed | input: modified |
| [0.50.0](../../0.50.0/commands/surface.loft.md) | metadata changed | input: modified |
| [0.49.0](../../0.49.0/commands/surface.loft.md) | metadata changed | input: modified |
| [0.48.1](../../0.48.1/commands/surface.loft.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/surface.loft.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/surface.loft.md) | metadata changed | unchanged |
| [0.42.0](../../0.42.0/commands/surface.loft.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
