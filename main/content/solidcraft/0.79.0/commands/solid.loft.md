{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "solid.loft",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/solid.loft.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/solid.loft.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/solid.loft.json)

## Input JSON Schema

Build a solid through sketch profiles or planar faces in order. A sketch point can close an end. The solid can be a new body or can join, cut or intersect existing bodies.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sections ` | ` array ` of (` object ` \| ` object ` \| ` object ` \| ` object `) | Yes | Two to fifty sections in order. Match their hole counts. A sketch point closes an end to a tip and requires sections without holes. | minItems: ` 2 `; maxItems: ` 50 ` |
| ` all_bodies_touched ` | ` boolean ` | No | With no targets, use every body the loft touches at each rebuild, hidden or visible. |  |
| ` body ` | ` string \| null ` | No | For placed bodies, the body whose placement a face point uses when its section names none. By default the frame mapping uses the body at the point. | default: ` null ` |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` centerline ` | ` object \| null ` | No | One chain of lines and tangent arcs meeting the section planes in order. The sections stay square to the chain. Omit for rails, an apex or sections with holes. |  |
| ` component_name ` | ` string \| null ` | No | The new component's name. By default the next available Component1, Component2, … | default: ` null ` |
| ` connectors ` | ` array \| null ` | No | Pair points along the walls. Omit for sections with holes, an apex or a centerline. | maxItems: ` 64 ` |
| ` continuity ` | ` array ` of (` string `) | No | How the loft meets the straight extrusion of each end section. The default g0 meets it, g1 matches the tangent plane, g2 also the curvature and g3 also its rate of change. Use g0 with rails, an apex, a centerline, connectors or a change to an end's angle or strength. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` exact_regions ` | ` boolean \| null ` | No | Use the exact picked regions, as the dialog does. By default an index or point can take the whole drawn profile when reference geometry splits it into regions. | default: ` null ` |
| ` face_body ` | ` string \| null ` | No | Another spelling for the placement hint \`body\`. Ignored when \`body\` is present. | default: ` null ` |
| ` keep_circle_starts ` | ` boolean \| null ` | No | Start each full circle where it was drawn from, so circles drawn from different angles twist the walls. By default a circle on a parallel plane starts in line with the one before. | default: ` null ` |
| ` keep_removed ` | ` boolean \| null ` | No | For a cut, keep the material removed from each body as a new body. Defaults to false. | default: ` null ` |
| ` leave ` | ` array \| null ` | No | Set how the loft leaves each end. Omit for rails, an apex or a centerline. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` new_component ` | ` boolean \| null ` | No | True puts the loft in a new component, as \`operation: new\_component\` does. False in \`timeline.redefine\` takes the loft out of the component it started. | default: ` null ` |
| ` operation ` | [` Operation `](#input-json-schema-type-operation) \| ` null ` | No | How the loft combines with bodies. Defaults to a new body. |  |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` rail_fit ` | [` RailFit `](#input-json-schema-type-railfit) \| ` null ` | No | How one or two rails reshape a section. Defaults to scale. With three or more rails each section fits the rails independently of this setting. |  |
| ` rails ` | [` LoftRails `](#input-json-schema-type-loftrails) \| ` null ` | No | One to sixteen guide rails meeting each outline in order. Omit for a centerline. |  |
| ` targets ` | [` NameList `](#input-json-schema-type-namelist) \| ` null ` | No | Bodies to join, cut or intersect. These override \`participants\`. Without either, a join uses the first body a section lies on or the visible bodies in the active component. |  |
| ` touching ` | [` Touching `](#input-json-schema-type-touching) \| ` null ` | No | Whether a join keeps pieces that share no face separate (the default) or in one body. |  |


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

### Structure: ` leave `

- ` Array item ` — ` null ` \| ` object `
    - ` anyOf 1 ` — ` null `
    - ` anyOf 2 ` — ` object `
        - ` angle ` — ` number \| null `: Degrees the direction the loft leaves the section in turns, positive outwards. Default 0. minimum: ` -85 `; maximum: ` 85 `
        - ` strength ` — ` number \| null `: How strongly the loft holds that direction against the loft without it, above 0 and below 3. Default 1. exclusiveMinimum: ` 0 `; exclusiveMaximum: ` 3 `

### Structure: ` operation `

- ` anyOf 1 ` — [` Operation `](#input-json-schema-type-operation)
- ` anyOf 2 ` — ` null `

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

- ` Array item ` — ` object ` \| ` object ` \| ` object ` \| ` object `
    - ` anyOf 1 ` — ` object `: Profiles of a sketch. By default a loop inside another loop makes a hole.
        - ` face ` — ` null `
        - ` point ` — ` null `
        - ` profiles ` — [` Profiles `](#input-json-schema-type-profiles)
        - ` sketch ` — [` SketchRef `](#input-json-schema-type-sketchref) (required in this object)
        - ` tip ` — ` null `
    - ` anyOf 2 ` — ` object `: One flat loop of a 3D sketch, as \`sketch.inspect\` lists them under \`profiles\_3d\`: the loop's own curves in its own plane, with the loops inside it as holes. A section on a sketch with no profile in its own plane and one flat 3D loop takes that loop without this. Not with connectors, end angles or an apex.
        - ` face ` — ` null `
        - ` point ` — ` null `
        - ` profiles ` — ` null ` \| ` array<not specified> `
            - ` anyOf 1 ` — ` null `
            - ` anyOf 2 ` — ` array<not specified> `: maxItems: ` 0 `
        - ` profiles_3d ` — ` array ` of (` integer `) (required in this object): minItems: ` 1 `
            - ` Array item ` — ` integer `: minimum: ` 0 `
        - ` sketch ` — [` SketchRef `](#input-json-schema-type-sketchref) (required in this object)
        - ` tip ` — ` null `
    - ` anyOf 3 ` — ` object `: A point of a sketch. The default pointed tip makes an apex. A tangent tip makes a dome and takes no rails.
        - ` face ` — ` null `
        - ` point ` — ` string ` (required in this object)
        - ` sketch ` — [` SketchRef `](#input-json-schema-type-sketchref) (required in this object)
        - ` tip ` — ` string \| null `: pattern: ` "^([pP][oO][iI][nN][tT][eE][dD]\|[tT][aA][nN][gG][eE][nN][tT])$" `
    - ` anyOf 4 ` — ` object `: A point in mm on a planar face. The section follows the face. Name the body if several meet there.
        - ` body ` — ` string \| null `
        - ` face ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
        - ` sketch ` — ` null `
        - ` tip ` — ` null `

### Structure: ` targets `

- ` anyOf 1 ` — [` NameList `](#input-json-schema-type-namelist)
- ` anyOf 2 ` — ` null `

### Structure: ` touching `

- ` anyOf 1 ` — [` Touching `](#input-json-schema-type-touching)
- ` anyOf 2 ` — ` null `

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

#### Input JSON Schema type NameList

` string ` \| ` array ` of (` string `)

A name, or a list of names (at most 10000).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type Operation

` string `

How the feature combines with existing bodies: new, join, cut or intersect. The others are aliases. Matching ignores case, spaces, '\_' and '-'. enum: ` ["new", "join", "cut", "intersect", "new_body", "newbody", "new_component", "newcomponent", "union", "add", "subtract", "difference", "intersection"] `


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

#### Input JSON Schema type Touching

` string `

What a join makes of pieces that share no face: separate (the default) makes each piece that touches another only along an edge or at a point a body of its own and keeps pieces that touch nothing in one body; one\_body keeps every piece in one body. enum: ` ["separate", "one_body"] `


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
    "Operation": {
      "description": "How the feature combines with existing bodies: new, join, cut or intersect. The others are aliases. Matching ignores case, spaces, '_' and '-'.",
      "enum": [
        "new",
        "join",
        "cut",
        "intersect",
        "new_body",
        "newbody",
        "new_component",
        "newcomponent",
        "union",
        "add",
        "subtract",
        "difference",
        "intersection"
      ],
      "type": "string"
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
    },
    "Touching": {
      "description": "What a join makes of pieces that share no face: separate (the default) makes each piece that touches another only along an edge or at a point a body of its own and keeps pieces that touch nothing in one body; one_body keeps every piece in one body.",
      "enum": [
        "separate",
        "one_body"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Build a solid through sketch profiles or planar faces in order. A sketch point can close\nan end. The solid can be a new body or can join, cut or intersect existing bodies.",
  "properties": {
    "all_bodies_touched": {
      "description": "With no targets, use every body the loft touches at each rebuild, hidden or visible.",
      "type": "boolean"
    },
    "body": {
      "default": null,
      "description": "For placed bodies, the body whose placement a face point uses when its section names\nnone. By default the frame mapping uses the body at the point.",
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
    "centerline": {
      "additionalProperties": false,
      "description": "One chain of lines and tangent arcs meeting the section planes in order. The sections stay square to the chain. Omit for rails, an apex or sections with holes.",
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
    "component_name": {
      "default": null,
      "description": "The new component's name. By default the next available Component1, Component2, …",
      "type": [
        "string",
        "null"
      ]
    },
    "connectors": {
      "description": "Pair points along the walls. Omit for sections with holes, an apex or a centerline.",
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
      "description": "How the loft meets the straight extrusion of each end section. The default g0 meets it,\ng1 matches the tangent plane, g2 also the curvature and g3 also its rate of change.\nUse g0 with rails, an apex, a centerline, connectors or a change to an end's angle or strength.",
      "items": {
        "pattern": "^\\s*[gG][0-3]\\s*$",
        "type": "string"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "exact_regions": {
      "default": null,
      "description": "Use the exact picked regions, as the dialog does. By default an index or point can\ntake the whole drawn profile when reference geometry splits it into regions.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "face_body": {
      "default": null,
      "description": "Another spelling for the placement hint `body`. Ignored when `body` is present.",
      "type": [
        "string",
        "null"
      ]
    },
    "keep_circle_starts": {
      "default": null,
      "description": "Start each full circle where it was drawn from, so circles drawn from different angles\ntwist the walls. By default a circle on a parallel plane starts in line with the one before.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "keep_removed": {
      "default": null,
      "description": "For a cut, keep the material removed from each body as a new body. Defaults to false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "leave": {
      "description": "Set how the loft leaves each end. Omit for rails, an apex or a centerline.",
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
    "new_component": {
      "default": null,
      "description": "True puts the loft in a new component, as `operation: new_component` does.\nFalse in `timeline.redefine` takes the loft out of the component it started.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "operation": {
      "anyOf": [
        {
          "$ref": "#/$defs/Operation"
        },
        {
          "type": "null"
        }
      ],
      "description": "How the loft combines with bodies. Defaults to a new body."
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
      "description": "How one or two rails reshape a section. Defaults to scale. With three or more rails\neach section fits the rails independently of this setting."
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
      "description": "One to sixteen guide rails meeting each outline in order. Omit for a centerline."
    },
    "sections": {
      "description": "Two to fifty sections in order. Match their hole counts. A sketch point closes an end to a tip and requires sections without holes.",
      "items": {
        "anyOf": [
          {
            "additionalProperties": false,
            "description": "Profiles of a sketch. By default a loop inside another loop makes a hole.",
            "properties": {
              "face": {
                "type": "null"
              },
              "point": {
                "type": "null"
              },
              "profiles": {
                "$ref": "#/$defs/Profiles"
              },
              "sketch": {
                "$ref": "#/$defs/SketchRef"
              },
              "tip": {
                "type": "null"
              }
            },
            "required": [
              "sketch"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "One flat loop of a 3D sketch, as `sketch.inspect` lists them under `profiles_3d`: the loop's own curves in its own plane, with the loops inside it as holes. A section on a sketch with no profile in its own plane and one flat 3D loop takes that loop without this. Not with connectors, end angles or an apex.",
            "properties": {
              "face": {
                "type": "null"
              },
              "point": {
                "type": "null"
              },
              "profiles": {
                "anyOf": [
                  {
                    "type": "null"
                  },
                  {
                    "maxItems": 0,
                    "type": "array"
                  }
                ]
              },
              "profiles_3d": {
                "items": {
                  "minimum": 0,
                  "type": "integer"
                },
                "minItems": 1,
                "type": "array"
              },
              "sketch": {
                "$ref": "#/$defs/SketchRef"
              },
              "tip": {
                "type": "null"
              }
            },
            "required": [
              "sketch",
              "profiles_3d"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "A point of a sketch. The default pointed tip makes an apex. A tangent tip makes a dome and takes no rails.",
            "properties": {
              "face": {
                "type": "null"
              },
              "point": {
                "type": "string"
              },
              "sketch": {
                "$ref": "#/$defs/SketchRef"
              },
              "tip": {
                "pattern": "^([pP][oO][iI][nN][tT][eE][dD]|[tT][aA][nN][gG][eE][nN][tT])$",
                "type": [
                  "string",
                  "null"
                ]
              }
            },
            "required": [
              "sketch",
              "point"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "A point in mm on a planar face. The section follows the face. Name the body if several meet there.",
            "properties": {
              "body": {
                "type": [
                  "string",
                  "null"
                ]
              },
              "face": {
                "$ref": "#/$defs/Point3"
              },
              "sketch": {
                "type": "null"
              },
              "tip": {
                "type": "null"
              }
            },
            "required": [
              "face"
            ],
            "type": "object"
          }
        ]
      },
      "maxItems": 50,
      "minItems": 2,
      "type": "array"
    },
    "targets": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Bodies to join, cut or intersect. These override `participants`. Without either, a join\nuses the first body a section lies on or the visible bodies in the active component."
    },
    "touching": {
      "anyOf": [
        {
          "$ref": "#/$defs/Touching"
        },
        {
          "type": "null"
        }
      ],
      "description": "Whether a join keeps pieces that share no face separate (the default) or in one body."
    }
  },
  "required": [
    "sections"
  ],
  "title": "SolidLoftParams",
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
sections: [{sketch, profiles?} | {sketch, profiles_3d: [index]} (one flat loop of a 3D sketch, as sketch.inspect lists them: the loop's own curves in its own plane, with the loops inside it as holes; a section on a sketch with no profile in its plane and one flat 3D loop takes that loop; not with connectors, end angles or an apex) | {sketch, point: id, tip?: pointed|tangent} (the loft closes at the sketch point: pointed, the default, in an apex; tangent in a dome that reaches the point tangent to the plane through it parallel to the profile's sketch plane, not with rails) | {face: [x,y,z], body?} (a planar face of a body: its outline, which follows the face)] (2…50, in order; matching hole counts, no holes at an apex); rails?: [{sketch, curves: [ids in order]}] (1…16 guide rails from the first section to the last, through every section's outline: the loft follows them between the sections, passing through every rail; not with sections that have holes; to an apex too); rail_fit?: scale|stretch (one or two rails; with three or more it has no effect: each section is warped between them to pass through them all; default scale: with one rail the sections grow evenly with the rail's distance from their middle, with two with the distance between the rails; stretch: only that way. A side whose edge lies in one plane in every section (within 1e-9 of the loft's size; a half body's face on its symmetry plane, a flat bottom) stays in that plane when one of one or two rails lies in it (planes in at most two directions): the sections are sized along and across the plane instead of turned: with one rail as rail_fit says (scale: the rail's size both ways; stretch: each way its share of the stretch toward the rail), with two rails each way by their distance that way, and rail_fit only decides a way the two rails do not set; where that sizing cannot keep every such plane and follow the rails the sections turn as described: a rail crossing a kept plane, two rails almost level (under 1/1000 of their distance) along a way they move apart, two kept planes almost parallel (within 1e-6 rad) or crossing at under about 1e-3 rad (for a section the rails grow k times, under about 1e-3 times the square root of k) that the rails size differently across and along them, or a section whose sizing would round past 1e-9 of the loft's size (the loft within about 1e-6 rad of square to a kept plane; one rail running ahead of the other, along the line the kept planes run along, by more than about a million times the distance between the section's two guided points across that line; rails that grow the section about a million times or more)); centerline?: {sketch, curves: [ids in order]} (one chain of lines, arcs and splines meeting tangent, crossing or ending on the plane of every section, in the sections' order; it need not pass through the profiles: the loft follows it like a sweep along its path, the sections between staying square to it while they blend from one profile to the next; not with rails, an apex or sections that have holes); connectors?: [[{curve: id, at: 0…1}, …]] (at most 64, each one point on every section in order, on a curve of that section's sketch at the fraction of the curve's own parameter: the walls join these points; the vertices between pair as without them; not on sections with holes, an apex or a centerline); leave?: [null | {angle?: degrees within 85 either way (default 0, positive turns outwards), strength?: above 0 and below 3 (default 1)}, same for the last section] (how the loft leaves its first section and arrives at its last against the loft without it; not with rails, an apex or a centerline); keep_circle_starts?: bool (default false: a section that is one full circle, after a full circle on a parallel section, starts at the angle the circle before starts at, so where a circle was drawn from does not twist the walls; true keeps each circle's start where it was drawn from, so a ruled loft between circles drawn a quarter turn apart is a hyperboloid); continuity?: [g0|g1|g2|g3, g0|g1|g2|g3] (each end, default g0: how smoothly the loft meets the straight extrusion of its first and last section, square to the section's plane, such as the walls of a body extruded from it — g0 only passes through the section, g1 tangent, g2 curvature, g3 the change of curvature; with rails the end leaves square and the loft follows the rails from there; not with an apex, a centerline, connectors or an end angle or strength); operation?: new|join|cut|intersect|new_component (new_component: the new body in a new component under the active one, which stays active; the feature belongs to that component), component_name?: string (with new_component: the component's name; default Component1, Component2…), new_component?: bool (true: as operation new_component; false, in timeline.redefine: take the feature out of the component it started), touching?, keep_removed?: bool (as solid.extrude's), targets? (Join excludes hidden bodies from automatic targets; explicit targets or participants may include them); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab); all_bodies_touched?: bool (the window's All. True with no targets: a Join, Cut or Intersect takes no default of the command's own, such as the body a profile's face is on or only the shown bodies, and changes every body it touches at each rebuild, hidden or not; a command with no such default works as without it)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "loft",
  "id": "solid.loft",
  "label": "Loft",
  "panel": "CREATE",
  "params": "sections: [{sketch, profiles?} | {sketch, profiles_3d: [index]} (one flat loop of a 3D sketch, as sketch.inspect lists them: the loop's own curves in its own plane, with the loops inside it as holes; a section on a sketch with no profile in its plane and one flat 3D loop takes that loop; not with connectors, end angles or an apex) | {sketch, point: id, tip?: pointed|tangent} (the loft closes at the sketch point: pointed, the default, in an apex; tangent in a dome that reaches the point tangent to the plane through it parallel to the profile's sketch plane, not with rails) | {face: [x,y,z], body?} (a planar face of a body: its outline, which follows the face)] (2…50, in order; matching hole counts, no holes at an apex); rails?: [{sketch, curves: [ids in order]}] (1…16 guide rails from the first section to the last, through every section's outline: the loft follows them between the sections, passing through every rail; not with sections that have holes; to an apex too); rail_fit?: scale|stretch (one or two rails; with three or more it has no effect: each section is warped between them to pass through them all; default scale: with one rail the sections grow evenly with the rail's distance from their middle, with two with the distance between the rails; stretch: only that way. A side whose edge lies in one plane in every section (within 1e-9 of the loft's size; a half body's face on its symmetry plane, a flat bottom) stays in that plane when one of one or two rails lies in it (planes in at most two directions): the sections are sized along and across the plane instead of turned: with one rail as rail_fit says (scale: the rail's size both ways; stretch: each way its share of the stretch toward the rail), with two rails each way by their distance that way, and rail_fit only decides a way the two rails do not set; where that sizing cannot keep every such plane and follow the rails the sections turn as described: a rail crossing a kept plane, two rails almost level (under 1/1000 of their distance) along a way they move apart, two kept planes almost parallel (within 1e-6 rad) or crossing at under about 1e-3 rad (for a section the rails grow k times, under about 1e-3 times the square root of k) that the rails size differently across and along them, or a section whose sizing would round past 1e-9 of the loft's size (the loft within about 1e-6 rad of square to a kept plane; one rail running ahead of the other, along the line the kept planes run along, by more than about a million times the distance between the section's two guided points across that line; rails that grow the section about a million times or more)); centerline?: {sketch, curves: [ids in order]} (one chain of lines, arcs and splines meeting tangent, crossing or ending on the plane of every section, in the sections' order; it need not pass through the profiles: the loft follows it like a sweep along its path, the sections between staying square to it while they blend from one profile to the next; not with rails, an apex or sections that have holes); connectors?: [[{curve: id, at: 0…1}, …]] (at most 64, each one point on every section in order, on a curve of that section's sketch at the fraction of the curve's own parameter: the walls join these points; the vertices between pair as without them; not on sections with holes, an apex or a centerline); leave?: [null | {angle?: degrees within 85 either way (default 0, positive turns outwards), strength?: above 0 and below 3 (default 1)}, same for the last section] (how the loft leaves its first section and arrives at its last against the loft without it; not with rails, an apex or a centerline); keep_circle_starts?: bool (default false: a section that is one full circle, after a full circle on a parallel section, starts at the angle the circle before starts at, so where a circle was drawn from does not twist the walls; true keeps each circle's start where it was drawn from, so a ruled loft between circles drawn a quarter turn apart is a hyperboloid); continuity?: [g0|g1|g2|g3, g0|g1|g2|g3] (each end, default g0: how smoothly the loft meets the straight extrusion of its first and last section, square to the section's plane, such as the walls of a body extruded from it — g0 only passes through the section, g1 tangent, g2 curvature, g3 the change of curvature; with rails the end leaves square and the loft follows the rails from there; not with an apex, a centerline, connectors or an end angle or strength); operation?: new|join|cut|intersect|new_component (new_component: the new body in a new component under the active one, which stays active; the feature belongs to that component), component_name?: string (with new_component: the component's name; default Component1, Component2…), new_component?: bool (true: as operation new_component; false, in timeline.redefine: take the feature out of the component it started), touching?, keep_removed?: bool (as solid.extrude's), targets? (Join excludes hidden bodies from automatic targets; explicit targets or participants may include them); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab); all_bodies_touched?: bool (the window's All. True with no targets: a Join, Cut or Intersect takes no default of the command's own, such as the body a profile's face is on or only the shown bodies, and changes every body it touches at each rebuild, hidden or not; a command with no such default works as without it)",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": true,
      "label": "Loft",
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
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | metadata changed | input: modified |
| 0.75.0 | metadata changed | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: introduced, output: introduced |
| 0.61.0 | metadata changed | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | unchanged |
| 0.54.1 | metadata changed | unchanged |
| 0.53.0 | metadata changed | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | metadata changed | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | unchanged |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
