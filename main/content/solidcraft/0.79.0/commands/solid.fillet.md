{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "solid.fillet",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/solid.fillet.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/solid.fillet.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/solid.fillet.json)

## Input JSON Schema

Round edges of a body: a constant radius by default, or a chord, a curvature-continuous section, two face setbacks or a radius varying along each edge (\`type\`).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` after ` | [` IdOrName `](#input-json-schema-type-idorname) \| ` null ` | No | The feature, by id or name, that the fillet goes right after in the timeline. The edges are picked on the bodies as they were right after it, and the history marker stays after the same features. Not past the history marker. Default: at the history marker. |  |
| ` allow_errors ` | ` boolean \| null ` | No | With \`after\`: make the fillet even when a later feature that worked fails; the reply's \`broken\` lists them. Default: false, the fillet is refused. | default: ` null ` |
| ` between_faces ` | ` array \| null ` | No | Round only the edges shared by two faces on one solid, saving those edges. If a single straight Chamfer separates two planar faces, replace its bevel with a constant, exact round instead. This saves both faces and the bevel. Omit \`faces\`, \`edges\` and \`edge\_radii\`. Tangent propagation must be off. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` body ` | ` string \| null ` | No | The body whose edges the points pick. Default: each point is looked up on every placed body, shown or hidden, and a point on edges of 2 bodies is refused, naming them. | default: ` null ` |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` corner ` | [` FilletCornerParam `](#input-json-schema-type-filletcornerparam) \| ` null ` | No |  |  |
| ` distance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | \`type: two\_distance\`: the setback on the more upward-facing face. |  |
| ` distance2 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | \`type: two\_distance\`: the setback on the other face. |  |
| ` edge_radii ` | ` array \| null ` | No | Each picked edge's own radius, one per edge in the order of \`edges\`, all rounded in one fillet (\`radius\` is then the nominal one, usually the first). Takes a constant, exact, rolling-corner, mitred round with \`tangent\_chain: false\`. |  |
| ` edges ` | [` EdgeRefs `](#input-json-schema-type-edgerefs) \| ` null ` | No | The edges to round: a point on each, or \`\{body, index\}\`. |  |
| ` faces ` | [` FaceRefs `](#input-json-schema-type-facerefs) \| ` null ` | No | With \`type: full\_round\`, pick three flat faces of one prism in order. Pick a side, the end to round and the parallel side. Other types round each face's eligible boundary edges, found again on replay. |  |
| ` fit ` | [` FilletFitParam `](#input-json-schema-type-filletfitparam) \| ` null ` | No |  |  |
| ` flip ` | ` boolean \| null ` | No | \`type: two\_distance\`: swap which face gets each distance. | default: ` null ` |
| ` knots ` | ` array \| null ` | No | \`type: spline\`: the knot vector from 0 to 1, as many knots as all control radii, the degree (1 to 3) and one more. | default: ` null ` |
| ` mid ` | ` array \| null ` | No | \`type: variable\`: radii between the ends, each \`\[position, radius\]\`, the position between 0 and 1 from the start end. At most 100 are read. |  |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` overflow ` | [` FilletOverflowParam `](#input-json-schema-type-filletoverflowparam) \| ` null ` | No |  |  |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` radii ` | ` array \| null ` | No | \`type: spline\`: the control radii after \`radius\`. At most 100 are read. |  |
| ` radius ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The radius; the chord's width with \`type: chord\`, the equivalent circular setback with \`type: curvature\`, the start radius with \`type: variable\` or \`spline\`. Omit for a full round. |  |
| ` radius2 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | \`type: variable\`: the radius at the end away from \`start\`; it or \`radius\` may be 0, where the round closes to the corner. |  |
| ` setbacks ` | ` array \| null ` | No | Corner setbacks: the corner at the vertex nearest each \`vertex\`, where every edge meeting it is rounded, starts its patch \`distance\` along each of those edges from the vertex, past where the rounds would meet. Constant-radius exact fillets only. |  |
| ` smooth ` | ` boolean \| null ` | No | \`type: variable\`: smooth instead of straight between the radii. Default: false. | default: ` null ` |
| ` start ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | \`type: variable\` or \`spline\`: a point near the end the radius starts from. |  |
| ` tangent_chain ` | ` boolean \| null ` | No | Round each picked edge's tangent chain with it. Defaults to true except with \`between\_faces\`, which requires tangent propagation off. | default: ` null ` |
| ` turn ` | [` FilletTurnParam `](#input-json-schema-type-filletturnparam) \| ` null ` | No |  |  |
| ` type ` | [` FilletTypeParam `](#input-json-schema-type-fillettypeparam) \| ` null ` | No |  |  |


### Structure: ` after `

- ` anyOf 1 ` — [` IdOrName `](#input-json-schema-type-idorname)
- ` anyOf 2 ` — ` null `

### Structure: ` between_faces `

- ` Array item ` — [` FaceRef `](#input-json-schema-type-faceref)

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

### Structure: ` overflow `

- ` anyOf 1 ` — [` FilletOverflowParam `](#input-json-schema-type-filletoverflowparam)
- ` anyOf 2 ` — ` null `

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

The edges, 1 to 4096. minItems: ` 1 `; maxItems: ` 4096 `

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

The faces, 1 to 4096. minItems: ` 1 `; maxItems: ` 4096 `

- ` Array item ` — [` FaceRef `](#input-json-schema-type-faceref)

#### Input JSON Schema type FilletCornerParam

` string `

What fills a corner where three rounded edges meet: rolling (the default), the rolling ball's sphere, or g2, a set-back patch meeting the rounds to the second order (type: constant, fit: exact only). Matching ignores case. enum: ` ["rolling", "g2"] `


#### Input JSON Schema type FilletFitParam

` string `

What a radius too large for the geometry around the edges does: exact (the default) refuses it naming the largest that fits, reduce reduces it where it doesn't fit, taper follows the room along straight edges between planar faces; keep\_edge is kept for older scripts and is the same as exact. reduce and taper take type: constant. Matching ignores case. enum: ` ["exact", "reduce", "taper", "keep_edge"] `


#### Input JSON Schema type FilletOverflowParam

` string `

What a round bigger than a face beside its edge does at that face's far edge: keep\_edges (the default for a new fillet) ends the round on that edge, so the edge and the face beyond it stay where they are; roll\_past rolls the round past the edge on the face continued and swallows it, as fillets were built before the option (and as a fillet in a design saved without it rebuilds). Applies to a lone constant round; other fillets roll past. Matching ignores case. enum: ` ["keep_edges", "roll_past"] `


#### Input JSON Schema type FilletTurnParam

` string `

How two rounds turn where they meet at a sharp side edge on a face they share (the rounds along a boss's base at its upright edges, a tray's rim at its inside corners): auto (the default) mitres them, and sweeps a turn only where the mitre does not build; mitre runs them on to meet in a mitre; swept rounds the turn where it can, ending the rounds at the side edge and filling the corner with their section revolved about it, a torus, and mitres every turn it cannot sweep (unequal or variable rounds, a curved or tangent side edge, a side edge the ball cannot pass: a box's outside corner edge), so it is never refused where the mitre builds. With edge\_radii, auto and mitre build the mitre. Matching ignores case. enum: ` ["auto", "mitre", "swept"] `


#### Input JSON Schema type FilletTypeParam

` string `

The round's section: constant (the default; rolling\_ball is an alias), chord (\`radius\` is the width across; alias chord\_length), curvature (alias g2: matches the curvature of both faces, including along a closed spline edge or between lofted spline faces, \`radius\` sets the equivalent circular setback), full\_round (three planes, automatic radius), variable (\`radius\` at the end nearest \`start\`, \`radius2\` at the other), two\_distance (a tangent conic between \`distance\` and \`distance2\`), or spline (the radius a clamped B-spline from \`start\`: \`radius\`, then \`radii\`, over \`knots\`). Matching ignores case. enum: ` ["constant", "rolling_ball", "chord", "chord_length", "curvature", "g2", "variable", "spline", "two_distance", "full_round"] `


#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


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
      "description": "The edges, 1 to 4096.",
      "items": {
        "$ref": "#/$defs/EdgeRef"
      },
      "maxItems": 4096,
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
      "description": "The faces, 1 to 4096.",
      "items": {
        "$ref": "#/$defs/FaceRef"
      },
      "maxItems": 4096,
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
    "FilletOverflowParam": {
      "description": "What a round bigger than a face beside its edge does at that face's far edge: keep_edges (the default for a new fillet) ends the round on that edge, so the edge and the face beyond it stay where they are; roll_past rolls the round past the edge on the face continued and swallows it, as fillets were built before the option (and as a fillet in a design saved without it rebuilds). Applies to a lone constant round; other fillets roll past. Matching ignores case.",
      "enum": [
        "keep_edges",
        "roll_past"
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
      "description": "The round's section: constant (the default; rolling_ball is an alias), chord (`radius` is the width across; alias chord_length), curvature (alias g2: matches the curvature of both faces, including along a closed spline edge or between lofted spline faces, `radius` sets the equivalent circular setback), full_round (three planes, automatic radius), variable (`radius` at the end nearest `start`, `radius2` at the other), two_distance (a tangent conic between `distance` and `distance2`), or spline (the radius a clamped B-spline from `start`: `radius`, then `radii`, over `knots`). Matching ignores case.",
      "enum": [
        "constant",
        "rolling_ball",
        "chord",
        "chord_length",
        "curvature",
        "g2",
        "variable",
        "spline",
        "two_distance",
        "full_round"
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
    },
    {
      "required": [
        "between_faces"
      ]
    }
  ],
  "description": "Round edges of a body: a constant radius by default, or a chord, a curvature-continuous\nsection, two face setbacks or a radius varying along each edge (`type`).",
  "else": {
    "else": {
      "required": [
        "radius"
      ]
    },
    "if": {
      "properties": {
        "type": {
          "pattern": "^[fF][uU][lL][lL]_[rR][oO][uU][nN][dD]$"
        }
      },
      "required": [
        "type"
      ]
    },
    "then": {
      "not": {
        "anyOf": [
          {
            "required": [
              "edges"
            ]
          },
          {
            "required": [
              "between_faces"
            ]
          },
          {
            "required": [
              "radius"
            ]
          },
          {
            "required": [
              "distance"
            ]
          },
          {
            "required": [
              "distance2"
            ]
          },
          {
            "required": [
              "flip"
            ]
          },
          {
            "required": [
              "tangent_chain"
            ]
          },
          {
            "required": [
              "edge_radii"
            ]
          },
          {
            "required": [
              "radius2"
            ]
          },
          {
            "required": [
              "start"
            ]
          },
          {
            "required": [
              "mid"
            ]
          },
          {
            "required": [
              "smooth"
            ]
          },
          {
            "required": [
              "radii"
            ]
          },
          {
            "required": [
              "knots"
            ]
          },
          {
            "required": [
              "fit"
            ]
          },
          {
            "required": [
              "corner"
            ]
          },
          {
            "required": [
              "setbacks"
            ]
          },
          {
            "required": [
              "turn"
            ]
          },
          {
            "required": [
              "overflow"
            ]
          }
        ]
      },
      "properties": {
        "faces": {
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "faces"
      ]
    }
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
  "not": {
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
      },
      {
        "required": [
          "edge_radii"
        ]
      }
    ],
    "required": [
      "between_faces"
    ]
  },
  "properties": {
    "after": {
      "anyOf": [
        {
          "$ref": "#/$defs/IdOrName"
        },
        {
          "type": "null"
        }
      ],
      "description": "The feature, by id or name, that the fillet goes right after in the timeline. The edges\nare picked on the bodies as they were right after it, and the history marker stays after\nthe same features. Not past the history marker. Default: at the history marker."
    },
    "allow_errors": {
      "default": null,
      "description": "With `after`: make the fillet even when a later feature that worked fails; the reply's\n`broken` lists them. Default: false, the fillet is refused.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "between_faces": {
      "description": "Round only the edges shared by two faces on one solid, saving those edges. If a\nsingle straight Chamfer separates two planar faces, replace its bevel with a\nconstant, exact round instead. This saves both faces and the bevel.\nOmit `faces`, `edges` and `edge_radii`. Tangent propagation must be off.",
      "items": {
        "$ref": "#/$defs/FaceRef"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": [
        "array",
        "null"
      ]
    },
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
      "description": "With `type: full_round`, pick three flat faces of one prism in order. Pick a side,\nthe end to round and the parallel side. Other types round each face's eligible boundary\nedges, found again on replay."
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
    "overflow": {
      "anyOf": [
        {
          "$ref": "#/$defs/FilletOverflowParam"
        },
        {
          "type": "null"
        }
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
      "description": "The radius; the chord's width with `type: chord`, the equivalent circular setback with\n`type: curvature`, the start radius with `type: variable` or `spline`. Omit for a full round."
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
      "description": "Round each picked edge's tangent chain with it. Defaults to true except with `between_faces`,\nwhich requires tangent propagation off.",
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

What \`solid.fillet\` returns: a feature command's reply, with any automatically chosen radii.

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
| ` radii_applied ` | ` array \| null ` | No | The radius of each edge in a full round or a reduced fillet. |  |
| ` radius_applied ` | ` number \| null ` | No | The automatic full round radius, or the smallest radius used by \`fit: reduce\` if reduced. | format: ` "double" ` |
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

### Structure: ` radii_applied `

- ` Array item ` — [` AppliedRadius `](#output-json-schema-type-appliedradius)

### Structure: ` removed_bodies `

- ` Array item ` — ` string `

### Structure: ` sides `

- ` Array item ` — [` BoundarySide `](#output-json-schema-type-boundaryside)

### Referenced types

#### Output JSON Schema type AppliedRadius

` object `

The radius applied to one edge.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` edge ` | ` array ` of (` number `) | Yes | A point on the edge. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` radius ` | ` number ` | Yes | The radius it was rounded at. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
    "AppliedRadius": {
      "description": "The radius applied to one edge.",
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
  "description": "What `solid.fillet` returns: a feature command's reply, with any automatically chosen radii.",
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
    "radii_applied": {
      "description": "The radius of each edge in a full round or a reduced fillet.",
      "items": {
        "$ref": "#/$defs/AppliedRadius"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "radius_applied": {
      "description": "The automatic full round radius, or the smallest radius used by `fit: reduce` if reduced.",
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
  "title": "FilletResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
edges?: [[x,y,z] point on edge | {body, index}], faces?: [point or face name] (round each face's boundary edges); between_faces?: [point or face name, point or face name] (pick two faces of one solid without faces, edges, edge_radii or tangent_chain: true. Saves shared edges, or replaces one straight chamfer between flat faces with a constant exact round and saves the supports and chamfer); radius: expr (required except with type: two_distance or full_round); type: full_round takes three flat faces on one solid in order: side, end to round, parallel side. The sides set the radius. Omit edges, between_faces and all size and edge options; tangent_chain?: bool (omit for full_round, default false with between_faces, true otherwise: each picked edge's tangent chain is rounded with it; false: exactly the picked edges); body?: the body the edges are on (without it, each point is looked up on every placed body, shown or hidden, and a point on edges of 2 bodies is refused, naming them); type?: constant|curvature (alias g2: matches the curvature of both faces, including along a closed spline edge or between lofted spline faces, with the same section area as a circular round between planes. The radius sets the equivalent circular setback. Exact fit only)|chord (radius is the width across)|two_distance (a tangent conic between two face setbacks)|variable (radius at the end nearest start, radius2 at the other; one end may be 0, where the round closes to the corner)|spline (the radius along the edge is a clamped B-spline from the end nearest start: radius is its first control radius, radii the rest, knots its knot vector from 0 to 1; one end may be 0); a variable or spline radius runs along each picked edge's whole tangent chain when tangent_chain is on and the chain has two ends (a chain that closes on itself takes the picked edge alone); distance?, distance2?: two positive setback expressions with type: two_distance; flip?: bool swaps their faces; radius2?; start?: [x,y,z]; radii?: [expr, …]; knots?: [number, …]; mid?: [[position 0…1 from start, radius expr], …] (variable radii between the ends); smooth?: bool (smooth instead of straight between the radii); corner?: rolling|g2 (rolling, the default: the corners where three blended edges meet are pieces of the rolling ball's sphere, tangent to each blend; a curvature round's corners are always g2 patches, between its own sections; g2: each corner where three or more rounded edges meet, and every edge there is rounded, is set back (1.5 × the radius along each edge unless `setbacks` names it) and filled with a patch meeting the rounds and the faces round it to the second order (curvature-continuous seams, clear of the points where a round's section ends on a face), constant-radius exact fillets only, refused where it cannot be built); setbacks?: [{vertex: [x,y,z], distance: expr}, …] (corner setbacks: the corner at the vertex nearest `vertex`, where every edge meeting it is rounded, starts its patch `distance` along each of those edges from the vertex, past where the rounds would meet (past the radius at a square corner), so the rounds blend through a larger patch; one distance for all of a corner's edges; constant-radius exact fillets only; with `corner: g2`, the G2 patch's corners); turn?: mitre|swept (where two rounds turn round a sharp, straight, convex side edge square to both on a plane, such as the rounds along a boss's base at its upright edges: mitre, the default, runs them on to meet in a mitre; swept ends them at the side edge and fills the corner with their section revolved about it, a torus; swept takes type: constant, corner: rolling, no setbacks and fit: exact or reduce, and is refused with the reason where the rounds are unequal or the side edge is concave, curved or tangent); fit?: exact|reduce|taper (exact, the default: a radius too large for the geometry around the edges is refused, naming the largest that fits; keep_edge is kept for older scripts: the same as exact; reduce: where it doesn't fit it is reduced to the largest that does, one radius for edges sharing a face; the smallest used is returned as `radius_applied`, each edge's as `radii_applied: [{edge: [x,y,z], radius}]`, and noted in the feature's warning; taper: along each straight edge between planar faces where it doesn't fit, the radius follows the room there as a smooth spline, down to 0 where a face closes to a point, noted in the feature's warning); after?: feature id|name (the feature goes right after that one in the timeline: its edges are picked on the bodies as they were there, the later features are built again, and the history marker stays after the same features; one undo step; not past the marker; refused when a later feature that worked would fail, unless allow_errors?: bool (default false): then made, and broken: [{feature, error}] lists the features it broke); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "fillet",
  "id": "solid.fillet",
  "label": "Fillet",
  "panel": "MODIFY",
  "params": "edges?: [[x,y,z] point on edge | {body, index}], faces?: [point or face name] (round each face's boundary edges); between_faces?: [point or face name, point or face name] (pick two faces of one solid without faces, edges, edge_radii or tangent_chain: true. Saves shared edges, or replaces one straight chamfer between flat faces with a constant exact round and saves the supports and chamfer); radius: expr (required except with type: two_distance or full_round); type: full_round takes three flat faces on one solid in order: side, end to round, parallel side. The sides set the radius. Omit edges, between_faces and all size and edge options; tangent_chain?: bool (omit for full_round, default false with between_faces, true otherwise: each picked edge's tangent chain is rounded with it; false: exactly the picked edges); body?: the body the edges are on (without it, each point is looked up on every placed body, shown or hidden, and a point on edges of 2 bodies is refused, naming them); type?: constant|curvature (alias g2: matches the curvature of both faces, including along a closed spline edge or between lofted spline faces, with the same section area as a circular round between planes. The radius sets the equivalent circular setback. Exact fit only)|chord (radius is the width across)|two_distance (a tangent conic between two face setbacks)|variable (radius at the end nearest start, radius2 at the other; one end may be 0, where the round closes to the corner)|spline (the radius along the edge is a clamped B-spline from the end nearest start: radius is its first control radius, radii the rest, knots its knot vector from 0 to 1; one end may be 0); a variable or spline radius runs along each picked edge's whole tangent chain when tangent_chain is on and the chain has two ends (a chain that closes on itself takes the picked edge alone); distance?, distance2?: two positive setback expressions with type: two_distance; flip?: bool swaps their faces; radius2?; start?: [x,y,z]; radii?: [expr, …]; knots?: [number, …]; mid?: [[position 0…1 from start, radius expr], …] (variable radii between the ends); smooth?: bool (smooth instead of straight between the radii); corner?: rolling|g2 (rolling, the default: the corners where three blended edges meet are pieces of the rolling ball's sphere, tangent to each blend; a curvature round's corners are always g2 patches, between its own sections; g2: each corner where three or more rounded edges meet, and every edge there is rounded, is set back (1.5 × the radius along each edge unless `setbacks` names it) and filled with a patch meeting the rounds and the faces round it to the second order (curvature-continuous seams, clear of the points where a round's section ends on a face), constant-radius exact fillets only, refused where it cannot be built); setbacks?: [{vertex: [x,y,z], distance: expr}, …] (corner setbacks: the corner at the vertex nearest `vertex`, where every edge meeting it is rounded, starts its patch `distance` along each of those edges from the vertex, past where the rounds would meet (past the radius at a square corner), so the rounds blend through a larger patch; one distance for all of a corner's edges; constant-radius exact fillets only; with `corner: g2`, the G2 patch's corners); turn?: mitre|swept (where two rounds turn round a sharp, straight, convex side edge square to both on a plane, such as the rounds along a boss's base at its upright edges: mitre, the default, runs them on to meet in a mitre; swept ends them at the side edge and fills the corner with their section revolved about it, a torus; swept takes type: constant, corner: rolling, no setbacks and fit: exact or reduce, and is refused with the reason where the rounds are unequal or the side edge is concave, curved or tangent); fit?: exact|reduce|taper (exact, the default: a radius too large for the geometry around the edges is refused, naming the largest that fits; keep_edge is kept for older scripts: the same as exact; reduce: where it doesn't fit it is reduced to the largest that does, one radius for edges sharing a face; the smallest used is returned as `radius_applied`, each edge's as `radii_applied: [{edge: [x,y,z], radius}]`, and noted in the feature's warning; taper: along each straight edge between planar faces where it doesn't fit, the radius follows the room there as a smooth spline, down to 0 where a face closes to a point, noted in the feature's warning); after?: feature id|name (the feature goes right after that one in the timeline: its edges are picked on the bodies as they were there, the later features are built again, and the history marker stays after the same features; one undo step; not past the marker; refused when a later feature that worked would fail, unless allow_errors?: bool (default false): then made, and broken: [{feature, error}] lists the features it broke); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
  "ribbon": [
    {
      "group": "Modify",
      "in_menu": false,
      "label": "Fillet",
      "tab": "Model"
    },
    {
      "group": "Modify",
      "in_menu": false,
      "label": "Fillet",
      "tab": "Sheet Metal"
    }
  ],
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
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | metadata changed | input: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | input: modified, output: modified |
| 0.56.0 | metadata changed | input: modified, output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: modified |
| 0.50.0 | unchanged | input: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | input: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
