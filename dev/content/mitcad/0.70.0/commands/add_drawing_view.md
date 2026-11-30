{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "add_drawing_view",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/add_drawing_view.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/add_drawing_view.json)

Drawings in the design

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/add_drawing_view.json)

## Native command JSON Schema

Adds a view to a sheet: a base view of the model, or a projected, section or detail view of another view; points in sheet mm. Not on a cut sheet. Result: the view's id and place. Its reference: model\_reference \{"command": "add\_drawing\_view"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_drawing_view" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` type ` | ` string ` | Yes | The view's type | enum: ` ["base", "projected", "section", "detail"] ` |
| ` at ` | ` array ` of (` number `) | No | Where the view's middle goes (a detail's centre); beside its parent or in the sheet's middle when left out: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` center ` | ` array ` of (` number `) | No | A detail's circle on its parent: its centre: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` center_marks ` | ` boolean ` | No | Centre marks and centre lines worked out from the model (on when left out) |  |
| ` direction ` | ` string \| object ` | No | A base view's direction: a standard view (front, back, top, bottom, left, right, iso, iso\_top\_left, iso\_bottom\_right, iso\_bottom\_left), \{"toward\_eye": \[x, y, z\], "x\_axis": \[x, y, z\]\} or \{"toward\_eye", "up"\} (a camera's); the front when left out |  |
| ` flip ` | ` boolean ` | No | A section seen the other way | default: ` false ` |
| ` hatch ` | ` boolean ` | No | A section's cut faces hatched (on when left out) |  |
| ` label ` | ` string ` | No | Its label; the default when left out |  |
| ` letter ` | ` string ` | No | A section's or a detail's letter; the next free one when left out |  |
| ` line ` | ` array ` of (` array ` of (` number `)) | No | A section's line on its parent: two sheet points \[\[x, y\], \[x, y\]\] | minItems: ` 2 `; maxItems: ` 2 ` |
| ` model_annotations ` | ` boolean ` | No | The model's annotations it sees square on (off when left out) |  |
| ` parent ` | ` integer ` | No | The view it comes from (projected, section and detail views) |  |
| ` radius ` | ` number ` | No | A detail's circle on its parent: its radius on the sheet, mm |  |
| ` retrieved_dimensions ` | ` boolean ` | No | The sketch dimensions it sees square on (off when left out) |  |
| ` scale ` | ` string \| number ` | No | "1:2", "2:1" or a positive number; "parent" for its parent's; "fit" for one that fits the sheet (a base view's) |  |
| ` sheet ` | ` integer ` | No | The sheet, from 0 (default 0) | minimum: ` 0 ` |
| ` side ` | ` string ` | No | A projected view's side of its parent; from at when left out | enum: ` ["right", "left", "above", "below", "above_right", "above_left", "below_right", "below_left"] ` |
| ` style ` | ` object ` | No | How the view is drawn |  |
| ` subject ` | ` object ` | No | What a base view shows: \{"type": "design"\} (the bodies shown now), \{"type": "occurrence", "occurrence": "O1/O4"\} or \{"type": "bodies", "bodies": \[\{"body": "F2.b0", "occurrence": "O1"\}\]\} |  |


### Structure: ` at `

- ` Array item ` — ` number `

### Structure: ` center `

- ` Array item ` — ` number `

### Structure: ` line `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` style `

- ` hidden_lines ` — ` boolean `: default: ` false `
- ` polygonal ` — ` boolean `: Projected from a triangulation (quicker on large bodies); default: ` false `
- ` shaded ` — ` boolean `: default: ` false `
- ` tangent_edges ` — ` boolean `: default: ` false `

### Structure: ` subject `

- ` type ` — ` string ` (required in this object): enum: ` ["design", "occurrence", "bodies"] `

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      120,
      150
    ],
    "cmd": "add_drawing_view",
    "direction": "front",
    "drawing": "D1",
    "scale": "1:2",
    "type": "base"
  },
  {
    "cmd": "add_drawing_view",
    "drawing": "D1",
    "parent": 1,
    "side": "right",
    "type": "projected"
  },
  {
    "cmd": "add_drawing_view",
    "drawing": "D1",
    "line": [
      [
        100,
        150
      ],
      [
        140,
        150
      ]
    ],
    "parent": 1,
    "type": "section"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a view to a sheet: a base view of the model, or a projected, section or detail view of another view; points in sheet mm. Not on a cut sheet. Result: the view's id and place. Its reference: model_reference {\"command\": \"add_drawing_view\"}.",
  "examples": [
    {
      "at": [
        120,
        150
      ],
      "cmd": "add_drawing_view",
      "direction": "front",
      "drawing": "D1",
      "scale": "1:2",
      "type": "base"
    },
    {
      "cmd": "add_drawing_view",
      "drawing": "D1",
      "parent": 1,
      "side": "right",
      "type": "projected"
    },
    {
      "cmd": "add_drawing_view",
      "drawing": "D1",
      "line": [
        [
          100,
          150
        ],
        [
          140,
          150
        ]
      ],
      "parent": 1,
      "type": "section"
    }
  ],
  "properties": {
    "at": {
      "description": "Where the view's middle goes (a detail's centre); beside its parent or in the sheet's middle when left out: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "center": {
      "description": "A detail's circle on its parent: its centre: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "center_marks": {
      "description": "Centre marks and centre lines worked out from the model (on when left out)",
      "type": "boolean"
    },
    "cmd": {
      "const": "add_drawing_view"
    },
    "direction": {
      "description": "A base view's direction: a standard view (front, back, top, bottom, left, right, iso, iso_top_left, iso_bottom_right, iso_bottom_left), {\"toward_eye\": [x, y, z], \"x_axis\": [x, y, z]} or {\"toward_eye\", \"up\"} (a camera's); the front when left out",
      "type": [
        "string",
        "object"
      ]
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "flip": {
      "default": false,
      "description": "A section seen the other way",
      "type": "boolean"
    },
    "hatch": {
      "description": "A section's cut faces hatched (on when left out)",
      "type": "boolean"
    },
    "label": {
      "description": "Its label; the default when left out",
      "type": "string"
    },
    "letter": {
      "description": "A section's or a detail's letter; the next free one when left out",
      "type": "string"
    },
    "line": {
      "description": "A section's line on its parent: two sheet points [[x, y], [x, y]]",
      "items": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "model_annotations": {
      "description": "The model's annotations it sees square on (off when left out)",
      "type": "boolean"
    },
    "parent": {
      "description": "The view it comes from (projected, section and detail views)",
      "type": "integer"
    },
    "radius": {
      "description": "A detail's circle on its parent: its radius on the sheet, mm",
      "type": "number"
    },
    "retrieved_dimensions": {
      "description": "The sketch dimensions it sees square on (off when left out)",
      "type": "boolean"
    },
    "scale": {
      "description": "\"1:2\", \"2:1\" or a positive number; \"parent\" for its parent's; \"fit\" for one that fits the sheet (a base view's)",
      "type": [
        "string",
        "number"
      ]
    },
    "sheet": {
      "description": "The sheet, from 0 (default 0)",
      "minimum": 0,
      "type": "integer"
    },
    "side": {
      "description": "A projected view's side of its parent; from at when left out",
      "enum": [
        "right",
        "left",
        "above",
        "below",
        "above_right",
        "above_left",
        "below_right",
        "below_left"
      ],
      "type": "string"
    },
    "style": {
      "additionalProperties": false,
      "description": "How the view is drawn",
      "properties": {
        "hidden_lines": {
          "default": false,
          "type": "boolean"
        },
        "polygonal": {
          "default": false,
          "description": "Projected from a triangulation (quicker on large bodies)",
          "type": "boolean"
        },
        "shaded": {
          "default": false,
          "type": "boolean"
        },
        "tangent_edges": {
          "default": false,
          "type": "boolean"
        }
      },
      "type": "object"
    },
    "subject": {
      "description": "What a base view shows: {\"type\": \"design\"} (the bodies shown now), {\"type\": \"occurrence\", \"occurrence\": \"O1/O4\"} or {\"type\": \"bodies\", \"bodies\": [{\"body\": \"F2.b0\", \"occurrence\": \"O1\"}]}",
      "properties": {
        "type": {
          "enum": [
            "design",
            "occurrence",
            "bodies"
          ],
          "type": "string"
        }
      },
      "required": [
        "type"
      ],
      "type": "object"
    },
    "type": {
      "description": "The view's type",
      "enum": [
        "base",
        "projected",
        "section",
        "detail"
      ],
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "type"
  ],
  "title": "add_drawing_view",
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

Drawings in the design

| Command | Fields | Result |
|---|---|---|
| `add_drawing_view` | `drawing`, `sheet` (0), `type`, and the fields of its type (below) | `view`; undo step `Add view 3 to Drawing1` |

## Drawings in the design

**Projected once, inside the command** (mitcad#1997). A view added or
edited is projected at the scale it keeps inside its command:
`add_drawing_view`, `edit_drawing_view` (all but a move or a label's
move) and `edit_drawing_sheet` (when its projection method turns views)
work their sheet out before they keep it, so the `drawing` query after
them takes every view from the cache, and the work is the command's job
in the application (its progress after 400 ms, its Cancel). A base view's
scale that fits the sheet (`"fit"`, left out, or `"parent"` on a base
view) comes from the boxes of its bodies seen along it, not from a
projection: the view is projected once, at that scale (only a kernel
without bodies' boxes projects it first to measure it). In a job the
kernel's projection is given up on a Cancel (OCCT's hidden-line removal
looks at no progress, `core/ffi/src/kernel/abandon.rs`) and the command
is refused (`the computation was canceled`), the drawing as it was; the
kernel's time limit (300 s, `MITCAD_KERNEL_TIME_LIMIT`) gives a
projection up too, and the view is then not drawn (its `error`). For
tests the job's delay (`RecomputeMonitor::set_test_delay`; the
application's `MITCAD_TEST_RECOMPUTE_DELAY_MS=add_drawing_view=3000`)
holds each projection that long, ending early on a cancel.

## Annotations on drawing views

**Views.** `add_drawing_view` and `edit_drawing_view` take
`center_marks` (on when a view is added: a centre mark on each circle
the view sees end on that turns half way round at least, a half hole's
too, concentric ones once, and a centreline on each round face it sees
from the side whose ends do; inside a detail's circle, outside breaks
and behind a section's plane only; a view without hidden lines marks only
the circles and round faces it draws, not the holes the part hides, such
as a cross hole seen from the side through a bar, mitcad#1286) and
`retrieved_dimensions` (off: the
dimensions of the sketches that shape the bodies the view shows (those
of the features that made or name them, and of their components'
features that neither make nor name a body), seen square on, where the
view shows them (behind a section's plane, in a detail's circle, beside
breaks), written by #702's engine; the root's drawings; not on pictorial
views). A component's sketch dimensions are drawn where its occurrences
put them: once for each placement of its bodies the view shows, through
that occurrence's transform (mitcad#744; a sketch of the drawing's own
component that made a body of another component where it is), and the
square-on test and the section, detail and break filters take them
there; the sheet's `sketch_dimensions` place them the same way. A sketch
dimension a view retrieves is not drawn again by the sheet's
`sketch_dimensions`. A view's deletion takes its annotations along.

## Cut sheets

The generic drawing commands work on a cut sheet's parts as on views:
`edit_drawing_view` with `place`, `move` or `rotation` (any other field
is refused), `delete_drawing_view`, `edit_drawing` (its name),
`delete_drawing`; `add_drawing_view` is refused. `export_drawing` with
the cut sheet as `drawing` writes it as `export_cut_sheet` does, without
labels.

## The model's items in drawing views

**A view's `model_annotations`** (`add_drawing_view`, `edit_drawing_view`;
off when left out; the `drawing` query's views and the file list it,
left out when off): the model's shown annotations whose plane the view
sees square on, each laid out by the drawing's engine (the same as the
drawing's own annotations: its paper text height, its defaults, the
drawing's decimals where the annotation has none) with the model's value,
format, tolerance, letter, frame and words, worked out whenever the sheet
is drawn, so they follow the model:

- a length (`distance`, `offset`, `axis_distance`, `center_distance`) a
  linear dimension between its measured ends, horizontal or vertical
  where they lie level or plumb in the view, else aligned; a radius and a
  diameter of their circle (end on, or from the side for a diameter on a
  leader); an angle between its rays;

- a note, a material or process note and a hole callout a note on a
  leader to the arrow's point with the model's lines; a datum label a
  datum label of its letter; a feature control frame a frame (one that
  stands under a dimension on a leader to that dimension's first point);

- a hole callout (and a frame under it) where the view sees its hole end
  on, whatever its own plane.
