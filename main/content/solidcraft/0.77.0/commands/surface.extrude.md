{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "surface.extrude",
  "type": "reference",
  "url": "/solidcraft/0.77.0/commands/surface.extrude.html"
}

[Registry JSON](../../../../solidcraft/0.77.0/commands/surface.extrude.json) · [Exact engine.describe JSON](../../../../solidcraft/0.77.0/describe/surface.extrude.json)

## Input JSON Schema

Extrude a sketch's curves or profiles into a surface body: walls only, no caps. The extent keys \`solid.extrude\` has beyond these (\`through\_all\`, \`extent\`, \`taper2\` and \`from\`) are left out: a surface extrude refuses them as "not supported yet".

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` convention ` | [` ExtrudeConvention `](#input-json-schema-type-extrudeconvention) | No | How a symmetric distance is read. Default: total\_distance. |  |
| ` corner ` | [` DraftCorner `](#input-json-schema-type-draftcorner) | No | How the taper closes a sharp corner of the profile. |  |
| ` curves ` | [` NameList `](#input-json-schema-type-namelist) \| ` null ` | No | The curves to extrude, by id: open or closed chains of curves meeting end to end. |  |
| ` direction ` | [` Direction `](#input-json-schema-type-direction) \| ` null ` | No | Which way to extrude. Default: positive. |  |
| ` distance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | How far: the length one way; with \`direction: symmetric\`, the total (per side with \`convention: legacy\_per\_side\`); with \`distance2\`, the first side's length. Required unless \`to\` or \`to\_next\` is given. |  |
| ` distance2 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Two Sides: a second distance on the side \`direction\` leaves free. With \`direction: negative\` the first side goes against the normal and \`distance2\` along it. |  |
| ` exact_regions ` | ` boolean \| null ` | No | Each index or point pick is exactly the region it names. Without it, a pick on a drawn profile that reference geometry (a face's projected outline) cuts into regions takes the whole drawn profile. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` omit_construction ` | ` boolean \| null ` | No | Default true: a construction curve is not swept into a wall. False sweeps one, as surface extrudes saved before it keep. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` profiles ` | [` Profiles `](#input-json-schema-type-profiles) | No | The profiles whose boundaries to extrude, as \`solid.extrude\` picks them. Default: every profile when no \`curves\` are given; none when they are. |  |
| ` sketch ` | [` IdOrName `](#input-json-schema-type-idorname) | No | The sketch, by id or name. Default: the active sketch, else the last one. |  |
| ` start_offset ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Start this far from the sketch plane, along its normal. |  |
| ` taper ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | Draft angle of the walls, the profile being the section at the start (positive: outward, so the far end is larger; negative: inward). Closed profiles and closed loops of curves only; a profile's holes lean the other way, as on \`solid.extrude\`'s solid, whose side walls these are. One side only, and not with \`to\` or \`to\_next\`. |  |
| ` to ` | [` Point3 `](#input-json-schema-type-point3) | No | End at this face, vertex or point (To Object). A curved or slanted face trims the walls where they meet its surface. |  |
| ` to_next ` | ` boolean \| null ` | No | To Next: each wall runs on, one way as \`direction\` says, until it first meets a solid or surface body (its faces as they are). Takes no \`distance\`, \`distance2\`, \`to\` or \`to\_offset\`. | default: ` null ` |
| ` to_offset ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | How far past \`to\` to go: to a point or a flat face square to the extrusion only. |  |
| ` whole_curves ` | ` boolean \| null ` | No | Default true: each run of spans of one spline or ellipse is one wall, as solid.extrude's walls are. False: a wall per span, as surface extrudes saved before it keep. | default: ` null ` |


### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` curves `

- ` anyOf 1 ` — [` NameList `](#input-json-schema-type-namelist)
- ` anyOf 2 ` — ` null `

### Structure: ` direction `

- ` anyOf 1 ` — [` Direction `](#input-json-schema-type-direction)
- ` anyOf 2 ` — ` null `

### Structure: ` distance `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` distance2 `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` start_offset `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` taper `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` to_offset `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AngleExpr

` number ` \| ` string `

An angle: a number of degrees, or an expression such as "30 deg" or "a / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Direction

` string `

Which way to extrude: positive (the default), negative, or symmetric (the distance is the total thickness, split evenly around the start plane). one\_side is an alias of positive; reverse and flip of negative. Matching ignores case. enum: ` ["positive", "negative", "symmetric", "one_side", "reverse", "flip"] `


#### Input JSON Schema type DraftCorner

` string `

How a taper closes the gap its offset opens at a sharp corner of the profile. preserve\_curvature: each wall continues as itself (a line's plane, an arc's cone) until it meets its neighbour. tangent: each continues straight along its end tangent. round: an arc about the corner. Without it, a profile of lines and arcs preserves curvature and one with another curve at a corner takes tangent, and the feature's warning says so. enum: ` ["preserve_curvature", "tangent", "round"] `


#### Input JSON Schema type ExtrudeConvention

` string `

total\_distance (the default): a symmetric distance is the total thickness. legacy\_per\_side keeps older designs' per-side meaning. enum: ` ["total_distance", "legacy_per_side"] `


#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type NameList

` string ` \| ` array ` of (` string `)

A name, or a list of names (at most 10000).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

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
    "Direction": {
      "description": "Which way to extrude: positive (the default), negative, or symmetric (the distance is the total thickness, split evenly around the start plane). one_side is an alias of positive; reverse and flip of negative. Matching ignores case.",
      "enum": [
        "positive",
        "negative",
        "symmetric",
        "one_side",
        "reverse",
        "flip"
      ],
      "type": "string"
    },
    "DraftCorner": {
      "description": "How a taper closes the gap its offset opens at a sharp corner of the profile. preserve_curvature: each wall continues as itself (a line's plane, an arc's cone) until it meets its neighbour. tangent: each continues straight along its end tangent. round: an arc about the corner. Without it, a profile of lines and arcs preserves curvature and one with another curve at a corner takes tangent, and the feature's warning says so.",
      "enum": [
        "preserve_curvature",
        "tangent",
        "round"
      ],
      "type": "string"
    },
    "ExtrudeConvention": {
      "description": "total_distance (the default): a symmetric distance is the total thickness. legacy_per_side keeps older designs' per-side meaning.",
      "enum": [
        "total_distance",
        "legacy_per_side"
      ],
      "type": "string"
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
    "NameList": {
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
      "description": "A name, or a list of names (at most 10000)."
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
  "description": "Extrude a sketch's curves or profiles into a surface body: walls only, no caps.\n\nThe extent keys `solid.extrude` has beyond these (`through_all`, `extent`, `taper2` and\n`from`) are left out: a surface extrude refuses them as \"not supported yet\".",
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
    "convention": {
      "$ref": "#/$defs/ExtrudeConvention",
      "description": "How a symmetric distance is read. Default: total_distance."
    },
    "corner": {
      "$ref": "#/$defs/DraftCorner",
      "description": "How the taper closes a sharp corner of the profile."
    },
    "curves": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The curves to extrude, by id: open or closed chains of curves meeting end to end."
    },
    "direction": {
      "anyOf": [
        {
          "$ref": "#/$defs/Direction"
        },
        {
          "type": "null"
        }
      ],
      "description": "Which way to extrude. Default: positive."
    },
    "distance": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "How far: the length one way; with `direction: symmetric`, the total (per side with\n`convention: legacy_per_side`); with `distance2`, the first side's length. Required\nunless `to` or `to_next` is given."
    },
    "distance2": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Two Sides: a second distance on the side `direction` leaves free. With\n`direction: negative` the first side goes against the normal and `distance2` along it."
    },
    "exact_regions": {
      "default": null,
      "description": "Each index or point pick is exactly the region it names. Without it, a pick on a drawn\nprofile that reference geometry (a face's projected outline) cuts into regions takes the\nwhole drawn profile.",
      "type": [
        "boolean",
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
    "omit_construction": {
      "default": null,
      "description": "Default true: a construction curve is not swept into a wall. False sweeps one, as surface\nextrudes saved before it keep.",
      "type": [
        "boolean",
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
      "description": "The profiles whose boundaries to extrude, as `solid.extrude` picks them. Default: every\nprofile when no `curves` are given; none when they are."
    },
    "sketch": {
      "$ref": "#/$defs/IdOrName",
      "description": "The sketch, by id or name. Default: the active sketch, else the last one."
    },
    "start_offset": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Start this far from the sketch plane, along its normal."
    },
    "taper": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Draft angle of the walls, the profile being the section at the start (positive: outward,\nso the far end is larger; negative: inward). Closed profiles and closed loops of curves\nonly; a profile's holes lean the other way, as on `solid.extrude`'s solid, whose side walls\nthese are. One side only, and not with `to` or `to_next`."
    },
    "to": {
      "$ref": "#/$defs/Point3",
      "description": "End at this face, vertex or point (To Object). A curved or slanted face trims the walls\nwhere they meet its surface."
    },
    "to_next": {
      "default": null,
      "description": "To Next: each wall runs on, one way as `direction` says, until it first meets a solid or\nsurface body (its faces as they are). Takes no `distance`, `distance2`, `to` or\n`to_offset`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "to_offset": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "How far past `to` to go: to a point or a flat face square to the extrusion only."
    },
    "whole_curves": {
      "default": null,
      "description": "Default true: each run of spans of one spline or ellipse is one wall, as solid.extrude's\nwalls are. False: a wall per span, as surface extrudes saved before it keep.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "SurfaceExtrudeParams",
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
| ` component ` | ` integer \| null ` | No | The component a feature made with \`operation: new\_component\`. Left out otherwise. | minimum: ` 0 `; format: ` "uint64" ` |
| ` error ` | ` string \| null ` | No | Why the feature fails to build, when it was kept in its failed state (\`Session::set\_keep\_failed\_features\`, #34504). Left out otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | An informational message: a hole's start moved to the first face, or a cut or intersect split a body into pieces (each with its volume; the first keeps the body's name, #29302). |  |
| ` notice ` | [` FeatureNotice `](#output-json-schema-type-featurenotice) \| ` null ` | No | A join that split pieces into bodies of their own because they touch the others only along an edge or at a point (its \`touching: separate\`): what to tell the user, and the edit that makes them one body instead. Left out otherwise, also when the join kept pieces that touch nothing in one body. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` picks ` | ` array ` of ([` PickedEdge `](#output-json-schema-type-pickededge)) | No | A new fillet's or chamfer's edge picks, in the order given: the edge each one took and how far the pick was from it. A pick farther off than a five-hundredth of its body's size (at least 0.001 mm) is also named in \`warning\`. Left out by every other feature. |  |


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

### Structure: ` picks `

- ` Array item ` — [` PickedEdge `](#output-json-schema-type-pickededge)

### Structure: ` removed_bodies `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type FeatureNotice

` object `

Something a feature's result tells the user without stopping them, with an action to take.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` action ` | [` NoticeAction `](#output-json-schema-type-noticeaction) | Yes | The command that changes the feature as the notice offers. |  |
| ` contact ` | ` string ` | Yes | How the bodies split off touched the others: \`along\_edge\`, \`along\_line\`, \`at\_point\` or \`touching\` (along a line or at a point their boundaries don't hold). |  |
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
sketch?: id|name; curves?: [curve ids] (open or closed chains of curves meeting end to end) and/or profiles? (their boundaries; the default when no curves are given); distance: expr (unless `to` or `to_next`); to?: [x,y,z] (To Object: end at the face, vertex or point there; a curved or slanted face trims the walls where they meet its surface); to_offset?: expr (how far past `to`; a flat face square to the extrusion or a point only); to_next?: bool (To Next: each wall runs on, one way as `direction` says, until it first meets a solid or surface body, its faces as they are; a wall that meets none, or runs on past the side of a body covering only part of it, is refused); direction?: positive|negative|symmetric (symmetric: distance is the total, split evenly around the start plane, as solid.extrude); convention?: total_distance|legacy_per_side (as solid.extrude; default total_distance; legacy_per_side: the distance on each side, as older symmetric surface extrudes keep); distance2?: expr; start_offset?: expr; taper?: expr (angle the walls lean by, the profile being the section at the start; positive: outward, so the far end is larger; closed profiles and closed loops of curves only, a profile's holes leaning the other way, as on solid.extrude's solid, whose side walls these are; one side only, not with `to` or `to_next`); corner?: preserve_curvature|tangent|round (how the taper closes a sharp corner, as solid.extrude); whole_curves?: bool (default true: each run of spans of one spline or ellipse is one wall, as solid.extrude's walls are; false: a wall per span, as surface extrudes saved before it keep); omit_construction?: bool (default true: a construction curve is not swept into a wall, alone or with other curves, and a pick of only those says why nothing was built; false: construction curves are swept, as features saved before this keep). A surface body: walls only, no caps; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_extrude",
  "id": "surface.extrude",
  "label": "Surface Extrude",
  "panel": "CREATE",
  "params": "sketch?: id|name; curves?: [curve ids] (open or closed chains of curves meeting end to end) and/or profiles? (their boundaries; the default when no curves are given); distance: expr (unless `to` or `to_next`); to?: [x,y,z] (To Object: end at the face, vertex or point there; a curved or slanted face trims the walls where they meet its surface); to_offset?: expr (how far past `to`; a flat face square to the extrusion or a point only); to_next?: bool (To Next: each wall runs on, one way as `direction` says, until it first meets a solid or surface body, its faces as they are; a wall that meets none, or runs on past the side of a body covering only part of it, is refused); direction?: positive|negative|symmetric (symmetric: distance is the total, split evenly around the start plane, as solid.extrude); convention?: total_distance|legacy_per_side (as solid.extrude; default total_distance; legacy_per_side: the distance on each side, as older symmetric surface extrudes keep); distance2?: expr; start_offset?: expr; taper?: expr (angle the walls lean by, the profile being the section at the start; positive: outward, so the far end is larger; closed profiles and closed loops of curves only, a profile's holes leaning the other way, as on solid.extrude's solid, whose side walls these are; one side only, not with `to` or `to_next`); corner?: preserve_curvature|tangent|round (how the taper closes a sharp corner, as solid.extrude); whole_curves?: bool (default true: each run of spans of one spline or ellipse is one wall, as solid.extrude's walls are; false: a wall per span, as surface extrudes saved before it keep); omit_construction?: bool (default true: a construction curve is not swept into a wall, alone or with other curves, and a pick of only those says why nothing was built; false: construction curves are swept, as features saved before this keep). A surface body: walls only, no caps; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": false,
      "label": "Extrude",
      "tab": "Surface"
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
| 0.77.0 (current) | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | metadata changed | input: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | metadata changed | input: modified, output: modified |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | unchanged | output: modified |
| 0.54.1 | unchanged | input: modified |
| 0.53.0 | unchanged | input: modified |
| 0.52.0 | metadata changed | input: modified |
| 0.50.0 | metadata changed | input: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | input: introduced, output: introduced |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
