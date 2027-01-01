{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "surface.tspline.net",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/surface.tspline.net.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/surface.tspline.net.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/surface.tspline.net.json)

## Input JSON Schema

Read the control net of a T-spline Surface.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The T-spline Surface feature, by id or name. |  |


### Referenced types

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Read the control net of a T-spline Surface.",
  "properties": {
    "feature": {
      "$ref": "#/$defs/IdOrName",
      "description": "The T-spline Surface feature, by id or name."
    }
  },
  "required": [
    "feature"
  ],
  "title": "NetParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

A T-spline Surface's control net, in world coordinates.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` attachable ` | ` array ` of (` string `) | Yes | The bodies a side may attach to: those in the model just before this feature in the timeline, which is what the sheet is built from (a body made after it is not there yet). Mesh bodies, which have no exact edges, are left out. |  |
| ` attachable_sketches ` | ` array ` of (` integer `) | Yes | The sketches whose curves a side may attach to, by feature id: those in the model just before this feature in the timeline (a sketch made after it is not there yet). |  |
| ` attached ` | ` array ` of ([` TsplineAttached `](#output-json-schema-type-tsplineattached)) | Yes | The attached sides; for a fill or a replacement every side, each at the highest order of its edges (\`chain\_edges\` gives each edge's). |  |
| ` bands ` | ` array ` of ([` TsplineBand `](#output-json-schema-type-tsplineband)) | Yes | Each attached side's continuity band, the sides at Tangent or Curvature: how far its change of tangent reaches, and a thin band's width, tightest radius and inner edge as built. |  |
| ` chain_edges ` | ` array ` of ([` TsplineChainEdge `](#output-json-schema-type-tsplinechainedge)) | Yes | Every edge of the attached sides' chains of edges, once each, with the order the side meets it at: its own (\`own\`, set with \`surface.tspline.edge\_order\`), else the side's. None for sides along sketch curves. |  |
| ` degree ` | ` array ` of (` integer `) | Yes | The degrees along s and t. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` feature ` | ` integer ` | Yes | The feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` fill_continuity ` | [` TsplineFillContinuity `](#output-json-schema-type-tsplinefillcontinuity) \| ` null ` | Yes | How a fill or a replacement meets its edges, as saved: what \`surface.tspline.edge\_order\` changes on it. Null for any other sheet. |  |
| ` fill_layout ` | [` TsplineFillLayout `](#output-json-schema-type-tsplinefilllayout) \| ` null ` | Yes | A fill's layout as built (its corners and split points, for the editor's markers); null for a sheet that is not a fill, and where the fill does not build. |  |
| ` fill_marks ` | ` array ` of ([` TsplineFillMark `](#output-json-schema-type-tsplinefillmark)) | Yes | A fill's marks on its rim, as saved: what \`surface.tspline.mark\` changes. Empty for a sheet that is not a fill. |  |
| ` fill_rim ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | A fill's rim edges in the model before it, each as points on its exact curve from its start to its end in world coordinates (mm), close enough that the chords between them stay within 0.01 mm of the edge: where the editor puts and drags marks (\`surface.tspline.mark\` places each on its exact edge). Empty for a sheet that is not a fill; an edge no longer found is left out. |  |
| ` flips ` | ` array ` of ([` TsplineFlip `](#output-json-schema-type-tsplineflip)) | Yes | One widget per attached edge with two faces beside it, at G1 and G2: the face it continues. Empty when the sheet does not build. |  |
| ` frame ` | ` array ` of (` integer `) | Yes | The indices of the frame points: hidden control points beyond the cage's edge, which follow the edge points as their mirror images. Picks never take them. |  |
| ` lines ` | ` array ` of (` array ` of (` integer `)) | Yes | The cage's lines, as pairs of indices into \`points\`. |  |
| ` locked ` | ` array ` of (` boolean `) | Yes | Whether each control point is locked: set by an attached side, so a move or a weight change may not take it. |  |
| ` points ` | ` array ` of (` array ` of (` number `)) | Yes | The control points (mm), in the order the saved feature keeps them. With a side attached, where the sheet shown has them: fitted to the chains as they are now. |  |
| ` sides ` | ` array ` of ([` TsplineSide `](#output-json-schema-type-tsplineside)) | Yes | The sides of the sheet, chart by chart in the order s0, s1, t0, t1: a cage of one chart has its four. |  |
| ` squares ` | ` array ` of ([` TsplineSquare `](#output-json-schema-type-tsplinesquare)) | Yes | The grid squares of the cage. |  |
| ` stars ` | ` array ` of ([` TsplineStar `](#output-json-schema-type-tsplinestar)) | Yes | The star points of the cage: none unless it has several charts. |  |
| ` weights ` | ` array ` of (` number `) | Yes | Each control point's weight, in the order of \`points\`, frame points included: 1 leaves the surface as the points alone shape it, more pulls it towards the point, less loosens it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` attachable `

- ` Array item ` — ` string `

### Structure: ` attachable_sketches `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` attached `

- ` Array item ` — [` TsplineAttached `](#output-json-schema-type-tsplineattached)

### Structure: ` bands `

- ` Array item ` — [` TsplineBand `](#output-json-schema-type-tsplineband)

### Structure: ` chain_edges `

- ` Array item ` — [` TsplineChainEdge `](#output-json-schema-type-tsplinechainedge)

### Structure: ` degree `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` fill_continuity `

- ` anyOf 1 ` — [` TsplineFillContinuity `](#output-json-schema-type-tsplinefillcontinuity)
- ` anyOf 2 ` — ` null `

### Structure: ` fill_layout `

- ` anyOf 1 ` — [` TsplineFillLayout `](#output-json-schema-type-tsplinefilllayout)
- ` anyOf 2 ` — ` null `

### Structure: ` fill_marks `

- ` Array item ` — [` TsplineFillMark `](#output-json-schema-type-tsplinefillmark)

### Structure: ` fill_rim `

- ` Array item ` — ` array ` of (` array ` of (` number `))
    - ` Array item ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` flips `

- ` Array item ` — [` TsplineFlip `](#output-json-schema-type-tsplineflip)

### Structure: ` frame `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` lines `

- ` Array item ` — ` array ` of (` integer `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` locked `

- ` Array item ` — ` boolean `

### Structure: ` points `

- ` Array item ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` sides `

- ` Array item ` — [` TsplineSide `](#output-json-schema-type-tsplineside)

### Structure: ` squares `

- ` Array item ` — [` TsplineSquare `](#output-json-schema-type-tsplinesquare)

### Structure: ` stars `

- ` Array item ` — [` TsplineStar `](#output-json-schema-type-tsplinestar)

### Structure: ` weights `

- ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Output JSON Schema type TsplineAttached

` object `

An attached side of the cage.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` chart ` | ` integer ` | Yes | The chart of the side's name: its run's lowest chart, 0 on a cage of one chart. | minimum: ` 0 `; format: ` "uint" ` |
| ` order ` | ` string ` | Yes | How it meets its chain: g0, g1 or g2. |  |
| ` side ` | ` string ` | Yes | The side, of that chart: s0, s1, t0 or t1. |  |
| ` to ` | ` string ` | Yes | What it runs along: \`edges\` (a body's) or \`curves\` (sketch curves, at g0 only). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TsplineBand

` object `

An attached side's continuity band, as the net lists it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` chart ` | ` integer ` | Yes | The chart of the side's name, as \`attached\` names it. | minimum: ` 0 `; format: ` "uint" ` |
| ` fraction ` | ` number \| null ` | Yes | The fraction of the first cell of the thin band asked for (surface.tspline.band); null for Spread (the cage's own reach), which a side takes unless a thin band is asked for. | format: ` "double" ` |
| ` inner ` | ` array ` of (` array ` of (` number `)) | Yes | A thin band's inner edge on the sheet, in world coordinates (mm), along the side: the strip lies between it and the side. Empty where \`width\_mm\` is null. |  |
| ` radius_mm ` | ` number \| null ` | Yes | A thin band's tightest radius as built (mm); null where it is flat, and where \`width\_mm\` is null. | format: ` "double" ` |
| ` side ` | ` string ` | Yes | The side, of that chart. |  |
| ` width_mm ` | ` array \| null ` | Yes | A thin band's least and most width as built, from the side to its inner edge (mm); null for Spread, where the grid has no room for the band (the side is then built Spread), and where the sheet does not build. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TsplineChainEdge

` object `

An edge of an attached side's chain of edges.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | The middle of the edge, in world coordinates (mm): what \`surface.tspline.edge\_order\` takes as \`edge\`. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` chart ` | ` integer ` | Yes | The chart of the name of the side whose chain holds the edge, as \`attached\` names it. | minimum: ` 0 `; format: ` "uint" ` |
| ` order ` | ` string ` | Yes | How the side meets the faces beside the edge: g0, g1 or g2. |  |
| ` own ` | ` boolean ` | Yes | Whether the edge has its own order, not the side's: the side is eased from one order to the next over about one cage square past the vertex between them. |  |
| ` side ` | ` string ` | Yes | The side whose chain holds the edge, of that chart. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TsplineFillContinuity

` object `

How a fill or a replacement meets the edges it was made on, as saved.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` of ` | ` string ` | Yes | What it was made on: \`opening\` or \`face\`. |  |
| ` order ` | ` string ` | Yes | The order of every edge without its own (\`chain\_edges\[\].own\`): g0, g1, g2, or \`as\_face\` for a replacement that meets each edge as the old face did. |  |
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


#### Output JSON Schema type TsplineFillMark

` object `

A mark on a fill's rim, as the net lists it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` as ` | ` string ` | Yes | What it makes of its place: corner or straight. |  |
| ` at ` | ` array ` of (` number `) | Yes | Where it is, in world coordinates (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TsplineFillStar

` object `

A star point of a fill's cage.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | The control point's place, in world coordinates (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` valence ` | ` integer ` | Yes | The number of regions round it. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TsplineFlip

` object `

The face an attached edge with two faces continues, for the cage editor's flip widget.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | The middle of the edge, in world coordinates (mm): where the widget sits. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` chart ` | ` integer ` | Yes | The chart of the name of the side whose chain holds the edge, as \`attached\` names it. | minimum: ` 0 `; format: ` "uint" ` |
| ` faces ` | ` array ` of (` array ` of (` number `)) | Yes | A point on the face continued and one on the other face, in world coordinates (mm): what \`surface.tspline.continue\` takes as \`face\` to keep or flip it. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` into ` | ` array ` of (` number `) | Yes | The unit direction from \`at\` into the face continued, in world coordinates. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` pinned ` | ` boolean ` | Yes | Whether the choice is pinned rather than automatic. |  |
| ` side ` | ` string ` | Yes | The side whose chain holds the edge, of that chart. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TsplineSheetSide

` object `

A side of the sheet as attach names it and saves it: a run of chart sides between two corners of the sheet, by its lowest chart and that chart's side.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` chart ` | ` integer ` | Yes | The run's lowest chart: 0 on a cage of one chart. | minimum: ` 0 `; format: ` "uint" ` |
| ` side ` | ` string ` | Yes | Its side there: s0, s1, t0 or t1. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TsplineSide

` object `

A side of the sheet: a chart side not joined to another.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` chart ` | ` integer ` | Yes | The chart. | minimum: ` 0 `; format: ` "uint" ` |
| ` points ` | ` array ` of (` integer `) | Yes | The cage points along it, its parameter rising, as indices into the net's \`points\`. |  |
| ` run ` | [` TsplineSheetSide `](#output-json-schema-type-tsplinesheetside) \| ` null ` | Yes | The side of the sheet it lies on, as attach names it: chart sides with the same \`run\` are one side of the sheet, attached as one. On a cage of one chart, its own chart and side. Null for a side that does not attach yet (a loop round a ring of charts). |  |
| ` side ` | ` string ` | Yes | Its side: s0, s1, t0 or t1. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TsplineSquare

` object `

A grid square of the cage.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | The parameter point at its middle, \`\[s, t\]\` in its chart's parameters: what \`surface.tspline.split\` and \`merge\` take, as \`\{chart, at\}\`. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` chart ` | ` integer ` | Yes | The chart it is in: 0 unless the cage has several. | minimum: ` 0 `; format: ` "uint" ` |
| ` outline ` | ` array ` of (` integer `) | Yes | Its outline, as indices into the net's \`points\` in order round it. |  |
| ` point ` | ` array ` of (` number `) | Yes | The surface's point there, in world coordinates (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` star ` | ` integer \| null ` | Yes | The star point in whose rings it lies (the lowest, when several), as an index into the net's \`points\`: a square of a cluster, which \`surface.tspline.split\` and \`merge\` split and merge as the cluster's rings. Null elsewhere. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TsplineStar

` object `

A star point of the cage: an inner corner where 3, or 5 and more, charts meet.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` point ` | ` integer ` | Yes | Its index into the net's \`points\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` valence ` | ` integer ` | Yes | The number of charts round it: the cage lines that leave it. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "TsplineAttached": {
      "description": "An attached side of the cage.",
      "properties": {
        "chart": {
          "description": "The chart of the side's name: its run's lowest chart, 0 on a cage of one chart.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "order": {
          "description": "How it meets its chain: g0, g1 or g2.",
          "type": "string"
        },
        "side": {
          "description": "The side, of that chart: s0, s1, t0 or t1.",
          "type": "string"
        },
        "to": {
          "description": "What it runs along: `edges` (a body's) or `curves` (sketch curves, at g0 only).",
          "type": "string"
        }
      },
      "required": [
        "chart",
        "side",
        "order",
        "to"
      ],
      "type": "object"
    },
    "TsplineBand": {
      "description": "An attached side's continuity band, as the net lists it.",
      "properties": {
        "chart": {
          "description": "The chart of the side's name, as `attached` names it.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fraction": {
          "description": "The fraction of the first cell of the thin band asked for (surface.tspline.band); null for\nSpread (the cage's own reach), which a side takes unless a thin band is asked for.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "inner": {
          "description": "A thin band's inner edge on the sheet, in world coordinates (mm), along the side: the strip\nlies between it and the side. Empty where `width_mm` is null.",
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
        "radius_mm": {
          "description": "A thin band's tightest radius as built (mm); null where it is flat, and where `width_mm`\nis null.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "side": {
          "description": "The side, of that chart.",
          "type": "string"
        },
        "width_mm": {
          "description": "A thin band's least and most width as built, from the side to its inner edge (mm); null for\nSpread, where the grid has no room for the band (the side is then built Spread), and where the\nsheet does not build.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        }
      },
      "required": [
        "chart",
        "side",
        "fraction",
        "width_mm",
        "radius_mm",
        "inner"
      ],
      "type": "object"
    },
    "TsplineChainEdge": {
      "description": "An edge of an attached side's chain of edges.",
      "properties": {
        "at": {
          "description": "The middle of the edge, in world coordinates (mm): what `surface.tspline.edge_order` takes\nas `edge`.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "chart": {
          "description": "The chart of the name of the side whose chain holds the edge, as `attached` names it.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "order": {
          "description": "How the side meets the faces beside the edge: g0, g1 or g2.",
          "type": "string"
        },
        "own": {
          "description": "Whether the edge has its own order, not the side's: the side is eased from one order to\nthe next over about one cage square past the vertex between them.",
          "type": "boolean"
        },
        "side": {
          "description": "The side whose chain holds the edge, of that chart.",
          "type": "string"
        }
      },
      "required": [
        "chart",
        "side",
        "at",
        "order",
        "own"
      ],
      "type": "object"
    },
    "TsplineFillContinuity": {
      "description": "How a fill or a replacement meets the edges it was made on, as saved.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "of": {
          "description": "What it was made on: `opening` or `face`.",
          "type": "string"
        },
        "order": {
          "description": "The order of every edge without its own (`chain_edges[].own`): g0, g1, g2, or `as_face` for a\nreplacement that meets each edge as the old face did.",
          "type": "string"
        }
      },
      "required": [
        "of",
        "order"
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
    "TsplineFillMark": {
      "description": "A mark on a fill's rim, as the net lists it.",
      "properties": {
        "as": {
          "description": "What it makes of its place: corner or straight.",
          "type": "string"
        },
        "at": {
          "description": "Where it is, in world coordinates (mm).",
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
        }
      },
      "required": [
        "at",
        "as"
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
    "TsplineFlip": {
      "description": "The face an attached edge with two faces continues, for the cage editor's flip widget.",
      "properties": {
        "at": {
          "description": "The middle of the edge, in world coordinates (mm): where the widget sits.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "chart": {
          "description": "The chart of the name of the side whose chain holds the edge, as `attached` names it.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "faces": {
          "description": "A point on the face continued and one on the other face, in world coordinates (mm): what\n`surface.tspline.continue` takes as `face` to keep or flip it.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "into": {
          "description": "The unit direction from `at` into the face continued, in world coordinates.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "pinned": {
          "description": "Whether the choice is pinned rather than automatic.",
          "type": "boolean"
        },
        "side": {
          "description": "The side whose chain holds the edge, of that chart.",
          "type": "string"
        }
      },
      "required": [
        "chart",
        "side",
        "at",
        "into",
        "faces",
        "pinned"
      ],
      "type": "object"
    },
    "TsplineSheetSide": {
      "description": "A side of the sheet as attach names it and saves it: a run of chart sides between two corners\nof the sheet, by its lowest chart and that chart's side.",
      "properties": {
        "chart": {
          "description": "The run's lowest chart: 0 on a cage of one chart.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "side": {
          "description": "Its side there: s0, s1, t0 or t1.",
          "type": "string"
        }
      },
      "required": [
        "chart",
        "side"
      ],
      "type": "object"
    },
    "TsplineSide": {
      "description": "A side of the sheet: a chart side not joined to another.",
      "properties": {
        "chart": {
          "description": "The chart.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "points": {
          "description": "The cage points along it, its parameter rising, as indices into the net's `points`.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "run": {
          "anyOf": [
            {
              "$ref": "#/$defs/TsplineSheetSide"
            },
            {
              "type": "null"
            }
          ],
          "description": "The side of the sheet it lies on, as attach names it: chart sides with the same `run` are\none side of the sheet, attached as one. On a cage of one chart, its own chart and side.\nNull for a side that does not attach yet (a loop round a ring of charts)."
        },
        "side": {
          "description": "Its side: s0, s1, t0 or t1.",
          "type": "string"
        }
      },
      "required": [
        "chart",
        "side",
        "run",
        "points"
      ],
      "type": "object"
    },
    "TsplineSquare": {
      "description": "A grid square of the cage.",
      "properties": {
        "at": {
          "description": "The parameter point at its middle, `[s, t]` in its chart's parameters: what\n`surface.tspline.split` and `merge` take, as `{chart, at}`.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "chart": {
          "description": "The chart it is in: 0 unless the cage has several.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "outline": {
          "description": "Its outline, as indices into the net's `points` in order round it.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "point": {
          "description": "The surface's point there, in world coordinates (mm).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "star": {
          "description": "The star point in whose rings it lies (the lowest, when several), as an index into the\nnet's `points`: a square of a cluster, which `surface.tspline.split` and `merge` split and\nmerge as the cluster's rings. Null elsewhere.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "required": [
        "at",
        "point",
        "outline",
        "chart",
        "star"
      ],
      "type": "object"
    },
    "TsplineStar": {
      "description": "A star point of the cage: an inner corner where 3, or 5 and more, charts meet.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "point": {
          "description": "Its index into the net's `points`.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "valence": {
          "description": "The number of charts round it: the cage lines that leave it.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "point",
        "valence"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "A T-spline Surface's control net, in world coordinates.",
  "properties": {
    "attachable": {
      "description": "The bodies a side may attach to: those in the model just before this feature in the\ntimeline, which is what the sheet is built from (a body made after it is not there yet).\nMesh bodies, which have no exact edges, are left out.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "attachable_sketches": {
      "description": "The sketches whose curves a side may attach to, by feature id: those in the model just\nbefore this feature in the timeline (a sketch made after it is not there yet).",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "attached": {
      "description": "The attached sides; for a fill or a replacement every side, each at the highest order of its\nedges (`chain_edges` gives each edge's).",
      "items": {
        "$ref": "#/$defs/TsplineAttached"
      },
      "type": "array"
    },
    "bands": {
      "description": "Each attached side's continuity band, the sides at Tangent or Curvature: how far its change\nof tangent reaches, and a thin band's width, tightest radius and inner edge as built.",
      "items": {
        "$ref": "#/$defs/TsplineBand"
      },
      "type": "array"
    },
    "chain_edges": {
      "description": "Every edge of the attached sides' chains of edges, once each, with the order the side meets\nit at: its own (`own`, set with `surface.tspline.edge_order`), else the side's. None for\nsides along sketch curves.",
      "items": {
        "$ref": "#/$defs/TsplineChainEdge"
      },
      "type": "array"
    },
    "degree": {
      "description": "The degrees along s and t.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "feature": {
      "description": "The feature's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "fill_continuity": {
      "anyOf": [
        {
          "$ref": "#/$defs/TsplineFillContinuity"
        },
        {
          "type": "null"
        }
      ],
      "description": "How a fill or a replacement meets its edges, as saved: what `surface.tspline.edge_order`\nchanges on it. Null for any other sheet."
    },
    "fill_layout": {
      "anyOf": [
        {
          "$ref": "#/$defs/TsplineFillLayout"
        },
        {
          "type": "null"
        }
      ],
      "description": "A fill's layout as built (its corners and split points, for the editor's markers); null for\na sheet that is not a fill, and where the fill does not build."
    },
    "fill_marks": {
      "description": "A fill's marks on its rim, as saved: what `surface.tspline.mark` changes. Empty for a sheet\nthat is not a fill.",
      "items": {
        "$ref": "#/$defs/TsplineFillMark"
      },
      "type": "array"
    },
    "fill_rim": {
      "description": "A fill's rim edges in the model before it, each as points on its exact curve from its start\nto its end in world coordinates (mm), close enough that the chords between them stay within\n0.01 mm of the edge: where the editor puts and drags marks (`surface.tspline.mark` places\neach on its exact edge). Empty for a sheet that is not a fill; an edge no longer found is\nleft out.",
      "items": {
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
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "flips": {
      "description": "One widget per attached edge with two faces beside it, at G1 and G2: the face it continues.\nEmpty when the sheet does not build.",
      "items": {
        "$ref": "#/$defs/TsplineFlip"
      },
      "type": "array"
    },
    "frame": {
      "description": "The indices of the frame points: hidden control points beyond the cage's edge, which\nfollow the edge points as their mirror images. Picks never take them.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "lines": {
      "description": "The cage's lines, as pairs of indices into `points`.",
      "items": {
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "locked": {
      "description": "Whether each control point is locked: set by an attached side, so a move or a weight change\nmay not take it.",
      "items": {
        "type": "boolean"
      },
      "type": "array"
    },
    "points": {
      "description": "The control points (mm), in the order the saved feature keeps them. With a side attached,\nwhere the sheet shown has them: fitted to the chains as they are now.",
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
    "sides": {
      "description": "The sides of the sheet, chart by chart in the order s0, s1, t0, t1: a cage of one chart has\nits four.",
      "items": {
        "$ref": "#/$defs/TsplineSide"
      },
      "type": "array"
    },
    "squares": {
      "description": "The grid squares of the cage.",
      "items": {
        "$ref": "#/$defs/TsplineSquare"
      },
      "type": "array"
    },
    "stars": {
      "description": "The star points of the cage: none unless it has several charts.",
      "items": {
        "$ref": "#/$defs/TsplineStar"
      },
      "type": "array"
    },
    "weights": {
      "description": "Each control point's weight, in the order of `points`, frame points included: 1 leaves the\nsurface as the points alone shape it, more pulls it towards the point, less loosens it.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "type": "array"
    }
  },
  "required": [
    "feature",
    "degree",
    "points",
    "frame",
    "lines",
    "squares",
    "stars",
    "sides",
    "locked",
    "weights",
    "attached",
    "flips",
    "chain_edges",
    "attachable",
    "attachable_sketches",
    "bands",
    "fill_layout",
    "fill_continuity",
    "fill_marks",
    "fill_rim"
  ],
  "title": "TsplineNet",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature: id|name of a T-spline Surface. Returns its control points in world coordinates (with a side attached, as the sheet shown fits them to the chains), the net's lines between them, and each grid square a refinement can split, by the parameter point at its middle and the surface's point there, with its chart and the star point in whose rings it lies (null elsewhere); stars: [{point, valence}], the star points, none unless the cage has several charts; sides: [{chart, side, run, points}], the sheet's sides, each chart side not joined to another with the cage points along it and run: {chart, side}, the side of the sheet it lies on as attach names it (chart sides with the same run are one side of the sheet; null for a loop round a ring, which does not attach yet); locked: one flag per point, set where an attached side sets the point; weights: one per point; attached: [{chart, side, order, to: edges|curves}]; flips: [{chart, side, at, into, faces: [continued, other], pinned}], one per attached edge with two faces at g1 and g2 (the face it continues), in world coordinates; chain_edges: [{chart, side, at, order, own}], every edge of the attached chains of edges once, at its middle in world coordinates, with the order the side meets it at, own where surface.tspline.edge_order gave it one; attachable: [body names], the bodies a side may attach to, those in the model before the feature in the timeline; attachable_sketches: [sketch ids], the sketches whose curves a side may attach to, likewise.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_tspline",
  "id": "surface.tspline.net",
  "label": "Read T-spline Net",
  "panel": "",
  "params": "feature: id|name of a T-spline Surface. Returns its control points in world coordinates (with a side attached, as the sheet shown fits them to the chains), the net's lines between them, and each grid square a refinement can split, by the parameter point at its middle and the surface's point there, with its chart and the star point in whose rings it lies (null elsewhere); stars: [{point, valence}], the star points, none unless the cage has several charts; sides: [{chart, side, run, points}], the sheet's sides, each chart side not joined to another with the cage points along it and run: {chart, side}, the side of the sheet it lies on as attach names it (chart sides with the same run are one side of the sheet; null for a loop round a ring, which does not attach yet); locked: one flag per point, set where an attached side sets the point; weights: one per point; attached: [{chart, side, order, to: edges|curves}]; flips: [{chart, side, at, into, faces: [continued, other], pinned}], one per attached edge with two faces at g1 and g2 (the face it continues), in world coordinates; chain_edges: [{chart, side, at, order, own}], every edge of the attached chains of edges once, at its middle in world coordinates, with the order the side meets it at, own where surface.tspline.edge_order gave it one; attachable: [body names], the bodies a side may attach to, those in the model before the feature in the timeline; attachable_sketches: [sketch ids], the sketches whose curves a side may attach to, likewise.",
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
