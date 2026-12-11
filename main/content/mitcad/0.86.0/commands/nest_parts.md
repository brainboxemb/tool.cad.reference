{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "nest_parts",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/nest_parts.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/nest_parts.json)

Nest Parts

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/nest_parts.json)

## Native command JSON Schema

Nests parts of the design on stock sheets for a CNC router and keeps the layout with the design: each part seen along its machined face, its outer outline packed on the stock with the spacing between parts and the clearance from the stock's edges, turned only along the stock's grain when it has one; one job thickness, parts of another thickness or without a flat top and underside listed. Each sheet (S01, S02, ...) gets a milling setup of its own named by the nest and the sheet; new setups copy the template setup's machine, post settings and operations. A new nest when nest is left out, else the nest given nested again with the fields given changed. One undo step. Result: nest, thickness, sheets, setups, copies, issues, warnings. Its reference: model\_reference \{"command": "nest\_parts"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "nest_parts" ` | Yes |  |  |
| ` edge ` | ` number ` | No | Between a part and its stock's boundary, mm; 10 when left out |  |
| ` name ` | ` string ` | No | Its name; Nest 1, Nest 2, ... for a new nest |  |
| ` nest ` | ` integer ` | No | The nest to nest again; a new nest when left out |  |
| ` parts ` | ` array ` of (` object `) | No | The parts with their counts | minItems: ` 1 ` |
| ` spacing ` | ` number ` | No | Between parts, mm; 6 when left out |  |
| ` stocks ` | ` array ` of (` object `) | No | The stock: rectangles and offcuts | minItems: ` 1 ` |
| ` template ` | ` integer \| string ` | No | A setup (its id or name) whose machine, post settings and operations the new sheets' setups copy |  |
| ` thickness ` | ` number \| null ` | No | The job's thickness, mm; null or left out for the parts' most common one |  |


### Structure: ` parts `

- ` Array item ` — ` object `: A body to nest, as an occurrence places it
    - ` body ` — ` string ` (required in this object): The body's uid (F2.b0)
    - ` count ` — ` integer `: How many copies; 1 when left out; minimum: ` 1 `
    - ` face ` — ` string `: The planar face machined from above; its largest when left out
    - ` grain ` — ` string `: Its grain: along the longer side of its outline, the shorter side, or free; left out, a BUILD panel's grain, else free; enum: ` ["length", "width", "free"] `
    - ` occurrence ` — ` string `: The occurrence path from the root that places it (O1/O4); left out for the root's bodies and a component placed once

### Structure: ` stocks `

- ` Array item ` — ` object `: A rectangle of a size, or an offcut drawn as a closed sketch profile without holes (filled before new sheets)
    - ` count ` — ` integer `: How many rectangles there are; as many as needed when left out; minimum: ` 1 `
    - ` grain ` — ` string `: Which way its grain runs; along the width when left out; enum: ` ["width", "height"] `
    - ` height ` — ` number `: A rectangle's height, mm
    - ` kind ` — ` string ` (required in this object): enum: ` ["rectangle", "offcut"] `
    - ` region ` — ` string `: An offcut's profile region key in the sketch
    - ` sketch ` — ` string `: An offcut's sketch (F7)
    - ` width ` — ` number `: A rectangle's width, mm

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "nest_parts",
    "parts": [
      {
        "body": "F2.b0",
        "count": 4,
        "grain": "length"
      }
    ],
    "spacing": 8,
    "stocks": [
      {
        "height": 1220,
        "kind": "rectangle",
        "width": 2440
      }
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Nests parts of the design on stock sheets for a CNC router and keeps the layout with the design: each part seen along its machined face, its outer outline packed on the stock with the spacing between parts and the clearance from the stock's edges, turned only along the stock's grain when it has one; one job thickness, parts of another thickness or without a flat top and underside listed. Each sheet (S01, S02, ...) gets a milling setup of its own named by the nest and the sheet; new setups copy the template setup's machine, post settings and operations. A new nest when nest is left out, else the nest given nested again with the fields given changed. One undo step. Result: nest, thickness, sheets, setups, copies, issues, warnings. Its reference: model_reference {\"command\": \"nest_parts\"}.",
  "examples": [
    {
      "cmd": "nest_parts",
      "parts": [
        {
          "body": "F2.b0",
          "count": 4,
          "grain": "length"
        }
      ],
      "spacing": 8,
      "stocks": [
        {
          "height": 1220,
          "kind": "rectangle",
          "width": 2440
        }
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "nest_parts"
    },
    "edge": {
      "description": "Between a part and its stock's boundary, mm; 10 when left out",
      "type": "number"
    },
    "name": {
      "description": "Its name; Nest 1, Nest 2, ... for a new nest",
      "type": "string"
    },
    "nest": {
      "description": "The nest to nest again; a new nest when left out",
      "type": "integer"
    },
    "parts": {
      "description": "The parts with their counts",
      "items": {
        "additionalProperties": false,
        "description": "A body to nest, as an occurrence places it",
        "properties": {
          "body": {
            "description": "The body's uid (F2.b0)",
            "type": "string"
          },
          "count": {
            "description": "How many copies; 1 when left out",
            "minimum": 1,
            "type": "integer"
          },
          "face": {
            "description": "The planar face machined from above; its largest when left out",
            "type": "string"
          },
          "grain": {
            "description": "Its grain: along the longer side of its outline, the shorter side, or free; left out, a BUILD panel's grain, else free",
            "enum": [
              "length",
              "width",
              "free"
            ],
            "type": "string"
          },
          "occurrence": {
            "description": "The occurrence path from the root that places it (O1/O4); left out for the root's bodies and a component placed once",
            "type": "string"
          }
        },
        "required": [
          "body"
        ],
        "type": "object"
      },
      "minItems": 1,
      "type": "array"
    },
    "spacing": {
      "description": "Between parts, mm; 6 when left out",
      "type": "number"
    },
    "stocks": {
      "description": "The stock: rectangles and offcuts",
      "items": {
        "additionalProperties": false,
        "description": "A rectangle of a size, or an offcut drawn as a closed sketch profile without holes (filled before new sheets)",
        "properties": {
          "count": {
            "description": "How many rectangles there are; as many as needed when left out",
            "minimum": 1,
            "type": "integer"
          },
          "grain": {
            "description": "Which way its grain runs; along the width when left out",
            "enum": [
              "width",
              "height"
            ],
            "type": "string"
          },
          "height": {
            "description": "A rectangle's height, mm",
            "type": "number"
          },
          "kind": {
            "enum": [
              "rectangle",
              "offcut"
            ],
            "type": "string"
          },
          "region": {
            "description": "An offcut's profile region key in the sketch",
            "type": "string"
          },
          "sketch": {
            "description": "An offcut's sketch (F7)",
            "type": "string"
          },
          "width": {
            "description": "A rectangle's width, mm",
            "type": "number"
          }
        },
        "required": [
          "kind"
        ],
        "type": "object"
      },
      "minItems": 1,
      "type": "array"
    },
    "template": {
      "description": "A setup (its id or name) whose machine, post settings and operations the new sheets' setups copy",
      "type": [
        "integer",
        "string"
      ]
    },
    "thickness": {
      "description": "The job's thickness, mm; null or left out for the parts' most common one",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "cmd"
  ],
  "title": "nest_parts",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Nest Parts

| Command | Fields | Result |
|---|---|---|
| `nest_parts` | `nest` (left out: a new nest), `name`, `parts`, `stocks`, `spacing` (mm, 6), `edge` (mm, 10), `thickness` (mm; null or left out: the parts' most common), `template` (a setup's id or name) | `{nest, thickness, sheets, setups, copies, issues, warnings}` |

## Nest Parts

`nest_parts` works the layout out and keeps it as it is, one undo step
(`Nest Parts`):

- Each part is seen along its face as a cut sheet's part is (the body's
  silhouette along the face's normal), and its outer outline is packed:
  pockets and blind holes are machining of the blank, not cuts of the
  outline. Its thickness is its extent along the normal; it has one
  nominal thickness when a planar face faces up at its top and one down
  at its bottom (within 0.01 mm). The job has one thickness: `thickness`,
  else the parts' most common one.

- The packing (`mitcad_model_drawing::nesting::nest`): the parts largest
  first, each on the first sheet in use where it fits at its lowest,
  then leftmost place, `spacing` from every other part and `edge` from
  its stock's boundary, its material within the stock's contour (a
  concave offcut too). Offcuts are in use from the start, so they fill
  before new sheets are taken; a new sheet is the stock size left that
  the parts that follow fill best. A part with grain turns only so that
  its grain runs along its stock's; a free part takes any quarter turn.
  Stocks of both grains are packed one grain at a time, the offcuts'
  grain first.

- `issues` lists what is not placed, one entry per part and reason,
  `{part, name, copies, kind, message}`: `thickness` (another thickness
  than the job's), `no_nominal_thickness`, `fits_no_stock` (larger than
  every stock, with its grain and the edge clearance), `no_stock_left`
  (the counted stock ran out) and `unreadable` (its body or outline
  cannot be worked out); `warnings` gives them in words.

- The sheets are `S01`, `S02`, … in the order taken (`S001` from 100
  sheets on); they lie side by side right of the design, their
  undersides at Z 0, each copy's body there with its machined face up.
  A copy's key is its sheet's id and its number on the sheet in reading
  order (`S03-7`).

- Each sheet has a milling setup named by the nest and the sheet's id
  (`Nest 1 S03`, `nest` `{nest, sheet}` in `cam_setups`): nested again, a
  sheet's setup that is there keeps its operations, a new one copies
  `template`'s machine, post settings and operations (none: a new
  setup's defaults), and the setups of sheets no longer there are
  deleted. A nest setup's bodies are the copies on its sheet where the
  layout places them and its stock is the sheet's box, as thick as the
  job (its own `bodies` and `stock` are not used). An operation's face,
  edges, sketch or point is picked on a part's source in the design; on
  the sheet it machines every copy of that source there, and adds
  nothing on a sheet without one, so that one operation suits every
  sheet. Generate, Simulate and Post Process work on the setup as on any
  other; its work zero is the stock's top corner at the lowest X and Y
  unless it is changed.

```json
{"cmd": "nest_parts",
 "parts": [{"body": "F2.b0", "occurrence": "O1", "count": 2, "grain": "length"},
           {"body": "F9.b0", "count": 6}],
 "stocks": [{"kind": "rectangle", "width": 2440, "height": 1220, "count": 4},
            {"kind": "rectangle", "width": 1220, "height": 610, "grain": "height"},
            {"kind": "offcut", "sketch": "F12", "region": "r{c1[c6,c2],…}"}],
 "spacing": 8, "edge": 10, "template": "Router"}
→ {"nest": 1, "thickness": 18, "sheets": ["S01", "S02"], "setups": [4, 5],
   "copies": 8, "issues": [], "warnings": []}
{"cmd": "export_nest_pdf", "nest": 1, "path": "/jobs/kitchen.pdf"}
→ {"path": "/jobs/kitchen.pdf", "nest": 1, "pages": 2, "copies": 8}
```

Code: `core/model-drawing/src/nesting.rs` (the packing and the PDF's
pages), `core/model/src/cam/nest.rs` (the nest as kept),
`core/model/src/document/cam/nest.rs` (`Document::put_cam_nest`,
`delete_cam_nest`, `cam_nests_json`, a nest setup's bodies, stock and
the moves of its inputs), `core/model-api/src/cut_sheets/nest.rs` (the
commands: each part's outline, thickness and grain, the stock's
contours, the layout). Tests: `core/model-drawing/src/nesting_tests.rs`
(spacing and edge clearance, a concave offcut filled first saving a new
sheet, grain, parts that fit no stock or run out of it, the stock size
filled best, a concave part, 57 pages with every part keyed),
`core/model-tests/cam/src/nest_3362_tests.rs` (a job of two components,
one placed twice, and the design's own bodies, with grain, two stock
sizes and an L-shaped offcut; the issues; the design file; 57 sheets
with a setup and a PDF page each; a nest setup's pocket generated,
simulated and posted where each copy lies).
