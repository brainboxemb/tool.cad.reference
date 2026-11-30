{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "edit_drawing_view",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/edit_drawing_view.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/edit_drawing_view.json)

Drawings in the design

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/edit_drawing_view.json)

## Native command JSON Schema

Changes a view; what is given changes. On a cut sheet a part is moved and turned only (place, move, rotation). Its reference: model\_reference \{"command": "edit\_drawing\_view"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_drawing_view" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` view ` | ` integer ` | Yes | The view by its id in the drawing (the drawing query lists them) | minimum: ` 1 ` |
| ` add_break ` | ` object ` | No | A break: two sheet points whose coordinates along direction bound the band taken out |  |
| ` aligned ` | ` boolean ` | No | Kept in line with its parent |  |
| ` breaks ` | ` array ` of (` object `) | No | The breaks, all of them (an empty list removes them) |  |
| ` center ` | ` array ` of (` number `) | No | A detail's circle: its centre: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` center_marks ` | ` boolean ` | No | Centre marks and centre lines worked out from the model |  |
| ` direction ` | ` string \| object ` | No | A base view's direction: a standard view (front, back, top, bottom, left, right, iso, iso\_top\_left, iso\_bottom\_right, iso\_bottom\_left), \{"toward\_eye": \[x, y, z\], "x\_axis": \[x, y, z\]\} or \{"toward\_eye", "up"\} (a camera's); the front when left out |  |
| ` flip ` | ` boolean ` | No | A section seen the other way | default: ` false ` |
| ` hatch ` | ` boolean ` | No | A section's cut faces hatched |  |
| ` label ` | ` string ` | No | Its label; "" for the default |  |
| ` label_move ` | ` array ` of (` number `) | No | Its label moved by this on the sheet (a drag): \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` label_offset ` | ` array ` of (` number `) | No | Where its label goes from under the middle of its box, sheet mm; \[0, 0\] puts it back: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` letter ` | ` string ` | No | A section's or a detail's letter |  |
| ` model_annotations ` | ` boolean ` | No | The model's annotations it sees square on |  |
| ` move ` | ` array ` of (` number `) | No | Moved by this (a drag): \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` place ` | ` array ` of (` number `) | No | Its anchor's new place: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` radius ` | ` number ` | No | A detail's circle: its radius on the sheet, mm |  |
| ` retrieved_dimensions ` | ` boolean ` | No | The sketch dimensions it sees square on |  |
| ` rotation ` | ` number ` | No | How far it is turned on the sheet, degrees counter-clockwise |  |
| ` scale ` | ` string \| number ` | No | "1:2", "2:1" or a positive number; "parent" for its parent's; "fit" for one that fits the sheet (a base view's) |  |
| ` side ` | ` string ` | No | A projected view's side of its parent | enum: ` ["right", "left", "above", "below", "above_right", "above_left", "below_right", "below_left"] ` |
| ` style ` | ` object ` | No | How the view is drawn |  |
| ` subject ` | ` object ` | No | What a base view shows: \{"type": "design"\} (the bodies shown now), \{"type": "occurrence", "occurrence": "O1/O4"\} or \{"type": "bodies", "bodies": \[\{"body": "F2.b0", "occurrence": "O1"\}\]\} |  |


### Structure: ` add_break `

- ` direction ` — ` string ` (required in this object): enum: ` ["horizontal", "vertical"] `
- ` from ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `
- ` gap ` — ` number `: Paper left between the sides, mm (6)
- ` to ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` breaks `

- ` Array item ` — ` object `: A break: two sheet points whose coordinates along direction bound the band taken out
    - ` direction ` — ` string ` (required in this object): enum: ` ["horizontal", "vertical"] `
    - ` from ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
    - ` gap ` — ` number `: Paper left between the sides, mm (6)
    - ` to ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `

### Structure: ` center `

- ` Array item ` — ` number `

### Structure: ` label_move `

- ` Array item ` — ` number `

### Structure: ` label_offset `

- ` Array item ` — ` number `

### Structure: ` move `

- ` Array item ` — ` number `

### Structure: ` place `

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
    "cmd": "edit_drawing_view",
    "drawing": "D1",
    "scale": "1:1",
    "style": {
      "hidden_lines": true
    },
    "view": 2
  },
  {
    "cmd": "edit_drawing_view",
    "drawing": "D1",
    "move": [
      10,
      0
    ],
    "view": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a view; what is given changes. On a cut sheet a part is moved and turned only (place, move, rotation). Its reference: model_reference {\"command\": \"edit_drawing_view\"}.",
  "examples": [
    {
      "cmd": "edit_drawing_view",
      "drawing": "D1",
      "scale": "1:1",
      "style": {
        "hidden_lines": true
      },
      "view": 2
    },
    {
      "cmd": "edit_drawing_view",
      "drawing": "D1",
      "move": [
        10,
        0
      ],
      "view": 1
    }
  ],
  "properties": {
    "add_break": {
      "additionalProperties": false,
      "description": "A break: two sheet points whose coordinates along direction bound the band taken out",
      "properties": {
        "direction": {
          "enum": [
            "horizontal",
            "vertical"
          ],
          "type": "string"
        },
        "from": {
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "gap": {
          "description": "Paper left between the sides, mm (6)",
          "type": "number"
        },
        "to": {
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "direction",
        "from",
        "to"
      ],
      "type": "object"
    },
    "aligned": {
      "description": "Kept in line with its parent",
      "type": "boolean"
    },
    "breaks": {
      "description": "The breaks, all of them (an empty list removes them)",
      "items": {
        "additionalProperties": false,
        "description": "A break: two sheet points whose coordinates along direction bound the band taken out",
        "properties": {
          "direction": {
            "enum": [
              "horizontal",
              "vertical"
            ],
            "type": "string"
          },
          "from": {
            "items": {
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "gap": {
            "description": "Paper left between the sides, mm (6)",
            "type": "number"
          },
          "to": {
            "items": {
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          }
        },
        "required": [
          "direction",
          "from",
          "to"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "center": {
      "description": "A detail's circle: its centre: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "center_marks": {
      "description": "Centre marks and centre lines worked out from the model",
      "type": "boolean"
    },
    "cmd": {
      "const": "edit_drawing_view"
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
      "description": "A section's cut faces hatched",
      "type": "boolean"
    },
    "label": {
      "description": "Its label; \"\" for the default",
      "type": "string"
    },
    "label_move": {
      "description": "Its label moved by this on the sheet (a drag): [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "label_offset": {
      "description": "Where its label goes from under the middle of its box, sheet mm; [0, 0] puts it back: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "letter": {
      "description": "A section's or a detail's letter",
      "type": "string"
    },
    "model_annotations": {
      "description": "The model's annotations it sees square on",
      "type": "boolean"
    },
    "move": {
      "description": "Moved by this (a drag): [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "place": {
      "description": "Its anchor's new place: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "radius": {
      "description": "A detail's circle: its radius on the sheet, mm",
      "type": "number"
    },
    "retrieved_dimensions": {
      "description": "The sketch dimensions it sees square on",
      "type": "boolean"
    },
    "rotation": {
      "description": "How far it is turned on the sheet, degrees counter-clockwise",
      "type": "number"
    },
    "scale": {
      "description": "\"1:2\", \"2:1\" or a positive number; \"parent\" for its parent's; \"fit\" for one that fits the sheet (a base view's)",
      "type": [
        "string",
        "number"
      ]
    },
    "side": {
      "description": "A projected view's side of its parent",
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
    "view": {
      "description": "The view by its id in the drawing (the drawing query lists them)",
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "view"
  ],
  "title": "edit_drawing_view",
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
| `edit_drawing_view` | `drawing`, `view`, and what changes (below) | undo step `Move view 3 of Drawing1` (a move alone) or `Edit view 3 of Drawing1` |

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

**A drawing keeps what was put into it** (mitcad#1293, GitHub #144).
Visibility in the 3D view decides nothing a view draws: a view placed
with the whole component (`design`, the default) records the bodies
shown at that moment, each with its occurrence (none for the
component's own bodies), so that hiding or showing in the 3D view later
does not change it and a component added later does not appear in it;
more comes in only by editing the view (`edit_drawing_view` with
`subject`: the application's Shows list). `edit_drawing_view` with
`"subject": {"type": "design"}` records what the 3D view shows then
(the application's Update from Model; undo step `Update view 1 of
Drawing1` when nothing else changes); with nothing of the component
shown it is refused (`nothing of the design is shown in the 3D view: …`)
and the view keeps its subject. Its projected, section and detail views
follow, as they show their parent's subject. A recorded body or
occurrence that is deleted from the design leaves the view drawing the
rest with a warning naming it (`warnings` of the view, `the occurrence
O3 is gone`, `the body F9.b0 is gone`, and the sheet's `view 1: …`);
only a view with nothing of its subject left is not drawn (`error`).
A design file written before mitcad#1293 has no `subject` on such views
(the whole component, as the 3D view showed it): the first recompute
after it is read pins each of them to the bodies shown then, no undo
step and no change to save (a save writes the list), and the `recompute`
command's answer has one `info` notice per drawing pinned (`Drawing1 now
keeps what its views showed when the design was opened (2 bodies):
hiding, showing or adding components no longer changes them`;
`Document::take_drawing_notes`). The title block's material and mass are
those of the bodies the drawing's views show (its component's shown
bodies while it has no view). File › Export Drawing's layout records
its bodies where the 3D view shows them (wherever the design places
them when nowhere).

`edit_drawing_view` takes `place` (the anchor's new place) or `move`
(`[dx, dy]`, a drag), `scale` (`"parent"`: the parent's again; a base view, which has no
parent, takes the one that fits the sheet, as `"fit"` does), `style`,
`label` (`""`: the default), a base view's `direction` and `subject`, a
projected view's `side`, a section's `letter`, `hatch` and `flip`, a
detail's `center` and `radius` (on the sheet) and `letter`, `breaks` (all
of them, `[]` none) or `add_break`, and `aligned`. A view that moves
takes the views that come from it along. A projected or section view is
kept in line with its parent (`aligned`, true): one beside its parent
keeps its parent's y, one above or below its x (a section the axis its
view shares with the parent's; a view of a detail lines up with the
detail's centre); `"aligned": false` lets it go. A break:
`{"direction": "horizontal" | "vertical", "from": [x, y], "to": [x, y],
"gap": 6}`, two sheet points whose coordinates along the view's x
(horizontal) or y (vertical) bound the band taken out; the two sides
close up to `gap` millimetres of paper with a break line at each. A
break is its own view's: the views in line with it keep their length.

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

## Drawing defaults, sketches, patterns and turned views

**A view turned on the sheet.** `edit_drawing_view` takes `rotation`:
how far the view is turned on the sheet, degrees counter-clockwise
(normalised to -180 to 180), about the middle of its box, which stays
where it is (refused for a detail, which turns with its parent: `a
detail turns with its parent`). Its x axis turns the other way about
its direction to the eye (`DrawingSheet::axes`); a view from it takes
its parent's axes as turned, so a projected view looks from its side of
the turned view, and a projected view turned on its own no longer keeps
in line with its parent. An isometric view stays pictorial however it
is turned. The `drawing` query gives each view's `rotation`; files its
`rotation` (left out when 0). The view's group keeps its direction's id
(`view-front`).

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

## Curved outlines and extreme points on drawing views; labels moved

**A view's label moved.** A section's label (`SECTION A-A`), a detail's
(`DETAIL B (2:1)`) and any view's own `label` is drawn under the middle of
the view's box, moved by the view's `label_offset` (sheet mm), which
`edit_drawing_view` sets: `label_move` (a drag: added to it) or
`label_offset` (where it goes; `[0, 0]` puts it back under the view; undo
step `Move the label of view 2 of Drawing1` when nothing else changes).
The offset is from the label's own place, so it moves with the view. The
`drawing` query lists each view's `label_offset` (null when it was not
moved) and, on the sheet asked for, its `label_box` (on the sheet, where
the application starts a drag). Files: a view's `label_offset`, left out
when none.
