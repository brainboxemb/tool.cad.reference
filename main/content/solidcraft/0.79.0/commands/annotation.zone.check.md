{
  "referenceBackend": "solidcraft",
  "referenceCategory": "annotation",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "annotation.zone.check",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/annotation.zone.check.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/annotation.zone.check.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/annotation.zone.check.json)

## Input JSON Schema

What \`annotation.zone.check\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` frame ` | ` integer ` | Yes | The feature control frame. | minimum: ` 0 `; format: ` "uint64" ` |
| ` points ` | ` array ` of ([` Point3 `](#input-json-schema-type-point3) & ` not specified `) | Yes | The points measured on the frame's face, in mm in the design's frame, already aligned to the part's datums as the model has them. At most 100000, each coordinate from -1000000 to 1000000. | maxItems: ` 100000 ` |
| ` applied_filters ` | ` array ` of (` object `) | No | Which filters were applied before supplying these points. The checker applies none. | default: ` [] `; maxItems: ` 2 ` |
| ` occurrence ` | [` OccurrencePath `](#input-json-schema-type-occurrencepath) \| ` null ` | No | One placement of the frame's component: the points were measured on that part. Default: where the frame's face stands. |  |
| ` point_uncertainty_mm ` | ` number \| null ` | No | How far a measured point can be from the place on the surface it stands for, any way, in mm: 0 to 1000. The width can then be wrong by twice that. Default: the points count as exact. | default: ` null `; minimum: ` 0.0 `; maximum: ` 1000.0 `; format: ` "double" ` |


### Structure: ` applied_filters `

- ` Array item ` — ` object `
    - ` kind ` — ` string ` (required in this object): enum: ` ["gaussian"] `
    - ` owner ` — ` string ` (required in this object): enum: ` ["feature", "tolerance"] `
    - ` parameters ` — ` array ` of (` object `) (required in this object): Cut-off length first. Keep subsequent length and count parameters in order. minItems: ` 1 `; maxItems: ` 8 `
        - ` Array item ` — ` object `
            - ` count ` — ` integer `: minimum: ` 1 `; maximum: ` 4294967295 `
            - ` mm ` — ` number `: exclusiveMinimum: ` 0 `
            - ` um ` — ` number `: exclusiveMinimum: ` 0 `

### Structure: ` occurrence `

- ` anyOf 1 ` — [` OccurrencePath `](#input-json-schema-type-occurrencepath)
- ` anyOf 2 ` — ` null `

### Structure: ` points `

- ` Array item ` — [` Point3 `](#input-json-schema-type-point3) & ` not specified `
    - ` allOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
    - ` allOf 2 ` — ` not specified `
        - ` x ` — ` not specified `: minimum: ` -1000000.0 `; maximum: ` 1000000.0 `
        - ` y ` — ` not specified `: minimum: ` -1000000.0 `; maximum: ` 1000000.0 `
        - ` z ` — ` not specified `: minimum: ` -1000000.0 `; maximum: ` 1000000.0 `
        - ` Array item ` — ` not specified `: minimum: ` -1000000.0 `; maximum: ` 1000000.0 `

### Referenced types

#### Input JSON Schema type OccurrencePath

` array ` of (` integer `)

An exact placement path: 1 to 64 occurrence ids from the root down. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "OccurrencePath": {
      "description": "An exact placement path: 1 to 64 occurrence ids from the root down.",
      "items": {
        "maximum": 18446744073709551615,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 64,
      "minItems": 1,
      "type": "array"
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `annotation.zone.check` takes.",
  "properties": {
    "applied_filters": {
      "default": [],
      "description": "Which filters were applied before supplying these points. The checker applies none.",
      "items": {
        "additionalProperties": false,
        "properties": {
          "kind": {
            "enum": [
              "gaussian"
            ],
            "type": "string"
          },
          "owner": {
            "enum": [
              "feature",
              "tolerance"
            ],
            "type": "string"
          },
          "parameters": {
            "description": "Cut-off length first. Keep subsequent length and count parameters in order.",
            "items": {
              "additionalProperties": false,
              "maxProperties": 1,
              "minProperties": 1,
              "properties": {
                "count": {
                  "maximum": 4294967295,
                  "minimum": 1,
                  "type": "integer"
                },
                "mm": {
                  "exclusiveMinimum": 0,
                  "type": "number"
                },
                "um": {
                  "exclusiveMinimum": 0,
                  "type": "number"
                }
              },
              "type": "object"
            },
            "maxItems": 8,
            "minItems": 1,
            "type": "array"
          }
        },
        "required": [
          "kind",
          "owner",
          "parameters"
        ],
        "type": "object"
      },
      "maxItems": 2,
      "type": "array"
    },
    "frame": {
      "description": "The feature control frame.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "occurrence": {
      "anyOf": [
        {
          "$ref": "#/$defs/OccurrencePath"
        },
        {
          "type": "null"
        }
      ],
      "description": "One placement of the frame's component: the points were measured on that part. Default:\nwhere the frame's face stands."
    },
    "point_uncertainty_mm": {
      "default": null,
      "description": "How far a measured point can be from the place on the surface it stands for, any way, in mm:\n0 to 1000. The width can then be wrong by twice that. Default: the points count as exact.",
      "format": "double",
      "maximum": 1000.0,
      "minimum": 0.0,
      "type": [
        "number",
        "null"
      ]
    },
    "points": {
      "description": "The points measured on the frame's face, in mm in the design's frame, already aligned to the\npart's datums as the model has them. At most 100000, each coordinate from -1000000 to\n1000000.",
      "items": {
        "allOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "items": {
              "maximum": 1000000.0,
              "minimum": -1000000.0
            },
            "properties": {
              "x": {
                "maximum": 1000000.0,
                "minimum": -1000000.0
              },
              "y": {
                "maximum": 1000000.0,
                "minimum": -1000000.0
              },
              "z": {
                "maximum": 1000000.0,
                "minimum": -1000000.0
              }
            }
          }
        ]
      },
      "maxItems": 100000,
      "type": "array"
    }
  },
  "required": [
    "frame",
    "points"
  ],
  "title": "ZoneCheckParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`annotation.zone.check\` returns. It judges the points given: what lies between them isn't known.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` datums ` | ` array ` of (` string `) | Yes | The datums the frame names, by letters, primary first. |  |
| ` frame ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` points ` | ` integer ` | Yes | How many points were given. | minimum: ` 0 `; format: ` "uint" ` |
| ` tolerance_mm ` | ` number ` | Yes | The width the frame allows, in mm. | format: ` "double" ` |
| ` verdict ` | [` ZoneVerdict `](#output-json-schema-type-zoneverdict) | Yes |  |  |
| ` worst ` | ` array ` of ([` ZonePoint `](#output-json-schema-type-zonepoint)) | Yes | The points farthest from the middle plane, up to 10, the farthest first. |  |
| ` coverage ` | [` ZoneCoverage `](#output-json-schema-type-zonecoverage) \| ` null ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` free ` | ` array \| null ` | No |  |  |
| ` held ` | ` array \| null ` | No | What the datums hold of the zone, as \`annotation.zone\` says. The zone was turned and moved only by what they leave \`free\`. |  |
| ` middle ` | [` FoundPlane `](#output-json-schema-type-foundplane) \| ` null ` | No | The middle plane of that zone, in the design's frame. |  |
| ` point_uncertainty_mm ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` reason ` | ` string \| null ` | No | Why the verdict is \`undecided\`. A status of \`annotation.zone\` when there is no zone to check against, \`unmeasurable\` too for a point that can't be measured to the face; else \`filter\_mismatch\`, \`too\_few\_points\`, \`off\_the\_face\`, \`not\_along\_the\_face\`, \`missing\_sector\`, \`uncertainty\` (the points' uncertainty covers the limit) or \`not\_settled\` (the tolerance is between the two bounds the search for the least width stopped at, or closer to the width than the points' coordinates have digits for). |  |
| ` why ` | ` string \| null ` | No | The same in words. |  |
| ` width_at_least_mm ` | ` number \| null ` | No | Only when the search stopped at its limit: the least width is no less than this, in mm, and no more than \`width\_mm\`. | format: ` "double" ` |
| ` width_mm ` | ` number \| null ` | No | The least width of a zone, held by the datums as above, that has every point in it, in mm. | format: ` "double" ` |


### Structure: ` coverage `

- ` anyOf 1 ` — [` ZoneCoverage `](#output-json-schema-type-zonecoverage)
- ` anyOf 2 ` — ` null `

### Structure: ` datums `

- ` Array item ` — ` string `

### Structure: ` free `

- ` Array item ` — [` ZoneFreedom `](#output-json-schema-type-zonefreedom)

### Structure: ` held `

- ` Array item ` — [` ZoneFreedom `](#output-json-schema-type-zonefreedom)

### Structure: ` middle `

- ` anyOf 1 ` — [` FoundPlane `](#output-json-schema-type-foundplane)
- ` anyOf 2 ` — ` null `

### Structure: ` worst `

- ` Array item ` — [` ZonePoint `](#output-json-schema-type-zonepoint)

### Referenced types

#### Output JSON Schema type FoundPlane

` object `

The middle plane of the zone found for the points.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` normal ` | ` array ` of (` number `) | Yes | Its unit normal, out of the material. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` point ` | ` array ` of (` number `) | Yes | Its point nearest the middle of the face, in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ZoneCoverage

` object `

Which parts of the face have a measured point. The box around the face, in its own plane, is cut into 3 by 3 equal parts, and those the face reaches by more than a hundredth of a part count.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` empty ` | ` array ` of (` array ` of (` number `)) | Yes | For each part without one, a place on the face in it, in mm in the design's frame. |  |
| ` measured ` | ` integer ` | Yes | How many of these have a point. | minimum: ` 0 `; format: ` "uint" ` |
| ` parts ` | ` integer ` | Yes | How many of the parts the face reaches, up to 9. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ZoneFreedom

` "direction" ` \| ` "angle" ` \| ` "turn" ` \| ` "position" `

One thing of a zone the datums hold or leave free.

- ` oneOf 1 ` — ` "direction" `: Which way the zone faces, altogether.
- ` oneOf 2 ` — ` "angle" `: Only the zone's angle to the datum: it can still \`turn\` about the datum's normal.
- ` oneOf 3 ` — ` "turn" `: The turn about the datum's normal.
- ` oneOf 4 ` — ` "position" `: Where the zone lies along its normal.

#### Output JSON Schema type ZonePoint

` object `

A measured point and its place in the zone found.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deviation_mm ` | ` number ` | Yes | How far it is from the middle plane, in mm: above zero out of the material, below zero into it. None is more than half of \`width\_mm\` either way. | format: ` "double" ` |
| ` index ` | ` integer ` | Yes | Its place in the list given, from 0. | minimum: ` 0 `; format: ` "uint" ` |
| ` point ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ZoneVerdict

` "fits" ` \| ` "does_not_fit" ` \| ` "undecided" `

Whether the points lie within the tolerance.

- ` oneOf 1 ` — ` "fits" `: They do. The limit itself counts as within.
- ` oneOf 2 ` — ` "does_not_fit" `: No zone of the tolerance's width that the datums allow has every point in it.
- ` oneOf 3 ` — ` "undecided" `: It can't be told: \`reason\` and \`why\` say what is missing.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "FoundPlane": {
      "description": "The middle plane of the zone found for the points.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "normal": {
          "description": "Its unit normal, out of the material.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "point": {
          "description": "Its point nearest the middle of the face, in mm.",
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
        "point",
        "normal"
      ],
      "type": "object"
    },
    "ZoneCoverage": {
      "description": "Which parts of the face have a measured point. The box around the face, in its own plane, is cut\ninto 3 by 3 equal parts, and those the face reaches by more than a hundredth of a part count.",
      "properties": {
        "empty": {
          "description": "For each part without one, a place on the face in it, in mm in the design's frame.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "measured": {
          "description": "How many of these have a point.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "parts": {
          "description": "How many of the parts the face reaches, up to 9.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "parts",
        "measured",
        "empty"
      ],
      "type": "object"
    },
    "ZoneFreedom": {
      "description": "One thing of a zone the datums hold or leave free.",
      "oneOf": [
        {
          "const": "direction",
          "description": "Which way the zone faces, altogether.",
          "type": "string"
        },
        {
          "const": "angle",
          "description": "Only the zone's angle to the datum: it can still `turn` about the datum's normal.",
          "type": "string"
        },
        {
          "const": "turn",
          "description": "The turn about the datum's normal.",
          "type": "string"
        },
        {
          "const": "position",
          "description": "Where the zone lies along its normal.",
          "type": "string"
        }
      ]
    },
    "ZonePoint": {
      "description": "A measured point and its place in the zone found.",
      "properties": {
        "deviation_mm": {
          "description": "How far it is from the middle plane, in mm: above zero out of the material, below zero into\nit. None is more than half of `width_mm` either way.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "description": "Its place in the list given, from 0.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "point": {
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
        "index",
        "point",
        "deviation_mm"
      ],
      "type": "object"
    },
    "ZoneVerdict": {
      "description": "Whether the points lie within the tolerance.",
      "oneOf": [
        {
          "const": "fits",
          "description": "They do. The limit itself counts as within.",
          "type": "string"
        },
        {
          "const": "does_not_fit",
          "description": "No zone of the tolerance's width that the datums allow has every point in it.",
          "type": "string"
        },
        {
          "const": "undecided",
          "description": "It can't be told: `reason` and `why` say what is missing.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `annotation.zone.check` returns. It judges the points given: what lies between them isn't\nknown.",
  "properties": {
    "coverage": {
      "anyOf": [
        {
          "$ref": "#/$defs/ZoneCoverage"
        },
        {
          "type": "null"
        }
      ]
    },
    "datums": {
      "description": "The datums the frame names, by letters, primary first.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "frame": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "free": {
      "items": {
        "$ref": "#/$defs/ZoneFreedom"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "held": {
      "description": "What the datums hold of the zone, as `annotation.zone` says. The zone was turned and moved\nonly by what they leave `free`.",
      "items": {
        "$ref": "#/$defs/ZoneFreedom"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "middle": {
      "anyOf": [
        {
          "$ref": "#/$defs/FoundPlane"
        },
        {
          "type": "null"
        }
      ],
      "description": "The middle plane of that zone, in the design's frame."
    },
    "point_uncertainty_mm": {
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "points": {
      "description": "How many points were given.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "reason": {
      "description": "Why the verdict is `undecided`. A status of `annotation.zone` when there is no zone to check\nagainst, `unmeasurable` too for a point that can't be measured to the face; else\n`filter_mismatch`, `too_few_points`, `off_the_face`, `not_along_the_face`, `missing_sector`, `uncertainty` (the\npoints' uncertainty covers the limit) or `not_settled` (the tolerance is between the two\nbounds the search for the least width stopped at, or closer to the width than the points'\ncoordinates have digits for).",
      "type": [
        "string",
        "null"
      ]
    },
    "tolerance_mm": {
      "description": "The width the frame allows, in mm.",
      "format": "double",
      "type": "number"
    },
    "verdict": {
      "$ref": "#/$defs/ZoneVerdict"
    },
    "why": {
      "description": "The same in words.",
      "type": [
        "string",
        "null"
      ]
    },
    "width_at_least_mm": {
      "description": "Only when the search stopped at its limit: the least width is no less than this, in mm, and\nno more than `width_mm`.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "width_mm": {
      "description": "The least width of a zone, held by the datums as above, that has every point in it, in mm.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "worst": {
      "description": "The points farthest from the middle plane, up to 10, the farthest first.",
      "items": {
        "$ref": "#/$defs/ZonePoint"
      },
      "type": "array"
    }
  },
  "required": [
    "frame",
    "verdict",
    "datums",
    "tolerance_mm",
    "points",
    "worst"
  ],
  "title": "ZoneCheckResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
frame: id; points: [[x, y, z]] measured on the frame's face, in mm in the design's frame, already aligned to the part's datums as the model has them (at most 100000); occurrence?: [occurrence ids from the top down] the placement of the frame's component they were measured on (default: where the frame's face stands); applied_filters?: filters applied before measurement points were supplied, as annotation.frame.add takes them; point_uncertainty_mm? (0 to 1000: how far a point can be from the place it stands for, any way; default: the points count as exact) → {frame, verdict: fits|does_not_fit|undecided, reason?, why?, datums, held, free, tolerance_mm, width_mm, width_at_least_mm?, middle: {point, normal}, points, coverage: {parts, measured, empty: [a place on the face in each part without a point]}, worst: [{index, point, deviation_mm}] (up to 10, from the middle plane, positive out of the material)}. width_mm is the least width of a zone with every point in it that keeps what the datums hold (held) and turns and moves only by what they leave free: for flatness any way, for perpendicularity and angularity to one datum about that datum's normal. It fits up to and including the tolerance. For the zones annotation.zone describes. undecided is never a guess, its reason is one of: the status of annotation.zone when it has no zone, filter_mismatch (the declared filters differ from the frame), too_few_points (fewer than 4, or all on one line), off_the_face (a point is farther than 1 mm and 10 times the tolerance from the face), not_along_the_face (the points are too narrow a strip), missing_sector (a part of the face, of 3 by 3, has no point), uncertainty (it covers the limit), not_settled (the search stopped with the limit between its bounds, or the coordinates have too few digits to tell). Read-only.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "annotation.zone.check",
  "label": "Check Points in Tolerance Zone",
  "panel": "",
  "params": "frame: id; points: [[x, y, z]] measured on the frame's face, in mm in the design's frame, already aligned to the part's datums as the model has them (at most 100000); occurrence?: [occurrence ids from the top down] the placement of the frame's component they were measured on (default: where the frame's face stands); applied_filters?: filters applied before measurement points were supplied, as annotation.frame.add takes them; point_uncertainty_mm? (0 to 1000: how far a point can be from the place it stands for, any way; default: the points count as exact) → {frame, verdict: fits|does_not_fit|undecided, reason?, why?, datums, held, free, tolerance_mm, width_mm, width_at_least_mm?, middle: {point, normal}, points, coverage: {parts, measured, empty: [a place on the face in each part without a point]}, worst: [{index, point, deviation_mm}] (up to 10, from the middle plane, positive out of the material)}. width_mm is the least width of a zone with every point in it that keeps what the datums hold (held) and turns and moves only by what they leave free: for flatness any way, for perpendicularity and angularity to one datum about that datum's normal. It fits up to and including the tolerance. For the zones annotation.zone describes. undecided is never a guess, its reason is one of: the status of annotation.zone when it has no zone, filter_mismatch (the declared filters differ from the frame), too_few_points (fewer than 4, or all on one line), off_the_face (a point is farther than 1 mm and 10 times the tolerance from the face), not_along_the_face (the points are too narrow a strip), missing_sector (a part of the face, of 3 by 3, has no point), uncertainty (it covers the limit), not_settled (the search stopped with the limit between its bounds, or the coordinates have too few digits to tell). Read-only.",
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
| 0.77.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
