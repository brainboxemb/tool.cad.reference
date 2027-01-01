{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "surface.tspline.fill",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/surface.tspline.fill.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/surface.tspline.fill.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/surface.tspline.fill.json)

## Input JSON Schema

Fill an opening with a T-spline Surface.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` edges ` | ` array ` of ([` Point3 `](#input-json-schema-type-point3)) | Yes | World points on the edges round the opening, one or more per edge, in any order: each picks the edge it lies on, kept by its persistent name. The edges must close loops round one opening of one body (open edges of a sheet, or a solid's edges round a pocket or a hole): its rim and any holes in it, told apart by how the loops nest. | minItems: ` 1 `; maxItems: ` 10000 ` |
| ` body ` | ` string \| null ` | No | The body whose edges they are (default: the body with an edge at the points). | default: ` null ` |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` corners ` | ` array \| null ` | No | Marks on the rim's edges, each made a vertex of the layout: \`corner\` (a corner of the layout; where the rim runs on smoothly, a turn of the grid: four on a round hole give a symmetric O-grid) or \`straight\` (a corner of the rim made straight). | maxItems: ` 10000 ` |
| ` degree ` | ` integer \| null ` | No | The cage's degree: 3 (default, smooth) or 1 (flat squares, touch only). | default: ` null `; minimum: ` 0 `; format: ` "uint" ` |
| ` join ` | ` boolean \| null ` | No | Sew the fill into the body (default true): a lid on a solid's pocket fills the pocket. False keeps the fill a body of its own. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` order ` | ` enum ` | No | How the fill meets the faces beside the rim (default g1, tangent; g0 for a linear cage). | default: ` null `; enum: ` ["g0", "g1", "g2", null] ` |
| ` orders ` | ` array \| null ` | No | Edges of the rim with their own continuity; the fill eases from one to the next over about one cage square. | maxItems: ` 10000 ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` spans ` | ` integer \| null ` | No | The cage squares along each side of a region, 2 to 16 (default 2): more follow the rim more closely and give more points to shape. The layout may raise it where it needs more. | default: ` null `; minimum: ` 2 `; maximum: ` 16 `; format: ` "uint" ` |


### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` corners `

- ` Array item ` — [` FillCorner `](#input-json-schema-type-fillcorner)

### Structure: ` edges `

- ` Array item ` — [` Point3 `](#input-json-schema-type-point3)

### Structure: ` orders `

- ` Array item ` — [` FillEdgeOrder `](#input-json-schema-type-filledgeorder)

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type FillCorner

` object `

A mark on a fill's rim.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` as ` | ` string ` | Yes | What the mark makes of its place. | enum: ` ["corner", "straight"] ` |
| ` at ` | [` Point3 `](#input-json-schema-type-point3) | Yes | A world point on a rim edge (mm): the mark goes at the edge's point nearest it. |  |


#### Input JSON Schema type FillEdgeOrder

` object `

An edge of a fill's rim with its own continuity.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` edge ` | [` Point3 `](#input-json-schema-type-point3) | Yes | A world point on the edge (mm): one of the rim's edges. |  |
| ` order ` | ` string ` | Yes | How the fill meets the faces beside that edge alone. | enum: ` ["g0", "g1", "g2"] ` |


#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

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
    "FillCorner": {
      "additionalProperties": false,
      "description": "A mark on a fill's rim.",
      "properties": {
        "as": {
          "description": "What the mark makes of its place.",
          "enum": [
            "corner",
            "straight"
          ],
          "type": "string"
        },
        "at": {
          "$ref": "#/$defs/Point3",
          "description": "A world point on a rim edge (mm): the mark goes at the edge's point nearest it."
        }
      },
      "required": [
        "at",
        "as"
      ],
      "type": "object"
    },
    "FillEdgeOrder": {
      "additionalProperties": false,
      "description": "An edge of a fill's rim with its own continuity.",
      "properties": {
        "edge": {
          "$ref": "#/$defs/Point3",
          "description": "A world point on the edge (mm): one of the rim's edges."
        },
        "order": {
          "description": "How the fill meets the faces beside that edge alone.",
          "enum": [
            "g0",
            "g1",
            "g2"
          ],
          "type": "string"
        }
      },
      "required": [
        "edge",
        "order"
      ],
      "type": "object"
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
  "description": "Fill an opening with a T-spline Surface.",
  "properties": {
    "body": {
      "default": null,
      "description": "The body whose edges they are (default: the body with an edge at the points).",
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
    "corners": {
      "description": "Marks on the rim's edges, each made a vertex of the layout: `corner` (a corner of the layout;\nwhere the rim runs on smoothly, a turn of the grid: four on a round hole give a symmetric\nO-grid) or `straight` (a corner of the rim made straight).",
      "items": {
        "$ref": "#/$defs/FillCorner"
      },
      "maxItems": 10000,
      "type": [
        "array",
        "null"
      ]
    },
    "degree": {
      "default": null,
      "description": "The cage's degree: 3 (default, smooth) or 1 (flat squares, touch only).",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "edges": {
      "description": "World points on the edges round the opening, one or more per edge, in any order: each picks\nthe edge it lies on, kept by its persistent name. The edges must close loops round one\nopening of one body (open edges of a sheet, or a solid's edges round a pocket or a hole):\nits rim and any holes in it, told apart by how the loops nest.",
      "items": {
        "$ref": "#/$defs/Point3"
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": "array"
    },
    "join": {
      "default": null,
      "description": "Sew the fill into the body (default true): a lid on a solid's pocket fills the pocket. False\nkeeps the fill a body of its own.",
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
    "order": {
      "default": null,
      "description": "How the fill meets the faces beside the rim (default g1, tangent; g0 for a linear cage).",
      "enum": [
        "g0",
        "g1",
        "g2",
        null
      ]
    },
    "orders": {
      "description": "Edges of the rim with their own continuity; the fill eases from one to the next over about\none cage square.",
      "items": {
        "$ref": "#/$defs/FillEdgeOrder"
      },
      "maxItems": 10000,
      "type": [
        "array",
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
    "spans": {
      "default": null,
      "description": "The cage squares along each side of a region, 2 to 16 (default 2): more follow the rim\nmore closely and give more points to shape. The layout may raise it where it needs more.",
      "format": "uint",
      "maximum": 16,
      "minimum": 2,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "edges"
  ],
  "title": "FillParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`surface.tspline.fill\` returns: \[\`FeatureResult\`\]'s fields, plus the layout and how each side meets the rim.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | Every body after the feature. |  |
| ` changed_bodies ` | ` array ` of (` string `) | Yes | Bodies that were there before and now have other geometry. |  |
| ` created_bodies ` | ` array ` of (` string `) | Yes | The bodies the feature made. |  |
| ` feature ` | ` integer ` | Yes | The new feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` layout ` | [` TsplineFillLayout `](#output-json-schema-type-tsplinefilllayout) | Yes | How the cage was laid out. |  |
| ` ms ` | ` number \| null ` | Yes | How long the feature took to evaluate, in milliseconds; \`null\` when that is not known (its result was taken from a design file that keeps no times, and not evaluated since). | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` removed_bodies ` | ` array ` of (` string `) | Yes | Bodies that are gone. |  |
| ` seams ` | ` array ` of ([` TsplineFillSeam `](#output-json-schema-type-tsplinefillseam)) | Yes | How each side of the fill meets the rim. |  |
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

### Structure: ` seams `

- ` Array item ` — [` TsplineFillSeam `](#output-json-schema-type-tsplinefillseam)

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


#### Output JSON Schema type TsplineFillHold

` object `

A corner of the rim where the walls lean so the fill only touches right at the corner.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | The corner, in world coordinates (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` holds ` | ` string ` | Yes | What holds at the corner point itself: g0, g1 or g2. The fill's order holds from the corner's cage square on. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TsplineFillLayout

` object `

How a fill laid its cage out.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` charts ` | ` integer ` | Yes | The cage's regions (charts). | minimum: ` 0 `; format: ` "uint" ` |
| ` corners ` | ` array ` of (` array ` of (` number `)) | Yes | The rim's corners, in world coordinates (mm), in loop order. |  |
| ` degenerate_corners ` | ` array ` of ([` TsplineFillHold `](#output-json-schema-type-tsplinefillhold)) | Yes | The corners where the fill only touches right at the corner. |  |
| ` family ` | ` string ` | Yes | The kind of layout: \`o\_grid\` (no corner), \`corner\_ring\` (one), \`lens\` (two), \`one\_chart\` (four), \`fan\` (so many corners round one star point), \`cut\` (cut into pieces), \`ring\` (a ring of regions round one hole) or \`pieces\` (two pieces round more holes). |  |
| ` passed_reflex ` | ` array ` of (` array ` of (` number `)) | Yes | The rim's reflex vertices passed inside a region's side, in world coordinates (mm). |  |
| ` split_points ` | ` array ` of (` array ` of (` number `)) | Yes | Every split point, a turn a mark made among them, in world coordinates (mm), in loop order. |  |
| ` split_vertices ` | ` array ` of (` array ` of (` number `)) | Yes | The split points that lie on a vertex of the rim, in world coordinates (mm). |  |
| ` splits ` | ` integer ` | Yes | The number of split points: where two regions meet on the rim. | minimum: ` 0 `; format: ` "uint" ` |
| ` stars ` | ` array ` of ([` TsplineFillStar `](#output-json-schema-type-tsplinefillstar)) | Yes | The star points, where 3, or 5 and more, regions meet. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TsplineFillSeam

` object `

How a side of a fill meets the rim.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_deg ` | ` number ` | Yes | The largest angle measured between the normals across the rim, in degrees. | format: ` "double" ` |
| ` chart ` | ` integer ` | Yes | The chart of the side's name. | minimum: ` 0 `; format: ` "uint" ` |
| ` exact ` | ` boolean ` | Yes | Whether every edge is met exactly at its order; otherwise the values below are measured. |  |
| ` gap ` | ` number ` | Yes | The largest gap measured between the fill and the rim (mm). | format: ` "double" ` |
| ` side ` | ` string ` | Yes | The side, of that chart: s0, s1, t0 or t1. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TsplineFillStar

` object `

A star point of a fill's cage.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | The control point's place, in world coordinates (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` valence ` | ` integer ` | Yes | The number of regions round it. | minimum: ` 0 `; format: ` "uint" ` |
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
    "TsplineFillHold": {
      "description": "A corner of the rim where the walls lean so the fill only touches right at the corner.",
      "properties": {
        "at": {
          "description": "The corner, in world coordinates (mm).",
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
        "holds": {
          "description": "What holds at the corner point itself: g0, g1 or g2. The fill's order holds from the\ncorner's cage square on.",
          "type": "string"
        }
      },
      "required": [
        "at",
        "holds"
      ],
      "type": "object"
    },
    "TsplineFillLayout": {
      "description": "How a fill laid its cage out.",
      "properties": {
        "charts": {
          "description": "The cage's regions (charts).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "corners": {
          "description": "The rim's corners, in world coordinates (mm), in loop order.",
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
        "degenerate_corners": {
          "description": "The corners where the fill only touches right at the corner.",
          "items": {
            "$ref": "#/$defs/TsplineFillHold"
          },
          "type": "array"
        },
        "family": {
          "description": "The kind of layout: `o_grid` (no corner), `corner_ring` (one), `lens` (two), `one_chart`\n(four), `fan` (so many corners round one star point), `cut` (cut into pieces), `ring` (a\nring of regions round one hole) or `pieces` (two pieces round more holes).",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "passed_reflex": {
          "description": "The rim's reflex vertices passed inside a region's side, in world coordinates (mm).",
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
        "split_points": {
          "description": "Every split point, a turn a mark made among them, in world coordinates (mm), in loop order.",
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
        "split_vertices": {
          "description": "The split points that lie on a vertex of the rim, in world coordinates (mm).",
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
        "splits": {
          "description": "The number of split points: where two regions meet on the rim.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "stars": {
          "description": "The star points, where 3, or 5 and more, regions meet.",
          "items": {
            "$ref": "#/$defs/TsplineFillStar"
          },
          "type": "array"
        }
      },
      "required": [
        "family",
        "charts",
        "stars",
        "corners",
        "splits",
        "split_vertices",
        "split_points",
        "passed_reflex",
        "degenerate_corners"
      ],
      "type": "object"
    },
    "TsplineFillSeam": {
      "description": "How a side of a fill meets the rim.",
      "properties": {
        "angle_deg": {
          "description": "The largest angle measured between the normals across the rim, in degrees.",
          "format": "double",
          "type": "number"
        },
        "chart": {
          "description": "The chart of the side's name.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "exact": {
          "description": "Whether every edge is met exactly at its order; otherwise the values below are measured.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gap": {
          "description": "The largest gap measured between the fill and the rim (mm).",
          "format": "double",
          "type": "number"
        },
        "side": {
          "description": "The side, of that chart: s0, s1, t0 or t1.",
          "type": "string"
        }
      },
      "required": [
        "chart",
        "side",
        "exact",
        "gap",
        "angle_deg"
      ],
      "type": "object"
    },
    "TsplineFillStar": {
      "description": "A star point of a fill's cage.",
      "properties": {
        "at": {
          "description": "The control point's place, in world coordinates (mm).",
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
        "valence": {
          "description": "The number of regions round it.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "at",
        "valence"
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
  "description": "What `surface.tspline.fill` returns: [`FeatureResult`]'s fields, plus the layout and how each\nside meets the rim.",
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
    "layout": {
      "$ref": "#/$defs/TsplineFillLayout",
      "description": "How the cage was laid out."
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
    "seams": {
      "description": "How each side of the fill meets the rim.",
      "items": {
        "$ref": "#/$defs/TsplineFillSeam"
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
    "ms",
    "layout",
    "seams"
  ],
  "title": "TsplineFillResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
edges: [[x,y,z]] world points on the edges round one opening of one body, one or more per edge, in any order (open edges of a sheet, or a solid's edges round a pocket or a hole), each kept by its persistent name; the loops they make are the opening's rim and, inside it, its holes (an island in a pocket), told apart by how they nest; body?: the body whose edges they are (default: the body with an edge at the points), in the model before the feature; order?: g0|g1|g2 (default g1, tangent to the faces beside the rim; g0 for a linear cage); orders?: [{edge: [x,y,z], order}] rim edges with their own continuity, eased from one to the next over about one cage square; corners?: [{at: [x,y,z], as: corner|straight}] marks on rim edges, each made a vertex of the layout (corner: a corner there, or where the rim runs on smoothly a turn of the grid; straight: a corner made straight), kept by their edges' names (surface.tspline.mark changes them later); spans?: 2 to 16 cage squares along each side of a region (default 2; the layout may raise it, an O-grid or a lens to 3, and to 4 where an edge is g1 and the layout has star points); degree?: 1|3 (default 3; 1: flat squares, g0 only); join?: bool (default true: the fill is sewn into the body, which keeps its name, and a lid on a solid's pocket fills the pocket; false: a sheet of its own). The kernel lays the cage out for the loop's corners (one region for four corners, a fan round a star point for more, an O-grid for none, a ring round one hole, pieces round more), starts it smooth inside and meets the rim exactly at each edge's order. Refused, in the kernel's words with a way out: edges that do not close loops, separate openings at once (fill each on its own), a hole touching the rim or loops whose outlines meet, a rim over several bodies, a cusp or slit, a rim with one corner, a corner the fill can't leave smoothly, a rim edge it can't be sewn along with join. Returns the feature, layout {family (o_grid, corner_ring, lens, fan, one_chart, cut, ring, pieces), charts, stars: [{at, valence}], corners, splits, split_vertices, passed_reflex, degenerate_corners: [{at, holds}]} and seams: [{chart, side, exact, gap, angle_deg}]; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_tspline",
  "id": "surface.tspline.fill",
  "label": "Fill Opening",
  "panel": "",
  "params": "edges: [[x,y,z]] world points on the edges round one opening of one body, one or more per edge, in any order (open edges of a sheet, or a solid's edges round a pocket or a hole), each kept by its persistent name; the loops they make are the opening's rim and, inside it, its holes (an island in a pocket), told apart by how they nest; body?: the body whose edges they are (default: the body with an edge at the points), in the model before the feature; order?: g0|g1|g2 (default g1, tangent to the faces beside the rim; g0 for a linear cage); orders?: [{edge: [x,y,z], order}] rim edges with their own continuity, eased from one to the next over about one cage square; corners?: [{at: [x,y,z], as: corner|straight}] marks on rim edges, each made a vertex of the layout (corner: a corner there, or where the rim runs on smoothly a turn of the grid; straight: a corner made straight), kept by their edges' names (surface.tspline.mark changes them later); spans?: 2 to 16 cage squares along each side of a region (default 2; the layout may raise it, an O-grid or a lens to 3, and to 4 where an edge is g1 and the layout has star points); degree?: 1|3 (default 3; 1: flat squares, g0 only); join?: bool (default true: the fill is sewn into the body, which keeps its name, and a lid on a solid's pocket fills the pocket; false: a sheet of its own). The kernel lays the cage out for the loop's corners (one region for four corners, a fan round a star point for more, an O-grid for none, a ring round one hole, pieces round more), starts it smooth inside and meets the rim exactly at each edge's order. Refused, in the kernel's words with a way out: edges that do not close loops, separate openings at once (fill each on its own), a hole touching the rim or loops whose outlines meet, a rim over several bodies, a cusp or slit, a rim with one corner, a corner the fill can't leave smoothly, a rim edge it can't be sewn along with join. Returns the feature, layout {family (o_grid, corner_ring, lens, fan, one_chart, cut, ring, pieces), charts, stars: [{at, valence}], corners, splits, split_vertices, passed_reflex, degenerate_corners: [{at, holds}]} and seams: [{chart, side, exact, gap, angle_deg}]; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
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
