{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "plan_saw_cuts",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/plan_saw_cuts.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/plan_saw_cuts.json)

Saw plans: plan\_saw\_cuts, saw\_plan and search\_saw\_savings

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/plan_saw_cuts.json)

## Native command JSON Schema

A saw plan: rectangular sheet parts cut from sheets with straight cuts from edge to edge, for a table or panel saw, on the fewest sheets; then the largest useful piece is left over in one, with the least sawing (sheets ripped into strips, few cuts and fence settings). Without drawing a new plan of every visible sheet part of the design, kept in the component's Drawings folder with a page for each different sheet; with drawing that plan with the given fields changed. With drawing alone the plan is computed again from the design as it is now. Parts of each thickness and material get sheets of their own. The grain runs along a sheet's longer side. Result: drawing, name, component, count, groups (thickness, material, count, bound, optimal, used, largest\_left\_over, sheets with their parts, steps and notes), warnings. Its reference: model\_reference \{"command": "plan\_saw\_cuts"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "plan_saw_cuts" ` | Yes |  |  |
| ` component ` | ` string ` | No | The component whose Drawings folder a new plan goes to; the root when left out |  |
| ` drawing ` | ` string ` | No | The saw plan to change, by id or name; left out, a new one |  |
| ` kerf ` | ` number \| string ` | No | The saw's kerf; 4 mm in a new plan: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` name ` | ` string ` | No | Its name |  |
| ` narrow ` | ` number \| string ` | No | A strip over narrower than this is warned about; 10 mm in a new plan: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` parts ` | ` array \| null ` | No | The parts; null, or left out of a new plan, for every visible sheet part of the design |  |
| ` stocks ` | ` array ` of (` object `) | No | The sheets there are; one of 1220 x 2440 when a new plan gives none | minItems: ` 1 ` |
| ` trim ` | ` number \| string ` | No | What is trimmed off each edge of a sheet first; 0 in a new plan: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |


### Structure: ` parts `

- ` Array item ` — ` object `
    - ` around ` — ` boolean `: A part that is no rectangle is sawn as the rectangle around it
    - ` body ` — ` string ` (required in this object): The sheet part's body, by uid
    - ` count ` — ` integer `: How many; as many as the design places when left out; minimum: ` 0 `
    - ` grain ` — ` string `: The part's side along the sheet's grain: its longer side, its shorter side, or either (the default); enum: ` ["length", "width", "free"] `
    - ` left_out ` — ` boolean `: Made of other material: listed, not cut

### Structure: ` stocks `

- ` Array item ` — ` object `
    - ` count ` — ` integer `: How many there are for each thickness and material; as many as needed when left out; minimum: ` 1 `
    - ` height ` — ` number \| string ` (required in this object): The sheet's length: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")
    - ` thickness ` — ` number \| string `: Only for parts of this thickness: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")
    - ` width ` — ` number \| string ` (required in this object): The sheet's width: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "plan_saw_cuts",
    "stocks": [
      {
        "height": 2440,
        "width": 1220
      }
    ]
  },
  {
    "cmd": "plan_saw_cuts",
    "drawing": "Saw Plan 1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A saw plan: rectangular sheet parts cut from sheets with straight cuts from edge to edge, for a table or panel saw, on the fewest sheets; then the largest useful piece is left over in one, with the least sawing (sheets ripped into strips, few cuts and fence settings). Without drawing a new plan of every visible sheet part of the design, kept in the component's Drawings folder with a page for each different sheet; with drawing that plan with the given fields changed. With drawing alone the plan is computed again from the design as it is now. Parts of each thickness and material get sheets of their own. The grain runs along a sheet's longer side. Result: drawing, name, component, count, groups (thickness, material, count, bound, optimal, used, largest_left_over, sheets with their parts, steps and notes), warnings. Its reference: model_reference {\"command\": \"plan_saw_cuts\"}.",
  "examples": [
    {
      "cmd": "plan_saw_cuts",
      "stocks": [
        {
          "height": 2440,
          "width": 1220
        }
      ]
    },
    {
      "cmd": "plan_saw_cuts",
      "drawing": "Saw Plan 1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "plan_saw_cuts"
    },
    "component": {
      "description": "The component whose Drawings folder a new plan goes to; the root when left out",
      "type": "string"
    },
    "drawing": {
      "description": "The saw plan to change, by id or name; left out, a new one",
      "type": "string"
    },
    "kerf": {
      "description": "The saw's kerf; 4 mm in a new plan: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "name": {
      "description": "Its name",
      "type": "string"
    },
    "narrow": {
      "description": "A strip over narrower than this is warned about; 10 mm in a new plan: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "parts": {
      "description": "The parts; null, or left out of a new plan, for every visible sheet part of the design",
      "items": {
        "additionalProperties": false,
        "properties": {
          "around": {
            "description": "A part that is no rectangle is sawn as the rectangle around it",
            "type": "boolean"
          },
          "body": {
            "description": "The sheet part's body, by uid",
            "type": "string"
          },
          "count": {
            "description": "How many; as many as the design places when left out",
            "minimum": 0,
            "type": "integer"
          },
          "grain": {
            "description": "The part's side along the sheet's grain: its longer side, its shorter side, or either (the default)",
            "enum": [
              "length",
              "width",
              "free"
            ],
            "type": "string"
          },
          "left_out": {
            "description": "Made of other material: listed, not cut",
            "type": "boolean"
          }
        },
        "required": [
          "body"
        ],
        "type": "object"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "stocks": {
      "description": "The sheets there are; one of 1220 x 2440 when a new plan gives none",
      "items": {
        "additionalProperties": false,
        "properties": {
          "count": {
            "description": "How many there are for each thickness and material; as many as needed when left out",
            "minimum": 1,
            "type": "integer"
          },
          "height": {
            "description": "The sheet's length: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
            "type": [
              "number",
              "string"
            ]
          },
          "thickness": {
            "description": "Only for parts of this thickness: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
            "type": [
              "number",
              "string"
            ]
          },
          "width": {
            "description": "The sheet's width: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
            "type": [
              "number",
              "string"
            ]
          }
        },
        "required": [
          "width",
          "height"
        ],
        "type": "object"
      },
      "minItems": 1,
      "type": "array"
    },
    "trim": {
      "description": "What is trimmed off each edge of a sheet first; 0 in a new plan: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "cmd"
  ],
  "title": "plan_saw_cuts",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

## Saw plans: plan_saw_cuts, saw_plan and search_saw_savings

A saw plan is a cut sheet of another kind: rectangular sheet parts cut from
sheets with straight cuts from edge to edge, as a table or panel saw cuts
them. It lies among the drawings (`kind` `cut_sheet`, `saw_plan` true) with a
page for each different sheet. Cut sheets of outlines are laid out as before.

```json
{"cmd": "plan_saw_cuts", "name": "Plywood", "kerf": 4, "trim": 0,
 "stocks": [{"width": 1220, "height": 2215, "count": 10}],
 "parts": [{"body": "F3.b0", "grain": "length"}, {"body": "F4.b0", "count": 14},
           {"body": "F5.b0", "left_out": true}]}
{"cmd": "plan_saw_cuts", "drawing": "D1"}
{"cmd": "search_saw_savings", "drawing": "D1", "parameter": "depth", "from": 600, "to": 610, "step": 1}
{"cmd": "export_saw_plan", "drawing": "D1", "path": "plan.pdf"}
```

`plan_saw_cuts` without `drawing` makes a plan, of every visible sheet part
when `parts` is left out; with it, the fields given are changed and the plan
is computed again, with `drawing` alone from the design as it is now.

| Field | Meaning | A new plan's |
|---|---|---|
| `stocks` | The sheets there are: `width`, `height`, `count` (for each thickness and material; as many as needed when left out), `thickness` (only for parts of it) | one of 1220 × 2440 |
| `kerf` | What the saw takes away | 4 mm |
| `trim` | What is sawn off each edge of a sheet first | 0 |
| `narrow` | A strip over narrower than this is warned about | 10 mm |
| `parts` | `body`, `count` (the design's when left out), `grain`, `left_out`, `around` | every visible sheet part |

`grain` is the side of the part that runs along the sheet's longer side:
`length`, `width` or `free`. A part `left_out` is listed, not sawn. A part
that is not a rectangle is refused unless `around` saws the rectangle around
it. Lengths may be expressions with parameters. Parts of each thickness and
material get sheets of their own.

The layout takes the fewest sheets (of several sizes then the least area),
then leaves the largest piece over in one when it is at least a quarter of its
sheet, then has the least sawing: few cuts and fence settings, a sheet ripped
into strips rather than cut across whole. The same plan always gives the same layout. `bound` is a number of
sheets no plan can go below: `optimal` says that `count` reaches it. A part
larger than every sheet is refused by name.

The answer, and the query `{"query": "saw_plan", "drawing": "D1"}`: `count`,
`groups` (`thickness`, `material`, `count`, `bound`, `optimal`, `used`,
`largest_left_over`, `sheets` with `title`, `copies`, `parts`, `left_over`,
`steps` and `notes`), `warnings`; the query also has the plan's fields,
`not_in_plan` (visible sheet parts the plan does not know), `out_of_date`
(what has changed since it was computed) and `plates_to_convert`. The query
`saw_plan_parts` answers what a new plan would start with.

`search_saw_savings` tries a parameter's values and answers `values` (`value`,
`sheets`, `bound`, or a `problem`) and `changes`, where the number of sheets
changes (`last`, `sheets`, `next`, `next_sheets`). The design is as it was
afterwards. `export_saw_plan` writes the pages as a PDF; `export_drawing`
writes them as PDF or SVG.

Code: `core/model-drawing/src/straight_cuts.rs` (the layout),
`core/model-drawing/src/saw_pages.rs` (the pages),
`core/model-api/src/cut_sheets/saw.rs`. Tests: `straight_cuts_tests.rs`,
`saw_pages_tests.rs`, `sheet_parts_detected_tests.rs`, `cli.saw_plan`.
