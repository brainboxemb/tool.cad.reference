{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "surface.loft",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/surface.loft.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/surface.loft.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/surface.loft.json)

## Input JSON Schema

A surface body through sections in order, ruled between two and smooth through three or more, with no caps. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sections ` | ` array ` of (` object ` \| ` object `) | Yes | The sections in order, 2 to 50, all open or all closed. Each is one chain: \{"sketch", "curves"?, "profiles"?\} (a profile without holes, or curves meeting end to end; a planar sketch's open curves are taken only where \`curves\` lists them) or \{"body", "edges"\} (points on a chain of a body's edges; the face the chain bounds is the surface that end repeats). | minItems: ` 2 `; maxItems: ` 50 ` |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` centerline ` | ` object \| null ` | No | The walls follow this chain between closed planar sketch sections, as \`solid.loft\`'s centerline: the walls of that solid loft without its two ends. Omit for rails, open or 3D sections, body edges, connectors, \`keep\_between\` or ends above g0. |  |
| ` connectors ` | ` array \| null ` | No | Points the walls join (at most 64): each connector one point on every section, in the sections' order. The vertices between two connectors pair as the loft pairs them without connectors. Planar sketch sections, both ends g0; a surface loft without rails also takes them on open sections drawn in 3D sketches (not yet on closed ones, or on a body's edges). | maxItems: ` 64 ` |
| ` continuity ` | ` array ` of (` string `) | No | How much of the surface at the first and at the last section the loft repeats: g0 (the default), g1 the tangent plane, g2 also the curvature, g3 also how that curvature changes. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` crown ` | ` array \| null ` | No | How full each end leaves, -0.9 flattest to 3 fullest. Default: 0 at both. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` faced ` | ` boolean \| null ` | No | Through planar sketch sections, the walls face out of the region closed sections bound, as \`solid.loft\`'s faces do, and along an open section's direction crossed with its sketch normal, as \`surface.extrude\`'s. Default: true. False keeps each wall along its skinned surface's normal, as surface lofts saved before it build. | default: ` null ` |
| ` keep_between ` | ` array \| null ` | No | Two section indices, counted from 0 in \`sections\` order, the first before the second: the loft still runs through every section, shaped by all of them, but keeps only its part between these two, each wall cut back exactly to where they lie on it. Refused where the sections are blended through sampled points, and with a centerline. Default: the whole loft. | default: ` null `; minItems: ` 2 `; maxItems: ` 2 ` |
| ` leave ` | ` array \| null ` | No | How the loft leaves its first section and arrives at its last: two entries, each null (as without it) or \{angle, strength\}. Planar sketch sections, both ends g0, no rails. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` omit_construction ` | ` boolean \| null ` | No | Default true: a construction curve is not part of a section. False lofts one, as surface lofts saved before it keep. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` rail_fit ` | [` RailFit `](#input-json-schema-type-railfit) \| ` null ` | No | How the rails reshape the sections. Default: scale. Used only with \`rails\`. A side whose edge lies in one plane in every section (within 1e-9 of the loft's size) stays in that plane when one of one or two rails lies in it: the sections are sized along and across the plane instead of turned. With one rail \`rail\_fit\` still decides both ways (scale: the rail's size both ways; stretch: each way its share of the stretch toward the rail); with two rails each way is sized by the rails and \`rail\_fit\` only decides a way they do not set. Where that sizing cannot keep every such plane and follow the rails, the sections turn as without the plane: a rail crossing a kept plane, two rails almost level (under 1/1000 of their distance) along a way they move apart, two kept planes almost parallel (within 1e-6 rad) or crossing at under about 1e-3 rad (for a section the rails grow k times, under about 1e-3 times the square root of k) that the rails size differently across and along them, or a section whose sizing would round past 1e-9 of the loft's size (the loft within about 1e-6 rad of square to a kept plane; one rail running ahead of the other, along the line the kept planes run along, by more than about a million times the distance between the section's two guided points across that line; rails that grow the section about a million times or more). |  |
| ` rails ` | [` LoftRails `](#input-json-schema-type-loftrails) \| ` null ` | No | Rails apply to sketch sections only, with g0 at both ends. |  |
| ` sampled_ends ` | ` boolean \| null ` | No | Ends above g0 through planar sketch sections leave towards the next section's centre, sampled, as surface lofts saved before #20545 build them. Default: false, each such end square to its section's plane, meeting the straight extrusion of the section with the continuity asked, exactly, as \`solid.loft\`'s. | default: ` null ` |
| ` sampled_sections ` | ` boolean \| null ` | No | Open sections drawn in a 3D sketch, with both ends g0 and no guide rails, are blended through points sampled along each section, which rounds their corners, as surface lofts saved before #32055 build them. Default: false, the loft runs through the sections' own curves, exactly, as it does with guide rails; where it cannot (a section of more than 4096 pieces, or a strip with no area) it is blended, with a warning saying why. Where every section is a sketch's, closed ones are always lofted exactly, whatever this says, and so is a loft with \`connectors\`. A loft with a body's edges is always blended through sampled points, open or closed, and may round its sections' corners. | default: ` null ` |
| ` stays_surface ` | ` boolean \| null ` | No | A result whose shells close stays a surface body, which Stitch makes a solid. Default: true. False makes a solid of it, as features saved before it keep. | default: ` null ` |


### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` centerline `

- ` curves ` — ` string ` \| ` array ` of (` string `) (required in this object)
    - ` anyOf 1 ` — ` string `
    - ` anyOf 2 ` — ` array ` of (` string `): minItems: ` 1 `; maxItems: ` 1000 `
        - ` Array item ` — ` string `
- ` sketch ` — [` SketchRef `](#input-json-schema-type-sketchref) (required in this object)

### Structure: ` connectors `

- ` Array item ` — ` array ` of (` object `): minItems: ` 2 `; maxItems: ` 50 `
    - ` Array item ` — ` object `
        - ` at ` — ` number ` (required in this object): The fraction of the curve's own parameter in its drawn direction, 0 at its start and 1 at its end. minimum: ` 0 `; maximum: ` 1 `
        - ` curve ` — ` string ` (required in this object): The id of a curve of the section's sketch. minLength: ` 1 `; maxLength: ` 256 `

### Structure: ` continuity `

- ` Array item ` — ` string `: pattern: ` "^\\s*[gG][0-3]\\s*$" `

### Structure: ` crown `

- ` Array item ` — ` number `: minimum: ` -0.9 `; maximum: ` 3.0 `

### Structure: ` keep_between `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` leave `

- ` Array item ` — ` null ` \| ` object `
    - ` anyOf 1 ` — ` null `
    - ` anyOf 2 ` — ` object `
        - ` angle ` — ` number \| null `: Degrees the direction the loft leaves the section in turns, positive outwards. Default 0. minimum: ` -85 `; maximum: ` 85 `
        - ` strength ` — ` number \| null `: How strongly the loft holds that direction against the loft without it, above 0 and below 3. Default 1. exclusiveMinimum: ` 0 `; exclusiveMaximum: ` 3 `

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

Guide rails (the command checks how many a loft takes), each \{"sketch": the sketch its curves are in, "curves": its curve ids in order, 1 to 1000 (one id may be given as text)\}. A piece of the rail drawn in another sketch is given as \{"sketch": \<sketch\>, "curve": \<id\>\}; the pieces must meet end to end. Both ends g0. minItems: ` 1 `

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
      "description": "Guide rails (the command checks how many a loft takes), each {\"sketch\": the sketch its curves are in, \"curves\": its curve ids in order, 1 to 1000 (one id may be given as text)}. A piece of the rail drawn in another sketch is given as {\"sketch\": <sketch>, \"curve\": <id>}; the pieces must meet end to end. Both ends g0.",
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
                      "additionalProperties": false,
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
    "centerline": {
      "additionalProperties": false,
      "description": "The walls follow this chain between closed planar sketch sections, as `solid.loft`'s\ncenterline: the walls of that solid loft without its two ends. Omit for rails, open or 3D\nsections, body edges, connectors, `keep_between` or ends above g0.",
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
      "type": [
        "object",
        "null"
      ]
    },
    "connectors": {
      "description": "Points the walls join (at most 64): each connector one point on every section, in the sections' order. The vertices between two connectors pair as the loft pairs them without connectors. Planar sketch sections, both ends g0; a surface loft without rails also takes them on open sections drawn in 3D sketches (not yet on closed ones, or on a body's edges).",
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
    "keep_between": {
      "default": null,
      "description": "Two section indices, counted from 0 in `sections` order, the first before the second:\nthe loft still runs through every section, shaped by all of them, but keeps only its\npart between these two, each wall cut back exactly to where they lie on it. Refused\nwhere the sections are blended through sampled points, and with a centerline. Default: the\nwhole loft.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": [
        "array",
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
                "type": [
                  "number",
                  "null"
                ]
              },
              "strength": {
                "description": "How strongly the loft holds that direction against the loft without it, above 0 and below 3. Default 1.",
                "exclusiveMaximum": 3,
                "exclusiveMinimum": 0,
                "type": [
                  "number",
                  "null"
                ]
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
    "omit_construction": {
      "default": null,
      "description": "Default true: a construction curve is not part of a section. False lofts one, as surface\nlofts saved before it keep.",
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
    "rail_fit": {
      "anyOf": [
        {
          "$ref": "#/$defs/RailFit"
        },
        {
          "type": "null"
        }
      ],
      "description": "How the rails reshape the sections. Default: scale. Used only with `rails`. A side whose\nedge lies in one plane in every section (within 1e-9 of the loft's size) stays in that\nplane when one of one or two rails lies in it: the sections are sized along and across the\nplane instead of turned. With one rail `rail_fit` still decides both ways (scale: the\nrail's size both ways; stretch: each way its share of the stretch toward the rail); with\ntwo rails each way is sized by the rails and `rail_fit` only decides a way they do not set.\nWhere that sizing cannot keep every such plane and follow the rails, the sections turn\nas without the plane: a rail crossing a kept plane, two rails almost level (under 1/1000\nof their distance) along a way they move apart, two kept planes almost parallel\n(within 1e-6 rad) or crossing at under about 1e-3 rad (for a section the rails grow k\ntimes, under about 1e-3 times the square root of k) that the rails size differently\nacross and along them, or a section whose sizing would round past 1e-9 of the loft's\nsize (the loft within about 1e-6 rad of square to a kept plane; one rail running ahead\nof the other, along the line the kept planes run along, by more than about a million\ntimes the distance between the section's two guided points across that line; rails\nthat grow the section about a million times or more)."
    },
    "rails": {
      "anyOf": [
        {
          "$ref": "#/$defs/LoftRails"
        },
        {
          "type": "null"
        }
      ],
      "description": "Rails apply to sketch sections only, with g0 at both ends."
    },
    "sampled_ends": {
      "default": null,
      "description": "Ends above g0 through planar sketch sections leave towards the next section's centre,\nsampled, as surface lofts saved before #20545 build them. Default: false, each such end\nsquare to its section's plane, meeting the straight extrusion of the section with the\ncontinuity asked, exactly, as `solid.loft`'s.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "sampled_sections": {
      "default": null,
      "description": "Open sections drawn in a 3D sketch, with both ends g0 and no guide rails, are blended\nthrough points sampled along each section, which rounds their corners, as surface lofts\nsaved before #32055 build them. Default: false, the loft runs through the sections' own\ncurves, exactly, as it does with guide rails; where it cannot (a section of more than 4096\npieces, or a strip with no area) it is blended, with a warning saying why. Where every\nsection is a sketch's, closed ones are always lofted exactly, whatever this says, and so is\na loft with `connectors`. A loft with a body's edges is always blended through sampled\npoints, open or closed, and may round its sections' corners.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "sections": {
      "description": "The sections in order, 2 to 50, all open or all closed. Each is one chain: {\"sketch\", \"curves\"?, \"profiles\"?} (a profile without holes, or curves meeting end to end; a planar sketch's open curves are taken only where `curves` lists them) or {\"body\", \"edges\"} (points on a chain of a body's edges; the face the chain bounds is the surface that end repeats).",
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
sections: [{sketch, curves?: [curve ids], profiles?} | {body, edges: [[x,y,z]]}] (2…50 in order; each one chain: a profile without holes, or curves meeting end to end, planar or of a 3D sketch; a planar sketch's open curves are taken only where `curves` lists them, its closed profile by default; all open or all closed (closed ones with a 3D sketch curve: no rails, and both ends g0 unless a section is a body's edges; sketches' closed ones all in one plane, each inside the next or outside it, make the flat ring between them: both ends g0, no rails, no leave); a body edge chain takes the face the chain bounds as the surface the end repeats); continuity?: [g0|g1|g2|g3, g0|g1|g2|g3] (each end, default g0: how much of the surface at the first and last section the loft repeats — the tangent plane, the curvature, or how that curvature changes); crown?: [number, number] (default 0: how full each end leaves, -0.9 flattest to 3 fullest); rails?, rail_fit? (as solid.loft; sketch sections, both ends g0); centerline?: {sketch, curves: [ids in order]} (as solid.loft; closed sections of planar sketches, both ends g0, not with rails, connectors or leave); connectors? (as solid.loft; sketch sections, both ends g0: planar ones, and open ones drawn in 3D sketches, those without rails; closed sections with a 3D sketch curve take none yet; on open sections each connector also splits the sections into strips that pair), leave? (as solid.loft; planar sketch sections only, both ends g0); faced?: bool (default true: through sketch sections, the walls face out of the region closed sections bound, as solid.loft's faces do, and an open section's direction crossed with its sketch normal, as surface.extrude's; false: each wall along its skinned surface's normal, as surface lofts saved before it keep); omit_construction?: bool (default true: a construction curve is not part of a section, alone or with other curves, and a section of only those says why nothing was built; false: construction curves are lofted, as surface lofts saved before this keep); sampled_ends?: bool (default false: ends above g0 through planar sketch sections leave square to their sections' planes, meeting the straight extrusion of the section with the continuity asked, exactly, as solid.loft's; true: towards the next section's centre, sampled, as surface lofts saved before it keep); sampled_sections?: bool (default false: sections drawn in a 3D sketch, both ends g0, are lofted through their own curves exactly, with or without rails, an open loft without rails that the exact loft cannot build (past its size limits, a strip of no area, any other refusal) blended with a warning saying why; true, open sections without rails: blended through points sampled along each section, which rounds their corners, as surface lofts saved before it keep; where every section is a sketch's, closed sections are always exact, and so is a loft with connectors, which is never blended; a loft with a body's edges, open or closed, is always blended through points sampled along each section, whatever this says, and may round their corners); stays_surface?: bool (default true: a result whose shells close stays a surface body, which Stitch makes a solid; false: it becomes a solid, as features saved before it keep); keep_between?: [first, last] (two section indices counted from 0 in `sections` order, first before last: the loft still runs through every section, shaped by all of them, but keeps only its part between those two, each wall cut back exactly to where they lie on it; not where the sections are blended through sampled points or follow a centerline). A surface body: ruled between two sections, smooth through three or more; no caps; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_loft",
  "id": "surface.loft",
  "label": "Surface Loft",
  "panel": "CREATE",
  "params": "sections: [{sketch, curves?: [curve ids], profiles?} | {body, edges: [[x,y,z]]}] (2…50 in order; each one chain: a profile without holes, or curves meeting end to end, planar or of a 3D sketch; a planar sketch's open curves are taken only where `curves` lists them, its closed profile by default; all open or all closed (closed ones with a 3D sketch curve: no rails, and both ends g0 unless a section is a body's edges; sketches' closed ones all in one plane, each inside the next or outside it, make the flat ring between them: both ends g0, no rails, no leave); a body edge chain takes the face the chain bounds as the surface the end repeats); continuity?: [g0|g1|g2|g3, g0|g1|g2|g3] (each end, default g0: how much of the surface at the first and last section the loft repeats — the tangent plane, the curvature, or how that curvature changes); crown?: [number, number] (default 0: how full each end leaves, -0.9 flattest to 3 fullest); rails?, rail_fit? (as solid.loft; sketch sections, both ends g0); centerline?: {sketch, curves: [ids in order]} (as solid.loft; closed sections of planar sketches, both ends g0, not with rails, connectors or leave); connectors? (as solid.loft; sketch sections, both ends g0: planar ones, and open ones drawn in 3D sketches, those without rails; closed sections with a 3D sketch curve take none yet; on open sections each connector also splits the sections into strips that pair), leave? (as solid.loft; planar sketch sections only, both ends g0); faced?: bool (default true: through sketch sections, the walls face out of the region closed sections bound, as solid.loft's faces do, and an open section's direction crossed with its sketch normal, as surface.extrude's; false: each wall along its skinned surface's normal, as surface lofts saved before it keep); omit_construction?: bool (default true: a construction curve is not part of a section, alone or with other curves, and a section of only those says why nothing was built; false: construction curves are lofted, as surface lofts saved before this keep); sampled_ends?: bool (default false: ends above g0 through planar sketch sections leave square to their sections' planes, meeting the straight extrusion of the section with the continuity asked, exactly, as solid.loft's; true: towards the next section's centre, sampled, as surface lofts saved before it keep); sampled_sections?: bool (default false: sections drawn in a 3D sketch, both ends g0, are lofted through their own curves exactly, with or without rails, an open loft without rails that the exact loft cannot build (past its size limits, a strip of no area, any other refusal) blended with a warning saying why; true, open sections without rails: blended through points sampled along each section, which rounds their corners, as surface lofts saved before it keep; where every section is a sketch's, closed sections are always exact, and so is a loft with connectors, which is never blended; a loft with a body's edges, open or closed, is always blended through points sampled along each section, whatever this says, and may round their corners); stays_surface?: bool (default true: a result whose shells close stays a surface body, which Stitch makes a solid; false: it becomes a solid, as features saved before it keep); keep_between?: [first, last] (two section indices counted from 0 in `sections` order, first before last: the loft still runs through every section, shaped by all of them, but keeps only its part between those two, each wall cut back exactly to where they lie on it; not where the sections are blended through sampled points or follow a centerline). A surface body: ruled between two sections, smooth through three or more; no caps; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": false,
      "label": "Loft",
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
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | metadata changed | unchanged |
| 0.75.0 | metadata changed | input: modified |
| 0.74.0 | metadata changed | input: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | metadata changed | input: modified, output: modified |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | metadata changed | input: modified, output: modified |
| 0.54.1 | unchanged | input: modified |
| 0.53.0 | unchanged | input: modified |
| 0.52.0 | metadata changed | input: modified |
| 0.50.0 | metadata changed | input: modified |
| 0.49.0 | metadata changed | input: modified |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | metadata changed | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
