{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "surface.tspline.attach",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/surface.tspline.attach.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/surface.tspline.attach.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/surface.tspline.attach.json)

## Input JSON Schema

Attach a side of a T-spline Surface to a chain of another body's edges, or to sketch curves.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The T-spline Surface feature, by id or name. |  |
| ` order ` | ` string ` | Yes | How the side meets the chain. | enum: ` ["g0", "g1", "g2"] ` |
| ` side ` | ` string ` | Yes | The side of the cage to attach. | enum: ` ["s0", "s1", "t0", "t1"] ` |
| ` body ` | ` string \| null ` | No | The body whose edges the side meets (default: the body with an edge at the first point). | default: ` null ` |
| ` chart ` | ` integer \| null ` | No | The chart whose side it is (default 0). On a cage of several charts, any chart side of a side of the sheet names the whole side (a run of chart sides between two corners of the sheet), saved by the run's lowest chart, as the net's \`sides\[\].run\` names it. | default: ` null `; minimum: ` 0 `; format: ` "uint" ` |
| ` curves ` | ` array \| null ` | No | Sketch curves (planar or 3D) the side runs along, in place of \`edges\` and \`body\`, in any order and either way round: they must run end to end as one open chain. At g0 only: a curve has no faces beside it. Each is kept by its sketch and id, so the side follows edits of the sketch; a curve that is gone asks for the side's curves to be picked again. | minItems: ` 1 `; maxItems: ` 10000 ` |
| ` edges ` | ` array \| null ` | No | World points on the chain's edges, one or more per edge, in mm. Each picks the edge it lies on, kept by its persistent name, so the side follows any change that keeps the edge. Left out with \`curves\`, an attached side keeps its chain (and pinned faces), and only \`order\` changes. | minItems: ` 1 `; maxItems: ` 10000 ` |


### Structure: ` curves `

- ` Array item ` — [` AttachCurve `](#input-json-schema-type-attachcurve)

### Structure: ` edges `

- ` Array item ` — [` Point3 `](#input-json-schema-type-point3)

### Referenced types

#### Input JSON Schema type AttachCurve

` object `

A sketch curve a side runs along: a curve of a sketch, by the sketch and the curve's id.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curve ` | ` string ` | Yes | The curve's id in that sketch, as the sketch names it (\`l1\`, \`s2\`, \`w3\`). |  |
| ` sketch ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The sketch, planar or 3D, by id or name. It must be in the model before the T-spline in the timeline (the net's \`attachable\_sketches\`). |  |


#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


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
    "AttachCurve": {
      "additionalProperties": false,
      "description": "A sketch curve a side runs along: a curve of a sketch, by the sketch and the curve's id.",
      "properties": {
        "curve": {
          "description": "The curve's id in that sketch, as the sketch names it (`l1`, `s2`, `w3`).",
          "type": "string"
        },
        "sketch": {
          "$ref": "#/$defs/IdOrName",
          "description": "The sketch, planar or 3D, by id or name. It must be in the model before the T-spline in\nthe timeline (the net's `attachable_sketches`)."
        }
      },
      "required": [
        "sketch",
        "curve"
      ],
      "type": "object"
    },
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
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
  "description": "Attach a side of a T-spline Surface to a chain of another body's edges, or to sketch curves.",
  "properties": {
    "body": {
      "default": null,
      "description": "The body whose edges the side meets (default: the body with an edge at the first point).",
      "type": [
        "string",
        "null"
      ]
    },
    "chart": {
      "default": null,
      "description": "The chart whose side it is (default 0). On a cage of several charts, any chart side of a\nside of the sheet names the whole side (a run of chart sides between two corners of the\nsheet), saved by the run's lowest chart, as the net's `sides[].run` names it.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "curves": {
      "description": "Sketch curves (planar or 3D) the side runs along, in place of `edges` and `body`, in any\norder and either way round: they must run end to end as one open chain. At g0 only: a curve\nhas no faces beside it. Each is kept by its sketch and id, so the side follows edits of the\nsketch; a curve that is gone asks for the side's curves to be picked again.",
      "items": {
        "$ref": "#/$defs/AttachCurve"
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": [
        "array",
        "null"
      ]
    },
    "edges": {
      "description": "World points on the chain's edges, one or more per edge, in mm. Each picks the edge it lies\non, kept by its persistent name, so the side follows any change that keeps the edge. Left\nout with `curves`, an attached side keeps its chain (and pinned faces), and only `order`\nchanges.",
      "items": {
        "$ref": "#/$defs/Point3"
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": [
        "array",
        "null"
      ]
    },
    "feature": {
      "$ref": "#/$defs/IdOrName",
      "description": "The T-spline Surface feature, by id or name."
    },
    "order": {
      "description": "How the side meets the chain.",
      "enum": [
        "g0",
        "g1",
        "g2"
      ],
      "type": "string"
    },
    "side": {
      "description": "The side of the cage to attach.",
      "enum": [
        "s0",
        "s1",
        "t0",
        "t1"
      ],
      "type": "string"
    }
  },
  "required": [
    "feature",
    "side",
    "order"
  ],
  "title": "AttachParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What a T-spline edit did.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` edited ` | ` string ` | Yes | The edited feature's name. |  |
| ` feature ` | ` integer ` | Yes | The edited feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` lines ` | ` array ` of (` integer `) | Yes | The grid lines it has now along s and t (chart 0's, when the cage has several charts). | minItems: ` 2 `; maxItems: ` 2 ` |
| ` points ` | ` integer ` | Yes | The control points the surface has now. | minimum: ` 0 `; format: ` "uint" ` |
| ` closed ` | ` array ` of ([` TsplineClosedLine `](#output-json-schema-type-tsplineclosedline)) | No | The grid lines added to close the cage to analysis-suitability before an attached side's rule refined it: their points sit by the split rule, so the sheet moved slightly there. Left out when none was added. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` refitted ` | ` integer \| null ` | No | After a change of how a fill or a replacement meets its edges: how many of the control points you had shaped no longer stand where they did, now set by the edges or by a grid line the new order added beside them. Left out for other edits. | minimum: ` 0 `; format: ` "uint" ` |
| ` round_star ` | ` array ` of (` integer `) | No | The star points whose rings a split split, because a square it was asked for lay in them, or the closure split first, because a line it carried would have crossed them: once per ring split, as indices into the net's \`points\` after the edit. Left out when none was. |  |
| ` side ` | [` TsplineSheetSide `](#output-json-schema-type-tsplinesheetside) \| ` null ` | No | The side attach, detach or continue named, as it is saved: the side of the sheet, by its run's lowest chart (the seam's own name). Left out for other edits. |  |


### Structure: ` closed `

- ` Array item ` — [` TsplineClosedLine `](#output-json-schema-type-tsplineclosedline)

### Structure: ` lines `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` round_star `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint" `

### Structure: ` side `

- ` anyOf 1 ` — [` TsplineSheetSide `](#output-json-schema-type-tsplinesheetside)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type TsplineClosedLine

` object `

A grid line added to close the cage to analysis-suitability.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` along ` | ` string ` | Yes | The parameter it runs along: \`s\` for a line of constant t (a row), \`t\` for a column. |  |
| ` at ` | ` number ` | Yes | The value of the other parameter on it. | format: ` "double" ` |
| ` chart ` | ` integer ` | Yes | The chart it is in. | minimum: ` 0 `; format: ` "uint" ` |
| ` range ` | ` array ` of (` number `) | Yes | Where it runs, \`\[from, to\]\` along it. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TsplineSheetSide

` object `

A side of the sheet as attach names it and saves it: a run of chart sides between two corners of the sheet, by its lowest chart and that chart's side.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` chart ` | ` integer ` | Yes | The run's lowest chart: 0 on a cage of one chart. | minimum: ` 0 `; format: ` "uint" ` |
| ` side ` | ` string ` | Yes | Its side there: s0, s1, t0 or t1. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "TsplineClosedLine": {
      "description": "A grid line added to close the cage to analysis-suitability.",
      "properties": {
        "along": {
          "description": "The parameter it runs along: `s` for a line of constant t (a row), `t` for a column.",
          "type": "string"
        },
        "at": {
          "description": "The value of the other parameter on it.",
          "format": "double",
          "type": "number"
        },
        "chart": {
          "description": "The chart it is in.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "range": {
          "description": "Where it runs, `[from, to]` along it.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "chart",
        "along",
        "at",
        "range"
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What a T-spline edit did.",
  "properties": {
    "closed": {
      "description": "The grid lines added to close the cage to analysis-suitability before an attached side's\nrule refined it: their points sit by the split rule, so the sheet moved slightly there.\nLeft out when none was added.",
      "items": {
        "$ref": "#/$defs/TsplineClosedLine"
      },
      "type": "array"
    },
    "edited": {
      "description": "The edited feature's name.",
      "type": "string"
    },
    "feature": {
      "description": "The edited feature's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "lines": {
      "description": "The grid lines it has now along s and t (chart 0's, when the cage has several charts).",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "points": {
      "description": "The control points the surface has now.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "refitted": {
      "description": "After a change of how a fill or a replacement meets its edges: how many of the control\npoints you had shaped no longer stand where they did, now set by the edges or by a grid line\nthe new order added beside them. Left out for other edits.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "round_star": {
      "description": "The star points whose rings a split split, because a square it was asked for lay in them, or\nthe closure split first, because a line it carried would have crossed them: once per ring\nsplit, as indices into the net's `points` after the edit. Left out when none was.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "side": {
      "anyOf": [
        {
          "$ref": "#/$defs/TsplineSheetSide"
        },
        {
          "type": "null"
        }
      ],
      "description": "The side attach, detach or continue named, as it is saved: the side of the sheet, by its\nrun's lowest chart (the seam's own name). Left out for other edits."
    }
  },
  "required": [
    "feature",
    "edited",
    "points",
    "lines"
  ],
  "title": "TsplineEdited",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature: id|name of a T-spline Surface; side: s0|s1|t0|t1 (s0 the first grid line along s, s1 the last; t0, t1 the same along t); chart?: the chart whose side it is (default 0; on a cage of several charts, any chart side of a side of the sheet names the whole side, a run of chart sides between two corners of the sheet, saved and replied as `side: {chart, side}` by the run's lowest chart, as the net's `sides[].run`); edges?: [[x,y,z]] world points on an open chain of another body's edges, one or more per edge (left out, an attached side keeps its body, edges and pinned faces and only its order changes; a side not attached needs them); order: g0|g1|g2 (g0: the side runs along the chain; g1: also tangent to the faces beside it; g2: also matching their curvature; the orders the kernel builds, g0 only where the cage is linear across the side: s0 and s1 by its degree along s, t0 and t1 along t, and g0 only for sketch curves); body?: the body whose edges they are (default: the body with an edge at the first point); it must be in the model before the T-spline in the timeline (the net's `attachable`): a body made after it is refused, naming the feature that makes it, and the T-spline is never moved for you; curves?: [{sketch: id|name, curve: id}] sketch curves (planar or 3D) the side runs along at g0, in place of `edges` and `body` (not both), in any order and either way round, running end to end as one open chain, each sketch in the model before the T-spline (the net's `attachable_sketches`), each curve kept by its sketch and id so the side follows edits of the sketch. Sets or replaces that side's attachment. The cage is refined where the side needs it (the surface does not change), then the points along the side are fitted to the chain and saved as fitted; they follow the chain on every rebuild and are locked against moves. The chain's edges are kept by their persistent names, as a fillet keeps its edges, so the side follows any change that keeps them; an edge that is gone fails the sheet, asking for the side's edges to be picked again.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_tspline",
  "id": "surface.tspline.attach",
  "label": "Attach T-spline Side",
  "panel": "",
  "params": "feature: id|name of a T-spline Surface; side: s0|s1|t0|t1 (s0 the first grid line along s, s1 the last; t0, t1 the same along t); chart?: the chart whose side it is (default 0; on a cage of several charts, any chart side of a side of the sheet names the whole side, a run of chart sides between two corners of the sheet, saved and replied as `side: {chart, side}` by the run's lowest chart, as the net's `sides[].run`); edges?: [[x,y,z]] world points on an open chain of another body's edges, one or more per edge (left out, an attached side keeps its body, edges and pinned faces and only its order changes; a side not attached needs them); order: g0|g1|g2 (g0: the side runs along the chain; g1: also tangent to the faces beside it; g2: also matching their curvature; the orders the kernel builds, g0 only where the cage is linear across the side: s0 and s1 by its degree along s, t0 and t1 along t, and g0 only for sketch curves); body?: the body whose edges they are (default: the body with an edge at the first point); it must be in the model before the T-spline in the timeline (the net's `attachable`): a body made after it is refused, naming the feature that makes it, and the T-spline is never moved for you; curves?: [{sketch: id|name, curve: id}] sketch curves (planar or 3D) the side runs along at g0, in place of `edges` and `body` (not both), in any order and either way round, running end to end as one open chain, each sketch in the model before the T-spline (the net's `attachable_sketches`), each curve kept by its sketch and id so the side follows edits of the sketch. Sets or replaces that side's attachment. The cage is refined where the side needs it (the surface does not change), then the points along the side are fitted to the chain and saved as fitted; they follow the chain on every rebuild and are locked against moves. The chain's edges are kept by their persistent names, as a fillet keeps its edges, so the side follows any change that keeps them; an edge that is gone fails the sheet, asking for the side's edges to be picked again.",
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
