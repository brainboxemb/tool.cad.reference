{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "nest_parts",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/nest_parts.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/nest_parts.json)

Nest Parts

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/nest_parts.json)

## Native command JSON Schema

Nests parts of the design on stock sheets for a CNC router and keeps the layout with the design: each part seen along its machined face, its outer outline packed on the stock with the spacing between parts and the clearance from the stock's edges, turned only along the stock's grain when it has one; one job thickness, parts of another thickness or without a flat top and underside listed. Each sheet (S01, S02, ...) gets a milling setup of its own named by the nest and the sheet; new setups copy the template setup's machine, post settings and operations. A new nest when nest is left out, else the nest given nested again with the fields given changed. One undo step. Result: nest, thickness, sheets, used (how much of each sheet the parts cover, 0 to 1), setups, copies, issues, warnings. Its reference: model\_reference \{"command": "nest\_parts"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "nest_parts" ` | Yes |  |  |
| ` edge ` | ` number \| string ` | No | Between a part and its stock's boundary; 10 mm when left out; mm or an expression |  |
| ` name ` | ` string ` | No | Its name; Nest 1, Nest 2, ... for a new nest |  |
| ` nest ` | ` integer ` | No | The nest to nest again; a new nest when left out |  |
| ` parts ` | ` array ` of (` object `) | No | The parts with their counts | minItems: ` 1 ` |
| ` places ` | ` array ` of (` object `) | No | Fixed places, one per copy of each part: nothing is packed, every copy lies on one sheet of the first stock (a rectangle) where its place puts it. Each \{part (the part's index), middle (\[x, y\] mm from the stock's lower left corner: where the middle of the copy's outline box goes), rotation (degrees counter-clockwise about that middle, 0 when left out)\}. An empty list takes the places away; left out, a nest nested again keeps them unless parts are given |  |
| ` spacing ` | ` number \| string ` | No | Between parts; 6 mm when left out; mm or an expression |  |
| ` stocks ` | ` array ` of (` object `) | No | The stock: rectangles and offcuts | minItems: ` 1 ` |
| ` template ` | ` integer \| string ` | No | A setup (its id or name) whose machine, post settings and operations the new sheets' setups copy |  |
| ` thickness ` | ` number \| string \| null ` | No | The job's thickness, mm or an expression; null or left out for the parts' most common one |  |


### Structure: ` parts `

- ` Array item ` — ` object `: A body to nest, as an occurrence places it
    - ` body ` — ` string ` (required in this object): The body's uid (F2.b0)
    - ` count ` — ` integer `: How many copies; 1 when left out; minimum: ` 1 `
    - ` face ` — ` string `: The planar face machined from above; its largest when left out
    - ` grain ` — ` string `: Its grain: along the longer side of its outline, the shorter side, or free; left out, a BUILD panel's grain, else free; enum: ` ["length", "width", "free"] `
    - ` occurrence ` — ` string `: The occurrence path from the root that places it (O1/O4); left out for the root's bodies and a component placed once

### Structure: ` places `

- ` Array item ` — ` object `
    - ` middle ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
    - ` part ` — ` integer ` (required in this object): minimum: ` 0 `
    - ` rotation ` — ` number `

### Structure: ` stocks `

- ` Array item ` — ` object `: A rectangle of a size, or an offcut drawn as a closed sketch profile without holes (filled before new sheets)
    - ` count ` — ` integer `: How many rectangles there are; as many as needed when left out; minimum: ` 1 `
    - ` grain ` — ` string `: Which way its grain runs; along the width when left out; enum: ` ["width", "height"] `
    - ` height ` — ` number \| string `: A rectangle's height; mm or an expression
    - ` kind ` — ` string ` (required in this object): enum: ` ["rectangle", "offcut"] `
    - ` region ` — ` string `: An offcut's profile region key in the sketch
    - ` sketch ` — ` string `: An offcut's sketch (F7)
    - ` width ` — ` number \| string `: A rectangle's width; mm or an expression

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
  "description": "Nests parts of the design on stock sheets for a CNC router and keeps the layout with the design: each part seen along its machined face, its outer outline packed on the stock with the spacing between parts and the clearance from the stock's edges, turned only along the stock's grain when it has one; one job thickness, parts of another thickness or without a flat top and underside listed. Each sheet (S01, S02, ...) gets a milling setup of its own named by the nest and the sheet; new setups copy the template setup's machine, post settings and operations. A new nest when nest is left out, else the nest given nested again with the fields given changed. One undo step. Result: nest, thickness, sheets, used (how much of each sheet the parts cover, 0 to 1), setups, copies, issues, warnings. Its reference: model_reference {\"command\": \"nest_parts\"}.",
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
      "description": "Between a part and its stock's boundary; 10 mm when left out; mm or an expression",
      "type": [
        "number",
        "string"
      ]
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
    "places": {
      "description": "Fixed places, one per copy of each part: nothing is packed, every copy lies on one sheet of the first stock (a rectangle) where its place puts it. Each {part (the part's index), middle ([x, y] mm from the stock's lower left corner: where the middle of the copy's outline box goes), rotation (degrees counter-clockwise about that middle, 0 when left out)}. An empty list takes the places away; left out, a nest nested again keeps them unless parts are given",
      "items": {
        "additionalProperties": false,
        "properties": {
          "middle": {
            "items": {
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "part": {
            "minimum": 0,
            "type": "integer"
          },
          "rotation": {
            "type": "number"
          }
        },
        "required": [
          "part",
          "middle"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "spacing": {
      "description": "Between parts; 6 mm when left out; mm or an expression",
      "type": [
        "number",
        "string"
      ]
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
            "description": "A rectangle's height; mm or an expression",
            "type": [
              "number",
              "string"
            ]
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
            "description": "A rectangle's width; mm or an expression",
            "type": [
              "number",
              "string"
            ]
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
      "description": "The job's thickness, mm or an expression; null or left out for the parts' most common one",
      "type": [
        "number",
        "string",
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Nest Parts

| Command | Fields | Result |
|---|---|---|
| `nest_parts` | `nest` (left out: a new nest, named `Nest <n>`; given: that nest laid out again, each field left out keeping the nest's), `name`, `parts`, `stocks`, `spacing` (6 mm), `edge` (10 mm), `thickness` (null or left out: the parts' most common, also when they change), each a number of mm or [an expression](#a-nests-lengths), `template` (a setup's id or name), `places` (fixed places, one per copy of each part, `{part, middle, rotation}`: the part's index, where the middle of the copy's outline box goes in mm from the first stock's lower left corner, its turn in degrees; nothing is packed and every copy lies on one sheet of the first stock, a rectangle; [] takes them away; left out, kept unless `parts` is given; Insert Sheet Parts' Keep Layout, [sheet-metal.md](sheet-metal.md#insert-sheet-parts-keep-layout)) | `{nest, thickness, sheets, used, setups, copies, issues, warnings}` (`used`: how much of each sheet its parts cover, 0 to 1); undo step `Nest Parts`. Refused: no part ("A nest needs a part."), no stock ("A nest needs a stock sheet or an offcut."), an unknown nest ("There is no such nest.") |

## Wing parts

`nest_wing_production` nests the flat parts on sheets of `width` along the
grain and `height`, a [nest](manufacturing.md) for each group, with
`spacing` and `edge` as `nest_parts` has them. Called again after an edit it
nests the same nests again and deletes those of groups that are gone. The
answer: `nests`, each as `nest_parts` gives it with `name` and `marks`, and
`removed`. One undo step.

### Insert Sheet Parts > Insert Sheet Parts: Keep Layout

With `keep_layout` the parts are also laid out as the drawing has them, for
the laser and the router; the components stay free to move and join for
assembly:

- A CAM nest per thickness of the flat parts (`nest_parts` with `places`,
  [Nest Parts](manufacturing.md#nest-parts)): one sheet of the same size,
  each copy where the drawing has it, its setup machining them there.
  Folded parts are left out of the nests, with a warning. The source
  sketch may be in any component: each part goes to the nest by its
  occurrence path from the root (`O1/O4`). Of a component placed several
  times the nest takes its first placement, the one its cut sheet is seen
  in, so each profile is cut once.

## Nest Parts

```json
{"cmd": "nest_parts",
 "parts": [{"body": "F2.b0", "occurrence": "O1", "count": 2, "grain": "length"},
           {"body": "F9.b0", "count": 6}],
 "stocks": [{"kind": "rectangle", "width": 2440, "height": 1220, "count": 4},
            {"kind": "rectangle", "width": 1220, "height": 610, "grain": "height"},
            {"kind": "offcut", "sketch": "F12", "region": "r{c1[c6,c2],…}"}],
 "spacing": 8, "edge": 10, "template": "Router"}
→ {"nest": 1, "thickness": 18, "sheets": ["S01", "S02"], "used": [0.82, 0.31],
   "setups": [4, 5],
   "copies": 8, "issues": [], "warnings": []}
{"cmd": "export_nest_pdf", "nest": 1, "path": "/jobs/kitchen.pdf"}
→ {"path": "/jobs/kitchen.pdf", "nest": 1, "pages": 2, "copies": 8}
```

### Nest Parts > A nest's layout

`nest_parts` works the layout out and keeps it as it is, one undo step:

- Each part is seen along its face as a cut sheet's part is (the body's
  silhouette along the face's normal), and its outer outline is packed:
  pockets and blind holes are machining of the blank, not cuts of the
  outline. Its thickness is its extent along the normal; it has one
  nominal thickness when a planar face faces up at its top and one down
  at its bottom (within 0.01 mm). The job has one thickness: `thickness`,
  else the parts' most common one.

- The packing (`mitcad_model_drawing::nesting::nest`, the one engine cut
  sheets are nested with too, [`nest_cut_sheet`](sheet-metal.md#nest_cut_sheet)):
  the parts largest
  first, each on the first sheet in use where it fits at its lowest,
  then leftmost place, `spacing` from every other part and `edge` from
  its stock's boundary, its material within the stock's contour (a
  concave offcut too). Offcuts are in use from the start, so they fill
  before new sheets are taken; a new sheet is the stock size left that
  the parts that follow fill best. A part with grain turns only so that
  its grain runs along its stock's; a free part takes any quarter turn.
  Stocks of both grains are packed one grain at a time, the offcuts'
  grain first. No part goes into another's hole: the router cuts the
  sheet's outlines in no set order, and what a cut hole held would be loose.

- In the application's job a nesting shows how far it has come and Cancel
  stops it; the design is then as it was.

- `issues` lists what is not placed, one entry per part and reason,
  `{part, name, copies, kind, message}`: `thickness` (another thickness
  than the job's), `no_nominal_thickness`, `fits_no_stock` (larger than
  every stock, with its grain and the edge clearance: "The component fits
  on none of the stock, with its grain and the edge clearance."),
  `no_stock_left` (the counted stock ran out) and `unreadable` (its body
  or outline cannot be worked out); `warnings` gives them in words.

- The sheets are `S01`, `S02`, … in the order taken (`S001` from 100
  sheets on); they lie side by side right of the design, their
  undersides at Z 0, each copy's body there with its machined face up.
  A copy's key is its sheet's id and its number on the sheet in reading
  order (`S03-7`).

### Nest Parts > A nest's lengths

Nothing moves by itself: `out_of_date` in `cam_nests`, and in the `nest` of
its sheets' setups in `cam_setups` when there is a reason, says `A length the
components were nested with has changed.`, `A length of the nest cannot be worked
out any more.` or `A component has another size than when it was nested.`
`nest_parts` with the `nest` alone lays it out again. The layout keeps the
lengths it was worked out with (`lengths`) only when one is an expression.

## CAM: Copies of operations and setups

- **What follows what.** Copies made together keep following each other: a
  rest machining (Rest Machining, or Adaptive Clearing's and 3D
  Roughing's) follows the copy of its chosen operation, a V-Carve
  Clearance clears for the copy of its V-Carve, and a copied setup's
  toolpath patterns and manual G-code name the copies. A copy put into its
  original's setup without the operation it follows follows the same one
  as the original. Otherwise it follows none, its name is in
  `follows_none`, and Generate refuses it until one is chosen. The same
  holds for `cam_operation_duplicate`, `cam_template_insert` (where the
  name is in `needs_picks`) and the setups `nest_parts` makes from a
  template.
