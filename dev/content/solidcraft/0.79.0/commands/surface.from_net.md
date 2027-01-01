{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "surface.from_net",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/surface.from_net.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/surface.from_net.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/surface.from_net.json)

## Input JSON Schema

Make a sheet of one face on a B-spline surface given as data: its control points, degrees, knots and weights. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` net ` | [` GivenNet `](#input-json-schema-type-givennet) | Yes |  |  |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |


### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type GivenNet

` object `

A B-spline surface as data: model.control\_net's reply as it prints, or its control\_points and degree with any of knots, distinct\_knots, weights and frame. Fields that describe the face it came from (version, body, face, face\_name, clamped, periodic, domain, ties, editable, trimmed, same\_sense) are read and left.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` control_points ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | control\_points\[i\]\[j\]: the point of u index i and v index j, in mm; at most 65536 in all. | maxItems: ` 16384 ` |
| ` degree ` | ` object ` | Yes |  |  |
| ` body ` | ` not specified ` | No |  |  |
| ` clamped ` | ` not specified ` | No |  |  |
| ` count ` | ` object \| null ` | No |  |  |
| ` distinct_knots ` | ` object \| null ` | No |  |  |
| ` domain ` | ` not specified ` | No |  |  |
| ` editable ` | ` not specified ` | No |  |  |
| ` face ` | ` not specified ` | No |  |  |
| ` face_name ` | ` not specified ` | No |  |  |
| ` frame ` | ` enum ` | No |  | default: ` "world" `; enum: ` ["world", "component", null] ` |
| ` knots ` | ` object \| null ` | No | Full knot vectors, count + degree + 1 each; left out: clamped uniform. |  |
| ` param_warnings ` | ` not specified ` | No |  |  |
| ` periodic ` | ` not specified ` | No |  |  |
| ` same_sense ` | ` boolean \| null ` | No |  |  |
| ` surface ` | ` enum ` | No |  | enum: ` ["spline", "rational_spline", null] ` |
| ` ties ` | ` not specified ` | No |  |  |
| ` trimmed ` | ` boolean \| null ` | No |  |  |
| ` version ` | ` not specified ` | No |  |  |
| ` weights ` | ` array \| null ` | No | Each point's weight, laid out as control\_points, for a rational surface. |  |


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
    "GivenNet": {
      "additionalProperties": false,
      "description": "A B-spline surface as data: model.control_net's reply as it prints, or its control_points and degree with any of knots, distinct_knots, weights and frame. Fields that describe the face it came from (version, body, face, face_name, clamped, periodic, domain, ties, editable, trimmed, same_sense) are read and left.",
      "properties": {
        "body": {},
        "clamped": {},
        "control_points": {
          "description": "control_points[i][j]: the point of u index i and v index j, in mm; at most 65536 in all.",
          "items": {
            "items": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "maxItems": 16384,
            "type": "array"
          },
          "maxItems": 16384,
          "type": "array"
        },
        "count": {
          "type": [
            "object",
            "null"
          ]
        },
        "degree": {
          "additionalProperties": false,
          "properties": {
            "u": {
              "maximum": 16,
              "minimum": 1,
              "type": "integer"
            },
            "v": {
              "maximum": 16,
              "minimum": 1,
              "type": "integer"
            }
          },
          "required": [
            "u",
            "v"
          ],
          "type": "object"
        },
        "distinct_knots": {
          "additionalProperties": false,
          "properties": {
            "u": {
              "items": {
                "additionalProperties": false,
                "properties": {
                  "multiplicity": {
                    "minimum": 1,
                    "type": "integer"
                  },
                  "value": {
                    "type": "number"
                  }
                },
                "required": [
                  "value",
                  "multiplicity"
                ],
                "type": "object"
              },
              "type": "array"
            },
            "v": {
              "items": {
                "additionalProperties": false,
                "properties": {
                  "multiplicity": {
                    "minimum": 1,
                    "type": "integer"
                  },
                  "value": {
                    "type": "number"
                  }
                },
                "required": [
                  "value",
                  "multiplicity"
                ],
                "type": "object"
              },
              "type": "array"
            }
          },
          "required": [
            "u",
            "v"
          ],
          "type": [
            "object",
            "null"
          ]
        },
        "domain": {},
        "editable": {},
        "face": {},
        "face_name": {},
        "frame": {
          "default": "world",
          "enum": [
            "world",
            "component",
            null
          ]
        },
        "knots": {
          "additionalProperties": false,
          "description": "Full knot vectors, count + degree + 1 each; left out: clamped uniform.",
          "properties": {
            "u": {
              "items": {
                "type": "number"
              },
              "maxItems": 16401,
              "type": "array"
            },
            "v": {
              "items": {
                "type": "number"
              },
              "maxItems": 16401,
              "type": "array"
            }
          },
          "required": [
            "u",
            "v"
          ],
          "type": [
            "object",
            "null"
          ]
        },
        "param_warnings": {},
        "periodic": {},
        "same_sense": {
          "type": [
            "boolean",
            "null"
          ]
        },
        "surface": {
          "enum": [
            "spline",
            "rational_spline",
            null
          ]
        },
        "ties": {},
        "trimmed": {
          "type": [
            "boolean",
            "null"
          ]
        },
        "version": {},
        "weights": {
          "description": "Each point's weight, laid out as control_points, for a rational surface.",
          "items": {
            "items": {
              "type": "number"
            },
            "type": "array"
          },
          "type": [
            "array",
            "null"
          ]
        }
      },
      "required": [
        "control_points",
        "degree"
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
  "description": "Make a sheet of one face on a B-spline surface given as data: its control points, degrees,\nknots and weights. One undo step.",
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
    "name": {
      "default": null,
      "description": "The feature's name in the timeline.",
      "type": [
        "string",
        "null"
      ]
    },
    "net": {
      "$ref": "#/$defs/GivenNet"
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
    }
  },
  "required": [
    "net"
  ],
  "title": "FromNetParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`surface.from\_net\` returns: \[\`FeatureResult\`\]'s fields, plus what the sheet is, read back from what was built.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area_mm2 ` | ` number \| null ` | Yes | The face's exact area, in mm²; null where the kernel gives none. | format: ` "double" ` |
| ` bodies ` | ` array ` of (` string `) | Yes | Every body after the feature. |  |
| ` body ` | ` string ` | Yes | The new sheet body. |  |
| ` changed_bodies ` | ` array ` of (` string `) | Yes | Bodies that were there before and now have other geometry. |  |
| ` clamped_input ` | [` Uv3 `](#output-json-schema-type-uv3) | Yes | Whether the knots given were not clamped at the domain's ends and were clamped by knot insertion (no refit): the face's net is then the clamped net of the same surface, up to the insertion's rounding. |  |
| ` closed ` | [` Uv3 `](#output-json-schema-type-uv3) | Yes | Whether the face closes on itself along u and along v (a seam edge used twice). |  |
| ` count ` | [` Uv `](#output-json-schema-type-uv) | Yes |  |  |
| ` creases ` | ` array ` of ([` NetCreaseReply `](#output-json-schema-type-netcreasereply)) | Yes | The face's creases. |  |
| ` created_bodies ` | ` array ` of (` string `) | Yes | The bodies the feature made. |  |
| ` degree ` | [` Uv `](#output-json-schema-type-uv) | Yes | The face's degrees, control-point counts and knots (after clamping). |  |
| ` edges ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` face_name ` | ` string \| null ` | Yes | Its face's persistent name (\`model.faces\`), when it has one. |  |
| ` faces ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` feature ` | ` integer ` | Yes | The new feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` frame ` | [` NetFrame `](#output-json-schema-type-netframe) | Yes | The frame the net was given in. |  |
| ` kink_findings ` | ` integer ` | Yes | How many of the body check's findings are kinks (allowed). | minimum: ` 0 `; format: ` "uint" ` |
| ` knots ` | [` Uv2 `](#output-json-schema-type-uv2) | Yes |  |  |
| ` ms ` | ` number \| null ` | Yes | How long the feature took to evaluate, in milliseconds; \`null\` when that is not known (its result was taken from a design file that keeps no times, and not evaluated since). | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` poles ` | ` array ` of (` string `) | Yes | The sides of the face's box collapsed to a point (\`u\_min\`, \`u\_max\`, \`v\_min\`, \`v\_max\`). |  |
| ` removed_bodies ` | ` array ` of (` string `) | Yes | Bodies that are gone. |  |
| ` surface ` | [` NetSurface `](#output-json-schema-type-netsurface) | Yes |  |  |
| ` vertices ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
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

### Structure: ` creases `

- ` Array item ` — [` NetCreaseReply `](#output-json-schema-type-netcreasereply)

### Structure: ` created_bodies `

- ` Array item ` — ` string `

### Structure: ` notice `

- ` anyOf 1 ` — [` FeatureNotice `](#output-json-schema-type-featurenotice)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` picks `

- ` Array item ` — [` PickedEdge `](#output-json-schema-type-pickededge)

### Structure: ` poles `

- ` Array item ` — ` string `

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


#### Output JSON Schema type NetCreaseReply

` object `

An interior knot repeated \`degree\` times or more: the surface may be only position-continuous across it (a crease).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` direction ` | ` string ` | Yes | \`u\` or \`v\`. |  |
| ` multiplicity ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` value ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type NetFrame

` "world" ` \| ` "component" `

Which frame the control points are given in.

- ` oneOf 1 ` — ` "world" `: Where the body is placed in the assembly.
- ` oneOf 2 ` — ` "component" `: The body's own component's frame, as it is modelled.

#### Output JSON Schema type NetSurface

` "spline" ` \| ` "rational_spline" `

The kind of B-spline surface a net places.

- ` oneOf 1 ` — ` "spline" `: Every weight 1.
- ` oneOf 2 ` — ` "rational_spline" `: Weighted points (\`weights\`).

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


#### Output JSON Schema type Uv

` object `

One value for u and one for v.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` u ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` v ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Uv2

` object `

One value for u and one for v.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` u ` | ` array ` of (` number `) | Yes |  |  |
| ` v ` | ` array ` of (` number `) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Uv3

` object `

One value for u and one for v.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` u ` | ` boolean ` | Yes |  |  |
| ` v ` | ` boolean ` | Yes |  |  |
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
    "NetCreaseReply": {
      "description": "An interior knot repeated `degree` times or more: the surface may be only\nposition-continuous across it (a crease).",
      "properties": {
        "direction": {
          "description": "`u` or `v`.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "multiplicity": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "value": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "direction",
        "value",
        "multiplicity"
      ],
      "type": "object"
    },
    "NetFrame": {
      "description": "Which frame the control points are given in.",
      "oneOf": [
        {
          "const": "world",
          "description": "Where the body is placed in the assembly.",
          "type": "string"
        },
        {
          "const": "component",
          "description": "The body's own component's frame, as it is modelled.",
          "type": "string"
        }
      ]
    },
    "NetSurface": {
      "description": "The kind of B-spline surface a net places.",
      "oneOf": [
        {
          "const": "spline",
          "description": "Every weight 1.",
          "type": "string"
        },
        {
          "const": "rational_spline",
          "description": "Weighted points (`weights`).",
          "type": "string"
        }
      ]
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
    "Uv": {
      "description": "One value for u and one for v.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "u": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "v": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "u",
        "v"
      ],
      "type": "object"
    },
    "Uv2": {
      "description": "One value for u and one for v.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "u": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": "array"
        },
        "v": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": "array"
        }
      },
      "required": [
        "u",
        "v"
      ],
      "type": "object"
    },
    "Uv3": {
      "description": "One value for u and one for v.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "u": {
          "type": "boolean"
        },
        "v": {
          "type": "boolean"
        }
      },
      "required": [
        "u",
        "v"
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
  "description": "What `surface.from_net` returns: [`FeatureResult`]'s fields, plus what the sheet is, read back\nfrom what was built.",
  "properties": {
    "area_mm2": {
      "description": "The face's exact area, in mm²; null where the kernel gives none.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "bodies": {
      "description": "Every body after the feature.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "body": {
      "description": "The new sheet body.",
      "type": "string"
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
    "clamped_input": {
      "$ref": "#/$defs/Uv3",
      "description": "Whether the knots given were not clamped at the domain's ends and were clamped by knot\ninsertion (no refit): the face's net is then the clamped net of the same surface, up to\nthe insertion's rounding."
    },
    "closed": {
      "$ref": "#/$defs/Uv3",
      "description": "Whether the face closes on itself along u and along v (a seam edge used twice)."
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
    "count": {
      "$ref": "#/$defs/Uv"
    },
    "creases": {
      "description": "The face's creases.",
      "items": {
        "$ref": "#/$defs/NetCreaseReply"
      },
      "type": "array"
    },
    "created_bodies": {
      "description": "The bodies the feature made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "degree": {
      "$ref": "#/$defs/Uv",
      "description": "The face's degrees, control-point counts and knots (after clamping)."
    },
    "edges": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "error": {
      "description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.",
      "type": [
        "string",
        "null"
      ]
    },
    "face_name": {
      "description": "Its face's persistent name (`model.faces`), when it has one.",
      "type": [
        "string",
        "null"
      ]
    },
    "faces": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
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
    "frame": {
      "$ref": "#/$defs/NetFrame",
      "description": "The frame the net was given in."
    },
    "kink_findings": {
      "description": "How many of the body check's findings are kinks (allowed).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "knots": {
      "$ref": "#/$defs/Uv2"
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
    "poles": {
      "description": "The sides of the face's box collapsed to a point (`u_min`, `u_max`, `v_min`, `v_max`).",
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
    "sides": {
      "description": "A boundary surface's sides with g1 or g2, `u` before `v`: how the surface meets the faces\nbeside each. Left out by every other feature, and where no side has either.",
      "items": {
        "$ref": "#/$defs/BoundarySide"
      },
      "type": "array"
    },
    "surface": {
      "$ref": "#/$defs/NetSurface"
    },
    "vertices": {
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
    "body",
    "face_name",
    "surface",
    "degree",
    "count",
    "knots",
    "clamped_input",
    "closed",
    "poles",
    "creases",
    "kink_findings",
    "faces",
    "edges",
    "vertices",
    "area_mm2",
    "frame"
  ],
  "title": "FromNetResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
net: model.control_net's reply as it prints, or {control_points: [[[x,y,z], …], …] (control_points[i][j] the point of u index i and v index j, mm; at most 65536 in all and 16384 along u or v), degree: {u, v} (1…16), knots?: {u: […], v: […]} (count + degree + 1 each; left out: clamped uniform), distinct_knots?: {u: [{value, multiplicity}], v: […]}, weights?: [[w, …], …] (laid out as the points: a rational surface), frame?: world (default) | component}; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab). Makes a sheet body of one face on that surface over its whole parameter box: a polynomial net's points and knots, as stored in the active component's frame, are the face's bit for bit, a rational one's stored as x·w (one rounding each); unclamped knots are clamped first by knot insertion, no refit (clamped_input). The sheet faces ∂S/∂u × ∂S/∂v. A crease (an interior knot repeated degree times) is allowed and reported. The net is data, not expressions: it does not follow parameters. Refused with a code: too_many_points, count, degree, knot_count, knots, empty_domain, point (not finite or past 1e9 mm), weight, ragged, knots_too_close, split_knot, knots_disagree (knots and distinct_knots, count or surface not agreeing with the net), net (a field no net has, or of the wrong type), degenerate, internal_pole, invalid_sheet (the body check, which also refuses a net that doubles back on itself). → the feature's result, plus body, face_name, surface, degree {u,v}, count {u,v}, knots {u,v}, clamped_input {u,v}, closed {u,v}, poles [u_min|u_max|v_min|v_max], creases [{direction, value, multiplicity}], kink_findings, faces, edges, vertices, area_mm2, frame
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_fair",
  "id": "surface.from_net",
  "label": "Surface from Net",
  "panel": "",
  "params": "net: model.control_net's reply as it prints, or {control_points: [[[x,y,z], …], …] (control_points[i][j] the point of u index i and v index j, mm; at most 65536 in all and 16384 along u or v), degree: {u, v} (1…16), knots?: {u: […], v: […]} (count + degree + 1 each; left out: clamped uniform), distinct_knots?: {u: [{value, multiplicity}], v: […]}, weights?: [[w, …], …] (laid out as the points: a rational surface), frame?: world (default) | component}; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab). Makes a sheet body of one face on that surface over its whole parameter box: a polynomial net's points and knots, as stored in the active component's frame, are the face's bit for bit, a rational one's stored as x·w (one rounding each); unclamped knots are clamped first by knot insertion, no refit (clamped_input). The sheet faces ∂S/∂u × ∂S/∂v. A crease (an interior knot repeated degree times) is allowed and reported. The net is data, not expressions: it does not follow parameters. Refused with a code: too_many_points, count, degree, knot_count, knots, empty_domain, point (not finite or past 1e9 mm), weight, ragged, knots_too_close, split_knot, knots_disagree (knots and distinct_knots, count or surface not agreeing with the net), net (a field no net has, or of the wrong type), degenerate, internal_pole, invalid_sheet (the body check, which also refuses a net that doubles back on itself). → the feature's result, plus body, face_name, surface, degree {u,v}, count {u,v}, knots {u,v}, clamped_input {u,v}, closed {u,v}, poles [u_min|u_max|v_min|v_max], creases [{direction, value, multiplicity}], kink_findings, faces, edges, vertices, area_mm2, frame",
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
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
