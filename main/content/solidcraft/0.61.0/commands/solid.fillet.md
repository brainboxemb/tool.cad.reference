{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "solid.fillet",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/solid.fillet.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/solid.fillet.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/solid.fillet.json)

## Input JSON Schema

Round edges of a body: a constant radius by default, or a chord, a curvature-continuous section, two face setbacks or a radius varying along each edge (\`type\`).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string \| null ` | No | The body whose edges the points pick. Default: each point is looked up on every placed body, shown or hidden, and a point on edges of 2 bodies is refused, naming them. | default: ` null ` |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` corner ` | [` FilletCornerParam `](#input-json-schema-type-filletcornerparam) \| ` null ` | No |  |  |
| ` distance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | \`type: two\_distance\`: the setback on the more upward-facing face. |  |
| ` distance2 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | \`type: two\_distance\`: the setback on the other face. |  |
| ` edge_radii ` | ` array \| null ` | No | Each picked edge's own radius, one per edge in the order of \`edges\`, all rounded in one fillet (\`radius\` is then the nominal one, usually the first). Takes a constant, exact, rolling-corner, mitred round with \`tangent\_chain: false\`. |  |
| ` edges ` | [` EdgeRefs `](#input-json-schema-type-edgerefs) \| ` null ` | No | The edges to round: a point on each, or \`\{body, index\}\`. |  |
| ` faces ` | [` FaceRefs `](#input-json-schema-type-facerefs) \| ` null ` | No | Faces whose boundary edges are found again on replay. |  |
| ` fit ` | [` FilletFitParam `](#input-json-schema-type-filletfitparam) \| ` null ` | No |  |  |
| ` flip ` | ` boolean \| null ` | No | \`type: two\_distance\`: swap which face gets each distance. | default: ` null ` |
| ` knots ` | ` array \| null ` | No | \`type: spline\`: the knot vector from 0 to 1, as many knots as all control radii, the degree (1 to 3) and one more. | default: ` null ` |
| ` mid ` | ` array \| null ` | No | \`type: variable\`: radii between the ends, each \`\[position, radius\]\`, the position between 0 and 1 from the start end. At most 100 are read. |  |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` radii ` | ` array \| null ` | No | \`type: spline\`: the control radii after \`radius\`. At most 100 are read. |  |
| ` radius ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The radius; the chord's width with \`type: chord\`, the equivalent circular setback with \`type: curvature\`, the start radius with \`type: variable\` or \`spline\`. |  |
| ` radius2 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | \`type: variable\`: the radius at the end away from \`start\`; it or \`radius\` may be 0, where the round closes to the corner. |  |
| ` setbacks ` | ` array \| null ` | No | Corner setbacks: the corner at the vertex nearest each \`vertex\`, where every edge meeting it is rounded, starts its patch \`distance\` along each of those edges from the vertex, past where the rounds would meet. Constant-radius exact fillets only. |  |
| ` smooth ` | ` boolean \| null ` | No | \`type: variable\`: smooth instead of straight between the radii. Default: false. | default: ` null ` |
| ` start ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | \`type: variable\` or \`spline\`: a point near the end the radius starts from. |  |
| ` tangent_chain ` | ` boolean \| null ` | No | Round each picked edge's tangent chain with it. Default: true; false rounds exactly the picked edges. | default: ` null ` |
| ` turn ` | [` FilletTurnParam `](#input-json-schema-type-filletturnparam) \| ` null ` | No |  |  |
| ` type ` | [` FilletTypeParam `](#input-json-schema-type-fillettypeparam) \| ` null ` | No |  |  |


### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` corner `

- ` anyOf 1 ` — [` FilletCornerParam `](#input-json-schema-type-filletcornerparam)
- ` anyOf 2 ` — ` null `

### Structure: ` distance `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` distance2 `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` edge_radii `

- ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)

### Structure: ` edges `

- ` anyOf 1 ` — [` EdgeRefs `](#input-json-schema-type-edgerefs)
- ` anyOf 2 ` — ` null `

### Structure: ` faces `

- ` anyOf 1 ` — [` FaceRefs `](#input-json-schema-type-facerefs)
- ` anyOf 2 ` — ` null `

### Structure: ` fit `

- ` anyOf 1 ` — [` FilletFitParam `](#input-json-schema-type-filletfitparam)
- ` anyOf 2 ` — ` null `

### Structure: ` knots `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` mid `

- ` Array item ` — ` array<not specified> `: minItems: ` 2 `; maxItems: ` 2 `
    - ` Item 1 ` — ` number `: format: ` "double" `
    - ` Item 2 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` radii `

- ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)

### Structure: ` radius `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` radius2 `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` setbacks `

- ` Array item ` — [` SetbackParam `](#input-json-schema-type-setbackparam)

### Structure: ` start `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Structure: ` turn `

- ` anyOf 1 ` — [` FilletTurnParam `](#input-json-schema-type-filletturnparam)
- ` anyOf 2 ` — ` null `

### Structure: ` type `

- ` anyOf 1 ` — [` FilletTypeParam `](#input-json-schema-type-fillettypeparam)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type EdgeRef

[` Point3 `](#input-json-schema-type-point3) \| ` object ` \| ` object `

An edge: a point in mm on it (\[x, y, z\], \{"x", "y", "z"\} or \{"point": \[x, y, z\]\}), or \{"body", "index"\} in the body's edge order (an index written without a fraction).

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` object `
    - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 3 ` — ` object `
    - ` body ` — ` string ` (required in this object)
    - ` index ` — ` integer ` (required in this object): minimum: ` 0 `; maximum: ` 18446744073709551615 `

#### Input JSON Schema type EdgeRefs

` array ` of ([` EdgeRef `](#input-json-schema-type-edgeref))

The edges, 1 to 1000. minItems: ` 1 `; maxItems: ` 1000 `

- ` Array item ` — [` EdgeRef `](#input-json-schema-type-edgeref)

#### Input JSON Schema type FaceRef

[` Point3 `](#input-json-schema-type-point3) \| ` object ` \| ` string `

A face: a point in mm on it (\[x, y, z\], \{"x", "y", "z"\} or \{"point": \[x, y, z\]\}), or its name as model.faces lists it (at most 512 bytes of UTF-8).

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` object `
    - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 3 ` — ` string `: minLength: ` 1 `; maxLength: ` 512 `

#### Input JSON Schema type FaceRefs

` array ` of ([` FaceRef `](#input-json-schema-type-faceref))

The faces, 1 to 1000. minItems: ` 1 `; maxItems: ` 1000 `

- ` Array item ` — [` FaceRef `](#input-json-schema-type-faceref)

#### Input JSON Schema type FilletCornerParam

` string `

What fills a corner where three rounded edges meet: rolling (the default), the rolling ball's sphere, or g2, a set-back patch meeting the rounds to the second order (type: constant, fit: exact only). Matching ignores case. enum: ` ["rolling", "g2"] `


#### Input JSON Schema type FilletFitParam

` string `

What a radius too large for the geometry around the edges does: exact (the default) refuses it naming the largest that fits, reduce reduces it where it doesn't fit, taper follows the room along straight edges between planar faces; keep\_edge is kept for older scripts and is the same as exact. reduce and taper take type: constant. Matching ignores case. enum: ` ["exact", "reduce", "taper", "keep_edge"] `


#### Input JSON Schema type FilletTurnParam

` string `

How two rounds turn where they meet at a sharp side edge on a face they share (the rounds along a boss's base at its upright edges, a tray's rim at its inside corners): auto (the default) mitres them, and sweeps a turn only where the mitre does not build; mitre runs them on to meet in a mitre; swept rounds the turn where it can, ending the rounds at the side edge and filling the corner with their section revolved about it, a torus, and mitres every turn it cannot sweep (unequal or variable rounds, a curved or tangent side edge, a side edge the ball cannot pass: a box's outside corner edge), so it is never refused where the mitre builds. With edge\_radii, auto and mitre build the mitre. Matching ignores case. enum: ` ["auto", "mitre", "swept"] `


#### Input JSON Schema type FilletTypeParam

` string `

The round's section: constant (the default; rolling\_ball is an alias), chord (\`radius\` is the width across; alias chord\_length), curvature (alias g2: curvature-continuous between planar faces along straight edges, \`radius\` the equivalent circular setback), variable (\`radius\` at the end nearest \`start\`, \`radius2\` at the other) two\_distance (a tangent conic between \`distance\` and \`distance2\`), or spline (the radius a clamped B-spline from \`start\`: \`radius\`, then \`radii\`, over \`knots\`). Matching ignores case. enum: ` ["constant", "rolling_ball", "chord", "chord_length", "curvature", "g2", "variable", "spline", "two_distance"] `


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

#### Input JSON Schema type SetbackParam

` object `

A fillet corner set back.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` distance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes | How far along each edge there the corner's patch starts. |  |
| ` vertex ` | [` Point3 `](#input-json-schema-type-point3) | Yes | A point at the corner's vertex. |  |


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
    "EdgeRef": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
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
          "properties": {
            "body": {
              "type": "string"
            },
            "index": {
              "maximum": 18446744073709551615,
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "body",
            "index"
          ],
          "type": "object"
        }
      ],
      "description": "An edge: a point in mm on it ([x, y, z], {\"x\", \"y\", \"z\"} or {\"point\": [x, y, z]}), or {\"body\", \"index\"} in the body's edge order (an index written without a fraction)."
    },
    "EdgeRefs": {
      "description": "The edges, 1 to 1000.",
      "items": {
        "$ref": "#/$defs/EdgeRef"
      },
      "maxItems": 1000,
      "minItems": 1,
      "type": "array"
    },
    "FaceRef": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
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
          "maxLength": 512,
          "minLength": 1,
          "type": "string"
        }
      ],
      "description": "A face: a point in mm on it ([x, y, z], {\"x\", \"y\", \"z\"} or {\"point\": [x, y, z]}), or its name as model.faces lists it (at most 512 bytes of UTF-8)."
    },
    "FaceRefs": {
      "description": "The faces, 1 to 1000.",
      "items": {
        "$ref": "#/$defs/FaceRef"
      },
      "maxItems": 1000,
      "minItems": 1,
      "type": "array"
    },
    "FilletCornerParam": {
      "description": "What fills a corner where three rounded edges meet: rolling (the default), the rolling ball's sphere, or g2, a set-back patch meeting the rounds to the second order (type: constant, fit: exact only). Matching ignores case.",
      "enum": [
        "rolling",
        "g2"
      ],
      "type": "string"
    },
    "FilletFitParam": {
      "description": "What a radius too large for the geometry around the edges does: exact (the default) refuses it naming the largest that fits, reduce reduces it where it doesn't fit, taper follows the room along straight edges between planar faces; keep_edge is kept for older scripts and is the same as exact. reduce and taper take type: constant. Matching ignores case.",
      "enum": [
        "exact",
        "reduce",
        "taper",
        "keep_edge"
      ],
      "type": "string"
    },
    "FilletTurnParam": {
      "description": "How two rounds turn where they meet at a sharp side edge on a face they share (the rounds along a boss's base at its upright edges, a tray's rim at its inside corners): auto (the default) mitres them, and sweeps a turn only where the mitre does not build; mitre runs them on to meet in a mitre; swept rounds the turn where it can, ending the rounds at the side edge and filling the corner with their section revolved about it, a torus, and mitres every turn it cannot sweep (unequal or variable rounds, a curved or tangent side edge, a side edge the ball cannot pass: a box's outside corner edge), so it is never refused where the mitre builds. With edge_radii, auto and mitre build the mitre. Matching ignores case.",
      "enum": [
        "auto",
        "mitre",
        "swept"
      ],
      "type": "string"
    },
    "FilletTypeParam": {
      "description": "The round's section: constant (the default; rolling_ball is an alias), chord (`radius` is the width across; alias chord_length), curvature (alias g2: curvature-continuous between planar faces along straight edges, `radius` the equivalent circular setback), variable (`radius` at the end nearest `start`, `radius2` at the other) two_distance (a tangent conic between `distance` and `distance2`), or spline (the radius a clamped B-spline from `start`: `radius`, then `radii`, over `knots`). Matching ignores case.",
      "enum": [
        "constant",
        "rolling_ball",
        "chord",
        "chord_length",
        "curvature",
        "g2",
        "variable",
        "spline",
        "two_distance"
      ],
      "type": "string"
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
    "SetbackParam": {
      "description": "A fillet corner set back.",
      "properties": {
        "distance": {
          "$ref": "#/$defs/LengthExpr",
          "description": "How far along each edge there the corner's patch starts."
        },
        "vertex": {
          "$ref": "#/$defs/Point3",
          "description": "A point at the corner's vertex."
        }
      },
      "required": [
        "vertex",
        "distance"
      ],
      "type": "object"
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
  "anyOf": [
    {
      "required": [
        "faces"
      ]
    },
    {
      "required": [
        "edges"
      ]
    }
  ],
  "description": "Round edges of a body: a constant radius by default, or a chord, a curvature-continuous\nsection, two face setbacks or a radius varying along each edge (`type`).",
  "else": {
    "required": [
      "radius"
    ]
  },
  "if": {
    "properties": {
      "type": {
        "pattern": "^[tT][wW][oO]_[dD][iI][sS][tT][aA][nN][cC][eE]$"
      }
    },
    "required": [
      "type"
    ]
  },
  "properties": {
    "body": {
      "default": null,
      "description": "The body whose edges the points pick. Default: each point is looked up on every placed\nbody, shown or hidden, and a point on edges of 2 bodies is refused, naming them.",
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
    "corner": {
      "anyOf": [
        {
          "$ref": "#/$defs/FilletCornerParam"
        },
        {
          "type": "null"
        }
      ]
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
      "description": "`type: two_distance`: the setback on the more upward-facing face."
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
      "description": "`type: two_distance`: the setback on the other face."
    },
    "edge_radii": {
      "description": "Each picked edge's own radius, one per edge in the order of `edges`, all rounded in one\nfillet (`radius` is then the nominal one, usually the first). Takes a constant, exact, rolling-corner,\nmitred round with `tangent_chain: false`.",
      "items": {
        "$ref": "#/$defs/LengthExpr"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "edges": {
      "anyOf": [
        {
          "$ref": "#/$defs/EdgeRefs"
        },
        {
          "type": "null"
        }
      ],
      "description": "The edges to round: a point on each, or `{body, index}`."
    },
    "faces": {
      "anyOf": [
        {
          "$ref": "#/$defs/FaceRefs"
        },
        {
          "type": "null"
        }
      ],
      "description": "Faces whose boundary edges are found again on replay."
    },
    "fit": {
      "anyOf": [
        {
          "$ref": "#/$defs/FilletFitParam"
        },
        {
          "type": "null"
        }
      ]
    },
    "flip": {
      "default": null,
      "description": "`type: two_distance`: swap which face gets each distance.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "knots": {
      "default": null,
      "description": "`type: spline`: the knot vector from 0 to 1, as many knots as all control radii, the\ndegree (1 to 3) and one more.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "mid": {
      "description": "`type: variable`: radii between the ends, each `[position, radius]`, the position between 0\nand 1 from the start end. At most 100 are read.",
      "items": {
        "maxItems": 2,
        "minItems": 2,
        "prefixItems": [
          {
            "format": "double",
            "type": "number"
          },
          {
            "$ref": "#/$defs/LengthExpr"
          }
        ],
        "type": "array"
      },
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
    "radii": {
      "description": "`type: spline`: the control radii after `radius`. At most 100 are read.",
      "items": {
        "$ref": "#/$defs/LengthExpr"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "radius": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The radius; the chord's width with `type: chord`, the equivalent circular setback with\n`type: curvature`, the start radius with `type: variable` or `spline`."
    },
    "radius2": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "`type: variable`: the radius at the end away from `start`; it or `radius` may be 0, where\nthe round closes to the corner."
    },
    "setbacks": {
      "description": "Corner setbacks: the corner at the vertex nearest each `vertex`, where every edge meeting it\nis rounded, starts its patch `distance` along each of those edges from the vertex, past\nwhere the rounds would meet. Constant-radius exact fillets only.",
      "items": {
        "$ref": "#/$defs/SetbackParam"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "smooth": {
      "default": null,
      "description": "`type: variable`: smooth instead of straight between the radii. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "start": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "`type: variable` or `spline`: a point near the end the radius starts from."
    },
    "tangent_chain": {
      "default": null,
      "description": "Round each picked edge's tangent chain with it. Default: true; false rounds exactly the\npicked edges.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "turn": {
      "anyOf": [
        {
          "$ref": "#/$defs/FilletTurnParam"
        },
        {
          "type": "null"
        }
      ]
    },
    "type": {
      "anyOf": [
        {
          "$ref": "#/$defs/FilletTypeParam"
        },
        {
          "type": "null"
        }
      ]
    }
  },
  "then": {
    "required": [
      "distance",
      "distance2"
    ]
  },
  "title": "FilletParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`solid.fillet\` returns: a feature command's reply, with the radii \`fit: reduce\` used.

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
| ` radii_applied ` | ` array \| null ` | No | With \`fit: reduce\` where it reduced the radius: each edge's radius. |  |
| ` radius_applied ` | ` number \| null ` | No | With \`fit: reduce\` where it reduced the radius: the smallest radius used. | format: ` "double" ` |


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

### Structure: ` radii_applied `

- ` Array item ` — [` AppliedRadius `](#output-json-schema-type-appliedradius)

### Structure: ` removed_bodies `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type AppliedRadius

` object `

The radius \`fit: reduce\` gave one edge.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` edge ` | ` array ` of (` number `) | Yes | A point on the edge. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` radius ` | ` number ` | Yes | The radius it was rounded at. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
    "AppliedRadius": {
      "description": "The radius `fit: reduce` gave one edge.",
      "properties": {
        "edge": {
          "description": "A point on the edge.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "radius": {
          "description": "The radius it was rounded at.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "edge",
        "radius"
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
  "description": "What `solid.fillet` returns: a feature command's reply, with the radii `fit: reduce` used.",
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
    "radii_applied": {
      "description": "With `fit: reduce` where it reduced the radius: each edge's radius.",
      "items": {
        "$ref": "#/$defs/AppliedRadius"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "radius_applied": {
      "description": "With `fit: reduce` where it reduced the radius: the smallest radius used.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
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
  "title": "FilletResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
edges: [[x,y,z] point on edge | {body, index}] ; radius: expr (required except with type: two_distance); tangent_chain?: bool (default true: each picked edge's tangent chain is rounded with it; false: exactly the picked edges); body?: the body the edges are on (without it, each point is looked up on every placed body, shown or hidden, and a point on edges of 2 bodies is refused, naming them); type?: constant|curvature (alias g2: curvature-continuous quintic between planar faces along straight edges, one planar end face at each end (including sloped ends); radius sets the equivalent circular setback, not constant curvature; exact fit only)|chord (radius is the width across)|two_distance (a tangent conic between two face setbacks)|variable (radius at the end nearest start, radius2 at the other; one end may be 0, where the round closes to the corner)|spline (the radius along the edge is a clamped B-spline from the end nearest start: radius is its first control radius, radii the rest, knots its knot vector from 0 to 1; one end may be 0); a variable or spline radius runs along each picked edge's whole tangent chain when tangent_chain is on and the chain has two ends (a chain that closes on itself takes the picked edge alone); distance?, distance2?: two positive setback expressions with type: two_distance; flip?: bool swaps their faces; radius2?; start?: [x,y,z]; radii?: [expr, …]; knots?: [number, …]; mid?: [[position 0…1 from start, radius expr], …] (variable radii between the ends); smooth?: bool (smooth instead of straight between the radii); corner?: rolling|g2 (rolling, the default: the corners where three blended edges meet are pieces of the rolling ball's sphere, tangent to each blend; a curvature round's corners are always g2 patches, between its own sections; g2: each corner where three or more rounded edges meet, and every edge there is rounded, is set back (1.5 × the radius along each edge unless `setbacks` names it) and filled with a patch meeting the rounds and the faces round it to the second order (curvature-continuous seams, clear of the points where a round's section ends on a face), constant-radius exact fillets only, refused where it cannot be built); setbacks?: [{vertex: [x,y,z], distance: expr}, …] (corner setbacks: the corner at the vertex nearest `vertex`, where every edge meeting it is rounded, starts its patch `distance` along each of those edges from the vertex, past where the rounds would meet (past the radius at a square corner), so the rounds blend through a larger patch; one distance for all of a corner's edges; constant-radius exact fillets only; with `corner: g2`, the G2 patch's corners); turn?: mitre|swept (where two rounds turn round a sharp, straight, convex side edge square to both on a plane, such as the rounds along a boss's base at its upright edges: mitre, the default, runs them on to meet in a mitre; swept ends them at the side edge and fills the corner with their section revolved about it, a torus; swept takes type: constant, corner: rolling, no setbacks and fit: exact or reduce, and is refused with the reason where the rounds are unequal or the side edge is concave, curved or tangent); fit?: exact|reduce|taper (exact, the default: a radius too large for the geometry around the edges is refused, naming the largest that fits; keep_edge is kept for older scripts: the same as exact; reduce: where it doesn't fit it is reduced to the largest that does, one radius for edges sharing a face; the smallest used is returned as `radius_applied`, each edge's as `radii_applied: [{edge: [x,y,z], radius}]`, and noted in the feature's warning; taper: along each straight edge between planar faces where it doesn't fit, the radius follows the room there as a smooth spline, down to 0 where a face closes to a point, noted in the feature's warning)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "fillet",
  "id": "solid.fillet",
  "label": "Fillet",
  "panel": "MODIFY",
  "params": "edges: [[x,y,z] point on edge | {body, index}] ; radius: expr (required except with type: two_distance); tangent_chain?: bool (default true: each picked edge's tangent chain is rounded with it; false: exactly the picked edges); body?: the body the edges are on (without it, each point is looked up on every placed body, shown or hidden, and a point on edges of 2 bodies is refused, naming them); type?: constant|curvature (alias g2: curvature-continuous quintic between planar faces along straight edges, one planar end face at each end (including sloped ends); radius sets the equivalent circular setback, not constant curvature; exact fit only)|chord (radius is the width across)|two_distance (a tangent conic between two face setbacks)|variable (radius at the end nearest start, radius2 at the other; one end may be 0, where the round closes to the corner)|spline (the radius along the edge is a clamped B-spline from the end nearest start: radius is its first control radius, radii the rest, knots its knot vector from 0 to 1; one end may be 0); a variable or spline radius runs along each picked edge's whole tangent chain when tangent_chain is on and the chain has two ends (a chain that closes on itself takes the picked edge alone); distance?, distance2?: two positive setback expressions with type: two_distance; flip?: bool swaps their faces; radius2?; start?: [x,y,z]; radii?: [expr, …]; knots?: [number, …]; mid?: [[position 0…1 from start, radius expr], …] (variable radii between the ends); smooth?: bool (smooth instead of straight between the radii); corner?: rolling|g2 (rolling, the default: the corners where three blended edges meet are pieces of the rolling ball's sphere, tangent to each blend; a curvature round's corners are always g2 patches, between its own sections; g2: each corner where three or more rounded edges meet, and every edge there is rounded, is set back (1.5 × the radius along each edge unless `setbacks` names it) and filled with a patch meeting the rounds and the faces round it to the second order (curvature-continuous seams, clear of the points where a round's section ends on a face), constant-radius exact fillets only, refused where it cannot be built); setbacks?: [{vertex: [x,y,z], distance: expr}, …] (corner setbacks: the corner at the vertex nearest `vertex`, where every edge meeting it is rounded, starts its patch `distance` along each of those edges from the vertex, past where the rounds would meet (past the radius at a square corner), so the rounds blend through a larger patch; one distance for all of a corner's edges; constant-radius exact fillets only; with `corner: g2`, the G2 patch's corners); turn?: mitre|swept (where two rounds turn round a sharp, straight, convex side edge square to both on a plane, such as the rounds along a boss's base at its upright edges: mitre, the default, runs them on to meet in a mitre; swept ends them at the side edge and fills the corner with their section revolved about it, a torus; swept takes type: constant, corner: rolling, no setbacks and fit: exact or reduce, and is refused with the reason where the rounds are unequal or the side edge is concave, curved or tangent); fit?: exact|reduce|taper (exact, the default: a radius too large for the geometry around the edges is refused, naming the largest that fits; keep_edge is kept for older scripts: the same as exact; reduce: where it doesn't fit it is reduced to the largest that does, one radius for edges sharing a face; the smallest used is returned as `radius_applied`, each edge's as `radii_applied: [{edge: [x,y,z], radius}]`, and noted in the feature's warning; taper: along each straight edge between planar faces where it doesn't fit, the radius follows the room there as a smooth spline, down to 0 where a face closes to a point, noted in the feature's warning)",
  "shortcut": "F",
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
| 0.61.0 (current) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/solid.fillet.md) | metadata changed | input: modified, output: modified |
| [0.56.0](../../0.56.0/commands/solid.fillet.md) | metadata changed | input: modified, output: modified |
| [0.54.1](../../0.54.1/commands/solid.fillet.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/solid.fillet.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/solid.fillet.md) | metadata changed | input: modified |
| [0.50.0](../../0.50.0/commands/solid.fillet.md) | unchanged | input: modified |
| [0.49.0](../../0.49.0/commands/solid.fillet.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/solid.fillet.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/solid.fillet.md) | unchanged | input: modified |
| [0.43.0](../../0.43.0/commands/solid.fillet.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/solid.fillet.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
