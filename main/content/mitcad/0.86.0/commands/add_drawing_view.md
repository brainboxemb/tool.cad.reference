{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "add_drawing_view",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/add_drawing_view.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/add_drawing_view.json)

Drawings in the design

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/add_drawing_view.json)

## Native command JSON Schema

Adds a view to a sheet: a base view of the model, or a projected, section or detail view of another view; points in sheet mm. Not on a cut sheet. Result: the view's id and place. Its reference: model\_reference \{"command": "add\_drawing\_view"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_drawing_view" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` type ` | ` string ` | Yes | The view's type | enum: ` ["base", "projected", "section", "detail"] ` |
| ` at ` | ` array ` of (` number `) | No | Where the view's middle goes (a detail's centre); beside its parent or in the sheet's middle when left out: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` bounded ` | ` boolean ` | No | A section limited to its line: only that stretch is cut and hatched, and its mark runs along it (a half section: from an outside edge to the symmetry axis); the whole plane, marked across the whole parent, when false; the drawing's sections\_along\_line when left out |  |
| ` camera ` | ` object ` | No | A base view seen as the 3D view's camera sees it: toward the eye and up in the design's coordinates, turned into the view's frame (instead of direction) |  |
| ` center ` | ` array ` of (` number `) | No | A detail's circle on its parent: its centre: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` center_marks ` | ` boolean ` | No | Centre marks and centre lines worked out from the model (on when left out) |  |
| ` cut ` | ` string ` | No | What path makes (offset when left out) | enum: ` ["offset", "angled"] ` |
| ` direction ` | ` string \| object ` | No | A base view's direction: a standard view (front, back, top, bottom, left, right, iso, iso\_top\_left, iso\_bottom\_right, iso\_bottom\_left), \{"toward\_eye": \[x, y, z\], "x\_axis": \[x, y, z\]\} or \{"toward\_eye", "up"\} (a camera's); the front when left out |  |
| ` explode ` | ` string ` | No | A base view's explode view by name: its subject at the explode's places with thin phantom trail lines; assembled when left out |  |
| ` flip ` | ` boolean ` | No | A section seen the other way | default: ` false ` |
| ` frame ` | ` string ` | No | What a base view is oriented in: component (the shown occurrence's own origin and axes, so it keeps its orientation when the occurrence moves or turns; only for an occurrence subject) or assembly (the drawing's component's); the default is component for an occurrence subject and assembly otherwise. Its direction's axes are this frame's | enum: ` ["component", "assembly"] ` |
| ` hatch ` | ` boolean ` | No | A section's cut faces hatched (on when left out) |  |
| ` label ` | ` string ` | No | Its label; the default when left out |  |
| ` letter ` | ` string ` | No | A section's or a detail's letter; the next free one when left out |  |
| ` line ` | ` array ` of (` array ` of (` number `)) | No | A section's line on its parent: two sheet points \[\[x, y\], \[x, y\]\] | minItems: ` 2 `; maxItems: ` 2 ` |
| ` model_annotations ` | ` boolean ` | No | The model's annotations it sees square on (off when left out) |  |
| ` parent ` | ` integer ` | No | The view it comes from (projected, section and detail views) |  |
| ` path ` | ` array ` of (` array ` of (` number `)) | No | A section's cutting line of more than one leg on its parent, in place of line: its corners, sheet points \[\[x, y\], \[x, y\], ...\]; an offset section's are squared into legs along the line and jogs across it, an angled section's are three (start, bend, end) | minItems: ` 3 ` |
| ` placement ` | ` string ` | No | A cross-section drawn as a view of its own (removed; when left out) or turned a quarter onto its line on the parent and drawn there at the parent's scale, without label or section line (revolved; makes it a cross-section when section\_type is left out) | enum: ` ["removed", "revolved"] ` |
| ` radius ` | ` number ` | No | A detail's circle on its parent: its radius on the sheet, mm |  |
| ` retrieved_dimensions ` | ` boolean ` | No | The sketch dimensions it sees square on (off when left out) |  |
| ` scale ` | ` string \| number ` | No | "1:2", "2:1" or a positive number; "parent" for its parent's; "fit" for one that fits the sheet (a base view's) |  |
| ` section_type ` | ` string ` | No | A section view (what lies in the plane and behind it; when left out) or a cross-section (only what lies in the plane: the cut faces, hatched, and their outlines) | enum: ` ["view", "cross_section"] ` |
| ` sheet ` | ` integer ` | No | The sheet, from 0 (default 0) | minimum: ` 0 ` |
| ` side ` | ` string ` | No | A projected view's side of its parent; from at when left out | enum: ` ["right", "left", "above", "below", "above_right", "above_left", "below_right", "below_left"] ` |
| ` style ` | ` object ` | No | How the view is drawn |  |
| ` subject ` | ` object ` | No | What a base view shows: \{"type": "design"\} (the bodies shown now), \{"type": "occurrence", "occurrence": "O1/O4"\} or \{"type": "bodies", "bodies": \[\{"body": "F2.b0", "occurrence": "O1"\}\]\} or a sheet-metal body's Flat Pattern \{"type": "flat\_pattern", "body": "F3.b0", "occurrence": "O1", "bend\_notes": false\} (its developed blank seen square on with its bend lines; occurrence and bend\_notes optional) |  |


### Structure: ` at `

- ` Array item ` — ` number `

### Structure: ` camera `

- ` toward_eye ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` up ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `

### Structure: ` center `

- ` Array item ` — ` number `

### Structure: ` line `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` path `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` style `

- ` hidden_lines ` — ` boolean `: default: ` false `
- ` polygonal ` — ` boolean `: Projected from a triangulation (quicker on large bodies); default: ` false `
- ` shaded ` — ` boolean `: default: ` false `
- ` tangent_edges ` — ` boolean `: default: ` false `

### Structure: ` subject `

- ` type ` — ` string ` (required in this object): enum: ` ["design", "occurrence", "bodies", "flat_pattern"] `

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
  },
  {
    "cmd": "add_drawing_view",
    "cut": "offset",
    "drawing": "D1",
    "parent": 1,
    "path": [
      [
        90,
        140
      ],
      [
        110,
        140
      ],
      [
        110,
        155
      ],
      [
        130,
        155
      ]
    ],
    "type": "section"
  },
  {
    "cmd": "add_drawing_view",
    "direction": "right",
    "drawing": "D1",
    "frame": "component",
    "subject": {
      "occurrence": "O2",
      "type": "occurrence"
    },
    "type": "base"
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
    },
    {
      "cmd": "add_drawing_view",
      "cut": "offset",
      "drawing": "D1",
      "parent": 1,
      "path": [
        [
          90,
          140
        ],
        [
          110,
          140
        ],
        [
          110,
          155
        ],
        [
          130,
          155
        ]
      ],
      "type": "section"
    },
    {
      "cmd": "add_drawing_view",
      "direction": "right",
      "drawing": "D1",
      "frame": "component",
      "subject": {
        "occurrence": "O2",
        "type": "occurrence"
      },
      "type": "base"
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
    "bounded": {
      "description": "A section limited to its line: only that stretch is cut and hatched, and its mark runs along it (a half section: from an outside edge to the symmetry axis); the whole plane, marked across the whole parent, when false; the drawing's sections_along_line when left out",
      "type": "boolean"
    },
    "camera": {
      "additionalProperties": false,
      "description": "A base view seen as the 3D view's camera sees it: toward the eye and up in the design's coordinates, turned into the view's frame (instead of direction)",
      "properties": {
        "toward_eye": {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "up": {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "toward_eye",
        "up"
      ],
      "type": "object"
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
    "cut": {
      "description": "What path makes (offset when left out)",
      "enum": [
        "offset",
        "angled"
      ],
      "type": "string"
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
    "explode": {
      "description": "A base view's explode view by name: its subject at the explode's places with thin phantom trail lines; assembled when left out",
      "type": "string"
    },
    "flip": {
      "default": false,
      "description": "A section seen the other way",
      "type": "boolean"
    },
    "frame": {
      "description": "What a base view is oriented in: component (the shown occurrence's own origin and axes, so it keeps its orientation when the occurrence moves or turns; only for an occurrence subject) or assembly (the drawing's component's); the default is component for an occurrence subject and assembly otherwise. Its direction's axes are this frame's",
      "enum": [
        "component",
        "assembly"
      ],
      "type": "string"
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
    "path": {
      "description": "A section's cutting line of more than one leg on its parent, in place of line: its corners, sheet points [[x, y], [x, y], ...]; an offset section's are squared into legs along the line and jogs across it, an angled section's are three (start, bend, end)",
      "items": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "minItems": 3,
      "type": "array"
    },
    "placement": {
      "description": "A cross-section drawn as a view of its own (removed; when left out) or turned a quarter onto its line on the parent and drawn there at the parent's scale, without label or section line (revolved; makes it a cross-section when section_type is left out)",
      "enum": [
        "removed",
        "revolved"
      ],
      "type": "string"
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
    "section_type": {
      "description": "A section view (what lies in the plane and behind it; when left out) or a cross-section (only what lies in the plane: the cut faces, hatched, and their outlines)",
      "enum": [
        "view",
        "cross_section"
      ],
      "type": "string"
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
      "description": "What a base view shows: {\"type\": \"design\"} (the bodies shown now), {\"type\": \"occurrence\", \"occurrence\": \"O1/O4\"} or {\"type\": \"bodies\", \"bodies\": [{\"body\": \"F2.b0\", \"occurrence\": \"O1\"}]} or a sheet-metal body's Flat Pattern {\"type\": \"flat_pattern\", \"body\": \"F3.b0\", \"occurrence\": \"O1\", \"bend_notes\": false} (its developed blank seen square on with its bend lines; occurrence and bend_notes optional)",
      "properties": {
        "type": {
          "enum": [
            "design",
            "occurrence",
            "bodies",
            "flat_pattern"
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

## Exploded views

**Drawings.** A base view of a drawing (`add_drawing_view`,
`edit_drawing_view`: `explode`, a view's name; `""` assembled again)
shows its subject at the explode's places, every step done: each body
moved by its occurrence's offset, and the trail lines as thin phantom
lines (ISO 128 type 05, narrow) cut by a detail's circle and breaks as
the edges are. Its projected, section and detail views show their base
view's explode (giving one of them `explode` is refused). The explode
view must be of the drawing's component. Balloons and the parts list work
on it as on an assembled view. The `drawing` query gives each view's
`explode` (its base view's). An explode view that is gone draws the view
assembled, with a warning.

## Flat Pattern views

A base view of a drawing can show a sheet-metal body's Flat Pattern, so
that the flat blank is dimensioned on a drawing sheet: `add_drawing_view`
(and `edit_drawing_view`) with `"subject": {"type": "flat_pattern",
"body": "F3.b0"}`, with the body's `occurrence` (a path from the drawing's
component, as a chosen body's; left out: wherever the design places it)
and `"bend_notes": false` to leave its bend notes out (on when left out,
not written then). The blank is the body's Flat Pattern with its own
settings (fixed panel, x axis, Seen From side; a new item's when the body
has none), as the cut sheet's Flat Pattern parts and the DXF take it
(`Document::developed_flat_pattern`).

- **Its direction is the pattern's.** The view looks square onto the
  developed solid along the pattern's frame where the body is placed:
  the view's x is the frame's x and its y the frame's y (the direction to
  the eye their cross product), so that it is the flat picture the cut
  sheet and the DXF draw, mirrored when the pattern is seen from the back.
  Whatever `direction` `add_drawing_view` is given is replaced by it (it
  is written as a given `{"toward_eye", "x_axis"}`); whenever the sheet is
  drawn it follows the pattern (a moved body, another fixed panel or
  side), and the `drawing` query's `direction` is the one it is drawn
  with. `edit_drawing_view` with a `direction` for it is refused (`a Flat
  Pattern view looks square onto its blank: its orientation follows the
  Flat Pattern`); its `scale`, `rotation`, `label`, breaks, style and line
  styles work as on any base view.

- **No projected or section views** come from it (a flat blank's side
  views add little): `add_drawing_view` of one is refused (`view 2: a
  Flat Pattern view has no projected or section views`); details of it
  are drawn as of any view, with its bend lines and the notes inside
  their circle.

Tested by `core/model-tests/drawing-views/src/flat_pattern_view_tests.rs`
(a flat sheet on the mock kernel: the blank square on whatever direction
is given, the direction edit and a projected view refused, a turned view,
the notes off and on, refused on a view of the folded body, a wider
sketch and the back side followed, the view kept with the reason in words
under a scale and drawn again after it, the design file round trip, a
body that is no sheet refused in words), the CLI script
`tools/cli/tests/drawing_flat_pattern_view.json` (an L through OCCT: its
blank's size, its down bend in the phantom pattern with its note, a
dimension of the bend line and one of the blank's developed length picked
on the sheet, the back side's up bend in the chain pattern, a longer
flange followed, the notes off, the view broken under a scale and drawn
again once it is suppressed), `compose.rs`'s unit test (the pens, the
notes' words and their reading direction) and the UI test
`tools/ui-scripts/drawing-flat-pattern-view.mitcad-ui` on Linux, Windows
and macOS (app/COMMANDS.md, "Base View"). The application also places
one with Flat Pattern View on the drawing and Create Drawing of Flat
Pattern from the model (mitcad#2446, app/COMMANDS.md; the UI test
`tools/ui-scripts/drawing-flat-pattern-commands.mitcad-ui`), each the
same `add_drawing_view`.

## A section limited to its line

`add_drawing_view` of a `section` takes `bounded` (false): limited to its
line. Then only what lies on the normal's side **and** within the line's
stretch goes (the prism of that stretch of the plane along the normal, as
deep as the part), and only that stretch of the plane is cut and hatched;
the rest of the part stays whole and is drawn as seen. A flange cut along
a radius from beyond its rim to near its middle shows the upper profile
hatched and the lower half seen from outside, its holes hidden. The mark
on the parent runs along the line as drawn. `edit_drawing_view` takes
`bounded` (true or false) for a section that has its line on a parent
(`view 3 has no line on a parent view to limit its section to`
otherwise); any other view refuses it (`view 1 has no section line`).
The `drawing` query gives a section's `bounded`.

## Drawing center line ends, section letters and Drawing settings

**Drawing settings.** `edit_drawing` takes, besides `decimals`,
`text_height` and `standard`: `center_pattern` (the pattern of the center
marks and centerlines added by hand whose own is Auto; `null` for long
dash dotted), `center_reach` (paper mm, -100 to 100, added to every end
of those center marks and centerlines; `null`: 0), `letter_gap` (how far
a section's letters stand behind their arrows, paper mm, 0 to 100; `null`:
1.5), `sections_along_line` (new section views are made with `bounded`
true when `add_drawing_view` leaves `bounded` out) and `drag_box` (Show
Dimension Drag Box, read by the app). They are stored in the drawing's
`defaults` and listed by the `drawing` query under the same names. A
dimension's own `format.decimals` still wins over the drawing's
`decimals`, and clearing it takes the drawing's again (mitcad#729).

## Out-of-date views

- `add_drawing_view` with the whole design (`subject` left out or
  `design`) records the component's scope; with a list of bodies,
  `chosen`. `add_drawing` with a `layout` of the bodies shown records the
  whole design's; with `bodies` or `per_body`, `chosen`. A design file
  written before mitcad#1293 has its views pinned when it opens, now with
  the whole component's scope.

### Drawing views oriented in their component, and linked drawing views > Orient In: a base view's frame

`add_drawing_view` and `edit_drawing_view` take `frame`:
`"component"` or `"assembly"`, a base view's only (another view's is its
base view's; "only a base view is oriented in a frame of its own").

Left out on `add_drawing_view`: `component` for a single occurrence,
`assembly` for the whole design or chosen bodies. `component` with
another subject is refused: "a view is oriented in its component only
when it shows one occurrence: choose the occurrence to show, or orient it
in the assembly". `edit_drawing_view` that changes `subject` away from a
single occurrence sets the frame back to `assembly`. A view saved without
the field (every view of a drawing before this change) opens as
`assembly`, as it was, and can be switched; the file keeps the field only
when it is `component`. Switching the frame of a base view maps its
section views' planes and its detail views' circle centres with it, so
that they still cut and enlarge the same place of the model.

```json
{"cmd": "add_drawing_view", "drawing": "D1", "type": "base", "subject": {"type": "occurrence", "occurrence": "O2"}, "direction": "right"}
{"cmd": "edit_drawing_view", "drawing": "D1", "view": 1, "frame": "assembly"}
{"cmd": "edit_drawing_view", "drawing": "D1", "view": 1, "camera": {"toward_eye": [1, -1, 1], "up": [0, 0, 1]}}
```

Code: `core/model/src/drawing/def.rs` (`ViewFrame`, `DrawingSheet::frame`),
`core/model-api/src/drawings.rs` (`frame_back`, `camera_direction`,
`evaluate_views`, `box_fitting_scale`). Tests:
`core/model-tests/drawing-views/src/model_follow_tests.rs`
(`a_moved_occurrence_takes_the_drawings_views_dimensions_and_balloons_along`:
the turned, moved and re-placed occurrence),
`core/model-tests/drawing-views/src/view_frame_tests.rs`.

## Offset and angled sections, section lines drawn again, arrows moved

- **`add_drawing_view`** with `type: "section"` takes `path` (three sheet
  points or more on the parent, in place of `line`) and `cut`:
  - `"offset"` (Offset Section, the default with `path`): legs along the
    line at different depths, joined by jogs across it. The corners are
    squared to the first leg (each step taken along or across it, steps
    the same way joined, jogs at the ends left out); at least two legs
    along the line, running one way, are needed ("an offset section has
    legs along its line at two depths at least, joined across it").
  - `"angled"` (Angled Section): exactly three corners, the start, the
    bend and the end, the legs at an angle of a degree or more ("an
    angled section's legs meet at an angle").

## Cross-sections beside section views

- `add_drawing_view` with `"type": "section"` takes `section_type`
  (`"view"`, the default, or `"cross_section"`) and `placement`
  (`"removed"`, the default, or `"revolved"`). A revolved section is a
  cross-section: `placement: "revolved"` alone makes one, and
  `"section_type": "view"` with it is refused (`only a cross-section is
  revolved onto its line`). A revolved section needs its line on a parent
  the parent sees edge on, and ignores `at`.

## Cross-sections along offset and angled lines, revolved ones narrow

A removed cross-section (mitcad#3892) may be cut along a line of more than
one leg (an offset or angled section, mitcad#3954): `add_drawing_view`
with `"section_type": "cross_section"` and a `path` makes one, and
`edit_drawing_view` with `"section_type": "cross_section"` makes a section
view along such a line one (one undo step). It draws each leg's cut faces
within the leg's stretch of the line, hatched as a section view's, and
their sides, nothing behind them: an offset section's legs each in its own
plane parallel to the first, seen along the section's normal; an angled
section's second leg turned about the bend into the first leg's plane, as
the section view along the same line turns it. Where the line moves from
one leg to the next (an offset section's jogs, an angled section's bend)
no line is drawn across the cut. A shape the section leaves whole
(`uncut`, mitcad#3135) gives its outlines in the legs' planes, not
hatched, and no line across its cut either where the line moves from one
leg to the next (mitcad#4032).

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
from the side whose ends do, the spans of round faces on one line
joined into one centreline where they overlap, touch or lie so close
that their run-ons would meet, each drawn as `chain` lines piece by
piece, long dashes of one length no longer than the pen's and a dot
between each two, starting and ending on a long dash, mitcad#3526; inside a detail's circle, outside breaks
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
