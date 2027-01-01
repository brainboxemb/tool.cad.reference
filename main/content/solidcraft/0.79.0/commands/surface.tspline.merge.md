{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "surface.tspline.merge",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/surface.tspline.merge.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/surface.tspline.merge.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/surface.tspline.merge.json)

## Input JSON Schema

Grid squares of a T-spline Surface to merge.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The T-spline Surface feature, by id or name. |  |
| ` squares ` | ` array ` of ([` SquarePick `](#input-json-schema-type-squarepick)) | Yes | The grid squares, each named by a parameter point inside it: \`\[s, t\]\` in chart 0, or \`\{chart, at: \[s, t\]\}\`. Grid line \`k\` of a new grid has knot value \`k\`, so square \`(i, j)\` holds \`\[i + 0.5, j + 0.5\]\`. | minItems: ` 1 `; maxItems: ` 1024 ` |


### Structure: ` squares `

- ` Array item ` — [` SquarePick `](#input-json-schema-type-squarepick)

### Referenced types

#### Input JSON Schema type ChartSquare

` object `

A grid square in a chart of the cage, named by a parameter point inside it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | The parameter point \`\[s, t\]\` inside the square, in the chart's own parameters. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` chart ` | ` integer ` | Yes | The chart, from 0: a square's \`chart\` in \`surface.tspline.net\`. | minimum: ` 0 `; format: ` "uint" ` |


#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


#### Input JSON Schema type SquarePick

` array ` of (` number `) \| [` ChartSquare `](#input-json-schema-type-chartsquare)

A grid square, named by a parameter point inside it: \`\[s, t\]\` in chart 0 (a cage's only chart unless it has several), or \`\{chart, at: \[s, t\]\}\` in any chart.

- ` anyOf 1 ` — ` array ` of (` number `): \`\[s, t\]\`, in chart 0. minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: format: ` "double" `
- ` anyOf 2 ` — [` ChartSquare `](#input-json-schema-type-chartsquare): \`\{chart, at: \[s, t\]\}\`.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "ChartSquare": {
      "additionalProperties": false,
      "description": "A grid square in a chart of the cage, named by a parameter point inside it.",
      "properties": {
        "at": {
          "description": "The parameter point `[s, t]` inside the square, in the chart's own parameters.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "chart": {
          "description": "The chart, from 0: a square's `chart` in `surface.tspline.net`.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "chart",
        "at"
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
    "SquarePick": {
      "anyOf": [
        {
          "description": "`[s, t]`, in chart 0.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        {
          "$ref": "#/$defs/ChartSquare",
          "description": "`{chart, at: [s, t]}`."
        }
      ],
      "description": "A grid square, named by a parameter point inside it: `[s, t]` in chart 0 (a cage's only chart\nunless it has several), or `{chart, at: [s, t]}` in any chart."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Grid squares of a T-spline Surface to merge.",
  "properties": {
    "feature": {
      "$ref": "#/$defs/IdOrName",
      "description": "The T-spline Surface feature, by id or name."
    },
    "squares": {
      "description": "The grid squares, each named by a parameter point inside it: `[s, t]` in chart 0, or\n`{chart, at: [s, t]}`. Grid line `k` of a new grid has knot value `k`, so square `(i, j)`\nholds `[i + 0.5, j + 0.5]`.",
      "items": {
        "$ref": "#/$defs/SquarePick"
      },
      "maxItems": 1024,
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "feature",
    "squares"
  ],
  "title": "SquaresParams",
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
feature: id|name of a T-spline Surface; squares: [[s, t] | {chart, at: [s, t]}] parameter points, one inside each of two or more grid squares of one chart that together make a rectangle. The grid lines inside it go, with their points; no other point moves, so merging a split square's four quarters gives back the grid before the split. One square in a star point's rings is enough: it merges the cluster's last ring split back, and is refused, naming the star point, when it cannot. With a side attached, a merge of part of a line that runs on through the side's band, which the side's rule would put straight back, is refused with a tip rather than kept as a change that changes nothing.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_tspline_merge",
  "id": "surface.tspline.merge",
  "label": "Merge T-spline Squares",
  "panel": "",
  "params": "feature: id|name of a T-spline Surface; squares: [[s, t] | {chart, at: [s, t]}] parameter points, one inside each of two or more grid squares of one chart that together make a rectangle. The grid lines inside it go, with their points; no other point moves, so merging a split square's four quarters gives back the grid before the split. One square in a star point's rings is enough: it merges the cluster's last ring split back, and is refused, naming the star point, when it cannot. With a side attached, a merge of part of a line that runs on through the side's band, which the side's rule would put straight back, is refused with a tip rather than kept as a change that changes nothing.",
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
