{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "add_drawing_annotation",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/add_drawing_annotation.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/add_drawing_annotation.json)

Weld symbols on drawing views

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/add_drawing_annotation.json)

## Native command JSON Schema

Adds an annotation on a view (a dimension, centre mark, datum, frame, finish, table, balloon, ...), a text note on a sheet (type text without view), or a line, arc or text drawn on the sheet or in a view. Result: the annotation's id (ids for a series). Its reference: model\_reference \{"command": "add\_drawing\_annotation"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_drawing_annotation" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` type ` | ` string ` | Yes | Its type: linear, angle, radius, diameter, ordinate, center\_mark, centerline, note, datum, frame, finish, hole\_table, parts\_list, balloon, center\_pattern, edge\_extension, hole\_callout, weld, bend\_table, edge\_break, dimension (its picks choose the type), text, line, arc or hatch (a closed area of a view) |  |
| ` along ` | ` string ` | No | A linear dimension's direction | enum: ` ["horizontal", "vertical", "aligned"] ` |
| ` angle ` | ` integer ` | No | A hatch's angle, degrees (45 when left out) | enum: ` [45, 135] ` |
| ` at ` | ` array ` of (` number `) | No | Where its dimension line or text goes; a text note's place: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` balloons ` | ` boolean ` | No | A parts list's balloons, one on each row's bodies the view shows | default: ` false ` |
| ` edge_break ` | ` object ` | No | An edge break symbol's type of edge (passing, undercut, either) and signed limits in the drawing's length unit (ISO 13715); an undercut's sign alone when left out (model\_reference \{"section": "Edge break symbols on drawing views"\}) |  |
| ` finish ` | ` object ` | No | A surface finish symbol (model\_reference \{"section": "Annotations on drawing views"\}) |  |
| ` format ` | ` object ` | No | Its value's format: prefix, decimals, own text, fit (model\_reference \{"section": "Annotations on drawing views"\}) |  |
| ` frame ` | ` object ` | No | A feature control frame (model\_reference \{"section": "Annotations on drawing views"\}) |  |
| ` height ` | ` number ` | No | Its letters' height, mm |  |
| ` letter ` | ` string ` | No | A datum label's letter |  |
| ` pattern ` | ` string ` | No | A line's or an arc's pattern (over pen) | enum: ` ["continuous", "dashed", "chain", "phantom"] ` |
| ` pen ` | ` string ` | No | A line's or an arc's pen by its older name | enum: ` ["thin", "thick", "extra_thick", "hidden", "chain"] ` |
| ` picks ` | ` array ` of (` object \| array `) | No | What it is attached to: picks of model topology seen in the view (\{"body", "occurrence", "edge" or "face", "point": start\|end\|center, ...\}, as the drawing\_pick query answers), or sheet points \[x, y\] (mm) where the nearest pick of the view is found |  |
| ` points ` | ` array ` of (` array ` of (` number `)) | No | A line's two ends, an arc's centre, start and end, sheet mm |  |
| ` refs ` | ` array ` of (` object \| null `) | No | A line's or an arc's points in a view: one per point, the pick its click snapped to (drawing\_pick with want snap: an edge's end, a straight edge's middle, a circle's center) or null; the point follows it |  |
| ` series ` | ` string ` | No | Linear dimensions made at once: from the first pick to each other one (baseline) or from each to the next (chain) | enum: ` ["baseline", "chain"] ` |
| ` sheet ` | ` integer ` | No | A text note's, a line's or an arc's sheet, from 0 (default 0) | minimum: ` 0 ` |
| ` spacing ` | ` number ` | No | A hatch's spacing, paper mm, 0.5 to 20 (2.5 when left out) |  |
| ` table ` | ` object ` | No | A hole table's, a parts list's or a bend table's settings (at: its place) (model\_reference \{"section": "Tables on drawing views"\}) |  |
| ` terminator ` | ` string ` | No | A datum label's terminator; by its pick when left out | enum: ` ["triangle", "dot"] ` |
| ` text ` | ` string ` | No | A note's or a text's words |  |
| ` tolerance ` | ` object ` | No | Its tolerance (model\_reference \{"section": "Annotations on drawing views"\}) |  |
| ` view ` | ` integer ` | No | The view it is on (every type but a sheet's text note, line and arc) |  |
| ` weld ` | ` object ` | No | A weld symbol's welds, sizes and tail; a fillet on the arrow side when left out (model\_reference \{"section": "Weld symbols on drawing views"\}) |  |
| ` width ` | ` string ` | No | A line's or an arc's width (over pen) | enum: ` ["thin", "thick", "extra_thick"] ` |


### Structure: ` at `

- ` Array item ` — ` number `

### Structure: ` picks `

- ` Array item ` — ` object \| array `

### Structure: ` points `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` refs `

- ` Array item ` — ` object \| null `

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      20,
      30
    ],
    "cmd": "add_drawing_annotation",
    "drawing": "D1",
    "text": "Break sharp edges",
    "type": "text"
  },
  {
    "along": "horizontal",
    "at": [
      120,
      170
    ],
    "cmd": "add_drawing_annotation",
    "drawing": "D1",
    "picks": [
      [
        100,
        150
      ],
      [
        140,
        150
      ]
    ],
    "type": "linear",
    "view": 1
  },
  {
    "cmd": "add_drawing_annotation",
    "drawing": "D1",
    "points": [
      [
        10,
        10
      ],
      [
        60,
        10
      ]
    ],
    "type": "line",
    "width": "thick"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds an annotation on a view (a dimension, centre mark, datum, frame, finish, table, balloon, ...), a text note on a sheet (type text without view), or a line, arc or text drawn on the sheet or in a view. Result: the annotation's id (ids for a series). Its reference: model_reference {\"command\": \"add_drawing_annotation\"}.",
  "examples": [
    {
      "at": [
        20,
        30
      ],
      "cmd": "add_drawing_annotation",
      "drawing": "D1",
      "text": "Break sharp edges",
      "type": "text"
    },
    {
      "along": "horizontal",
      "at": [
        120,
        170
      ],
      "cmd": "add_drawing_annotation",
      "drawing": "D1",
      "picks": [
        [
          100,
          150
        ],
        [
          140,
          150
        ]
      ],
      "type": "linear",
      "view": 1
    },
    {
      "cmd": "add_drawing_annotation",
      "drawing": "D1",
      "points": [
        [
          10,
          10
        ],
        [
          60,
          10
        ]
      ],
      "type": "line",
      "width": "thick"
    }
  ],
  "properties": {
    "along": {
      "description": "A linear dimension's direction",
      "enum": [
        "horizontal",
        "vertical",
        "aligned"
      ],
      "type": "string"
    },
    "angle": {
      "description": "A hatch's angle, degrees (45 when left out)",
      "enum": [
        45,
        135
      ],
      "type": "integer"
    },
    "at": {
      "description": "Where its dimension line or text goes; a text note's place: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "balloons": {
      "default": false,
      "description": "A parts list's balloons, one on each row's bodies the view shows",
      "type": "boolean"
    },
    "cmd": {
      "const": "add_drawing_annotation"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "edge_break": {
      "description": "An edge break symbol's type of edge (passing, undercut, either) and signed limits in the drawing's length unit (ISO 13715); an undercut's sign alone when left out (model_reference {\"section\": \"Edge break symbols on drawing views\"})",
      "type": "object"
    },
    "finish": {
      "description": "A surface finish symbol (model_reference {\"section\": \"Annotations on drawing views\"})",
      "type": "object"
    },
    "format": {
      "description": "Its value's format: prefix, decimals, own text, fit (model_reference {\"section\": \"Annotations on drawing views\"})",
      "type": "object"
    },
    "frame": {
      "description": "A feature control frame (model_reference {\"section\": \"Annotations on drawing views\"})",
      "type": "object"
    },
    "height": {
      "description": "Its letters' height, mm",
      "type": "number"
    },
    "letter": {
      "description": "A datum label's letter",
      "type": "string"
    },
    "pattern": {
      "description": "A line's or an arc's pattern (over pen)",
      "enum": [
        "continuous",
        "dashed",
        "chain",
        "phantom"
      ],
      "type": "string"
    },
    "pen": {
      "description": "A line's or an arc's pen by its older name",
      "enum": [
        "thin",
        "thick",
        "extra_thick",
        "hidden",
        "chain"
      ],
      "type": "string"
    },
    "picks": {
      "description": "What it is attached to: picks of model topology seen in the view ({\"body\", \"occurrence\", \"edge\" or \"face\", \"point\": start|end|center, ...}, as the drawing_pick query answers), or sheet points [x, y] (mm) where the nearest pick of the view is found",
      "items": {
        "type": [
          "object",
          "array"
        ]
      },
      "type": "array"
    },
    "points": {
      "description": "A line's two ends, an arc's centre, start and end, sheet mm",
      "items": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "refs": {
      "description": "A line's or an arc's points in a view: one per point, the pick its click snapped to (drawing_pick with want snap: an edge's end, a straight edge's middle, a circle's center) or null; the point follows it",
      "items": {
        "type": [
          "object",
          "null"
        ]
      },
      "type": "array"
    },
    "series": {
      "description": "Linear dimensions made at once: from the first pick to each other one (baseline) or from each to the next (chain)",
      "enum": [
        "baseline",
        "chain"
      ],
      "type": "string"
    },
    "sheet": {
      "description": "A text note's, a line's or an arc's sheet, from 0 (default 0)",
      "minimum": 0,
      "type": "integer"
    },
    "spacing": {
      "description": "A hatch's spacing, paper mm, 0.5 to 20 (2.5 when left out)",
      "type": "number"
    },
    "table": {
      "description": "A hole table's, a parts list's or a bend table's settings (at: its place) (model_reference {\"section\": \"Tables on drawing views\"})",
      "type": "object"
    },
    "terminator": {
      "description": "A datum label's terminator; by its pick when left out",
      "enum": [
        "triangle",
        "dot"
      ],
      "type": "string"
    },
    "text": {
      "description": "A note's or a text's words",
      "type": "string"
    },
    "tolerance": {
      "description": "Its tolerance (model_reference {\"section\": \"Annotations on drawing views\"})",
      "type": "object"
    },
    "type": {
      "description": "Its type: linear, angle, radius, diameter, ordinate, center_mark, centerline, note, datum, frame, finish, hole_table, parts_list, balloon, center_pattern, edge_extension, hole_callout, weld, bend_table, edge_break, dimension (its picks choose the type), text, line, arc or hatch (a closed area of a view)",
      "type": "string"
    },
    "view": {
      "description": "The view it is on (every type but a sheet's text note, line and arc)",
      "type": "integer"
    },
    "weld": {
      "description": "A weld symbol's welds, sizes and tail; a fillet on the arrow side when left out (model_reference {\"section\": \"Weld symbols on drawing views\"})",
      "type": "object"
    },
    "width": {
      "description": "A line's or an arc's width (over pen)",
      "enum": [
        "thin",
        "thick",
        "extra_thick"
      ],
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "type"
  ],
  "title": "add_drawing_annotation",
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

Weld symbols on drawing views

| Command | Fields | Result |
|---|---|---|
| `add_drawing_annotation` with `"type": "weld"` | `drawing`, `view`, `picks` (one: an edge, a corner or a point, or a sheet point the view picks there), `at` (where the reference line starts, sheet mm), `weld` (below; a fillet on the arrow side when left out), `height` | `annotation`; one undo step `Add weld symbol 3 to Drawing1` |

Edge break symbols on drawing views

| Command | Fields | Result |
|---|---|---|
| `add_drawing_annotation` with `"type": "edge_break"` | `drawing`, `view`, `picks` (one: an edge, a corner or a point, or a sheet point the view picks there), `at` (where the reference line starts, sheet mm), `edge_break` (below; an undercut's sign alone, `-`, when left out), `height` | `annotation`; one undo step `Add edge break symbol 3 to Drawing1` |

Annotations on drawing views

| Command | Fields | Result |
|---|---|---|
| `add_drawing_annotation` | `drawing`, `view`, `type` (below), `picks` (picks or sheet points), `along`, `at` (a sheet point: a dimension's line and text there, a leader's text, a symbol), `format`, `tolerance`, `text`, `letter`, `frame`, `finish`, `weld` (a weld symbol's, mitcad#2350), `series`, `terminator` (a datum label's, mitcad#1296); a text note: `"type": "text"`, `sheet` (0), `at`, `text`, `height` (3.5 mm) | `annotation` (its id), `annotations` (all of a series); undo step `Add dimension 3 to Drawing1`, `Add note 4 to Drawing1`, `Add 2 dimensions to Drawing1` |

## Parameters in drawings' texts

- **Where.** A text note on the sheet (`add_drawing_annotation` `type`
  `text` without a view), a text drawn in a view (`text` with a view), a
  leader note (`note`) and a title block field's `text` (as
  `edit_drawing_title_block` and a template give it). In a note or a text
  only the references are filled in: its other braces are its own words
  (`{title}` stays `{title}`). In a title block field the reference is one
  more of the names in braces beside `{title}`, `{material}` and the
  properties (`drawing_templates.rs`), whose meaning does not change.

## Bend Order

- **Drawings**: a Flat Pattern view's bend notes start with the bend's
  number (`1: UP 90° R3`); the `drawing` query lists its `bend_lines` in
  the bend order, each with `number`. A table annotation `bend_table`
  (`add_drawing_annotation` with `at` and an optional `table`, as a hole
  table; no picks) lists the bends of the Flat Pattern its view shows, a
  row per bend in the bend order: the columns `order`, `direction` (`UP`,
  `DOWN`), `angle` (`90°`) and `radius` (in the sheet's units), any of
  them in any order (`columns`), sorted by `order` unless `sort` names
  another, its title `BENDS (mm)` unless `title` is given; tags, origin,
  levels and grouping are refused. A view that shows no Flat Pattern is
  refused (`a bend table lists the bends of a Flat Pattern: this view
  shows no Flat Pattern; …`). Its `drawing` query entry has `columns`,
  `available`, `sort`, `rows` and `cells` (the rows' texts). Code:
  `core/model-api/src/drawing_bend_table.rs`, `drawing_flat.rs`
  (`bend_numbers`), `tables_def.rs` (`BEND_COLUMNS`, `check_bends`).

## Drawing picks on edges and faces stored as splines

A drawing reads the edges and faces of the bodies its views show
(`DrawingAnnotationsOps::geometry_kept`, the body geometry `drawing_pick`,
the Dimension tool and `add_drawing_annotation` pick from) as the `edges`
and `faces` queries do ([Faces and edges with
geometry](#faces-and-edges-with-geometry), mitcad#1863): an edge stored as
a B-spline or Bezier curve within 1e-6 mm of a line or a circle is that
line or circle, and a face stored as a B-spline, Bezier, revolution or
extrusion surface within 1e-6 mm of a plane or a cylinder is that one
(`face_lists::recognise_listed_edges` and `recognise_listed_faces`, which
ask `Kernel::recognised_edge_geometries` and
`Kernel::recognised_face_geometries` about the stored ones only). A body
folded by `sheet_fold` or a sheet feature stores its flanges' planes, its
bends' cylinders and its holes' rims as splines, and so does the developed
blank of a Flat Pattern view; before, a hole's rim was picked as the chord
between its ends (`drawing_pick` with `want` `circle` or `round` found
nothing) and no diameter, radius or angle could be placed on such a body
(GitHub mitcad/Mitcad#1115). Now, in the folded views and in a Flat
Pattern view:

- a hole's rim seen end on, or its wall, gives its diameter, a rounded
  slot's end and a bend's arc seen end on their true radius, and a hole's
  wall seen from the side its diameter, to the Diameter and Radius types
  and to the Dimension tool's Auto;

- two straight flange edges give the angle between them as the view sees
  it, to the Angle type and to Auto;

- linear dimensions are picked as before, now on the edges' true lines.

## Lines and arcs that follow their snaps, and Hatch

**References.** `add_drawing_annotation` of a `line` or an `arc` with a
`view` takes `refs`: one per point of `points` (a line's two ends; an
arc's centre, start and end), each the `pick` a `drawing_pick` with
`"want": "snap"` answered for that click (an edge's end, a straight
edge's middle, a circle's or an arc's centre: a pick with `point`, or an
extreme point) or `null` where the click snapped to nothing or onto a
centre line's foot (a pick alone does not find that again). Each given
pick is checked on the view: refused when it is a whole edge or face
("its second end refers to a point of the model: …"), when the view does
not show it, or when the point is not where it lies (an arc's end: not
in its direction from the centre). The points are kept as before: where
the item was drawn.

```json
{"cmd": "add_drawing_annotation", "drawing": "D1", "view": 1, "type": "line",
 "points": [[130, 165], [150, 135]],
 "refs": [{"body": "F2.b0", "edge": "E{…|…}", "point": "end"},
          {"body": "F2.b0", "edge": "E{…|…}", "point": "center"}]}
{"cmd": "add_drawing_annotation", "drawing": "D1", "view": 1, "type": "hatch",
 "at": [135, 160], "angle": 135, "spacing": 2.5}
```

Code: `core/model/src/drawing/annotate_def.rs` (`SketchItem`'s `refs`,
`Hatch`, `through`, `arc_through`), `core/model-api/src/drawing_view_sketch.rs`
(`followed`, `bounding_curves`, `hatch_area`),
`core/model-api/src/drawing_annotations.rs` (`add_sketch_item`,
`edit_sketch_item`, `checked_refs`, `drawn_followed`, the sheet's draw),
`core/model-drawing/src/annotate.rs` (`lay_out_hatch`). Tests:
`core/model-tests/drawing/src/view_sketch_follow_tests.rs` (a plate's
top view: a line from a corner to an edge's middle and an arc about the
hole's centre after the length and the hole's place change, the edge
gone; lines and arcs without references; the view scaled and turned; a
hatch in the outline without its hole, in an area two drawn lines close,
where none closes, in the SVG and DXF files),
`core/model-api/src/drawing_view_sketch.rs` (unit tests).

## Drawing picks take only what the view draws

GitHub mitcad/Mitcad#1098: a dimension from a board's edge to a small
through hole's centre could take a point next to the centre that the view
does not draw: with a first pick (`from`), the hole circle's extreme point
on the line from it lies within 2 mm of paper of a click by the centre,
and as it lies on the drawn circle it was ranked before the centre; or the
point where the hole's seam, seen end on, meets the rim. `drawing_pick`
(and `add_drawing_annotation`'s picks given as sheet points, which use the
same picker) now take only what the view draws, for every `type` and
`want` but `snap`:

- **Left out of a click**: a seam (an edge between a face and itself) and
  its ends, unless the seam lies on a visible line of the view where the
  click is nearest it (a revolved body's outer outline, mitcad#1909); an
  edge the view sees end on (a point) and its ends (a corner there is
  still the drawn edges' ends that meet there); a whole circle's rim
  point (an extreme point of a whole circle or round face seen end on, a
  hole's; an arc's, a silhouette's and a round face's seen from the side
  stay, as they stand for a drawn line, such as the top of a bend's
  outline); a centre (`"point": "center"`) unless a centre
  mark or a centre line the view draws (its automatic ones, its centre
  mark, centre pattern and centreline annotations) passes within 0.05 mm
  of paper of it. A circle within reach is taken instead, and a
  dimension to it measures to its centre; `want: point` still takes a
  circle's centre through its circle. Where no centre lies within the
  click's reach, the centres stay for a click on a centre mark's line
  (mitcad#1338).

- **`choices`** (a press held still, "The choices of a press held still on
  a view") lists them all: also the circles' and round faces' rim points
  along the view's x and y without `from`. With `choices` the answer has
  `choices` also when the click itself takes nothing (`"pick": null`) but
  something undrawn lies within reach; with nothing there, neither.

- **Words**: each answer (the click's and each choice) has `seam: true`
  for a seam or a point of one, `rim: true` for a whole circle's rim point, and
  `feature`, the name of the feature that made the round face (a cylinder
  or a torus) the pick is of or bounds (`Hole1` for a hole's circle,
  centre, rim point or seam), so that the application can name a centre
  and a point beside it differently.

- **Unchanged**: picks already stored (an annotation's `pick` objects)
  resolve as before, drawn or not; `snap` takes any point.

## Drawing picks: hidden and tangent lines only where the view draws them

Follow-up of [Drawing picks take only what the view
draws](#drawing-picks-take-only-what-the-view-draws-mitcad3175) (GitHub
mitcad/Mitcad#1098). Before, an edge on a hidden line or on a tangent
line (an edge between faces that meet tangentially) was only ranked after
the visible ones: where nothing visible lay within reach, a click took it
even when the view did not draw it. `drawing_pick` (and
`add_drawing_annotation`'s picks given as sheet points), for every `type`
and `want` but `snap`, now also leave out of a plain click:

- an edge, its end (`start`, `end`) or its extreme point that lies where
  the click is nearest it on a hidden line of a view whose style has no
  `hidden_lines` (or that draws none, an isometric or a section view), or
  on a tangent line of a view whose style has no `tangent_edges`. Where
  the view draws the line (hidden lines dashed, tangent edges thin), the
  click takes it as before.

- What lies on a line the view draws (a visible one, a cut face's
  outline, a hidden line it shows) is always taken. To tell a hidden or a
  tangent line from one the view does not draw for another reason (a
  thread's convention), the view is projected again with every line, once
  per query and kept in the views' projection cache; an edge on no line
  of that projection, or on a visible line of it, is taken as before. A
  drawing drawn only from the cache takes the edge as before.

- **`choices`** lists them, each with `undrawn`: `hidden` or `tangent`
  (a hidden tangent line: `tangent` where the view has no tangent edges),
  so that the application names them ("Hidden edge of Plate", "Tangent
  edge point of Plate").

- **Unchanged**: stored picks resolve as before, so existing dimensions
  keep their references; `snap` takes any point.

## An ordinate's placing preview

`drawing_snap`'s answer to an ordinate's placing click
(`add_drawing_annotation` with `"type": "ordinate"` and `at`) gives, beside
its `type`, `along`, `label` and `value`, the ordinate it makes as a linear
dimension's answer does: `ends`, its origin and the point it dimensions
(sheet mm), and `direction`, the axis it measures along (a unit vector on
the sheet: the view's x for `horizontal`, its y for `vertical`, as turned
with its view). The axis is always its `along` (Horizontal when left out),
never where the click lies: the click only places its value, at the level
its `line_offset` gives. So the application previews the ordinate as it
will be drawn: its line from the point across the axis to the click's
level.

Several ordinates from one origin are separate `add_drawing_annotation`
commands with the same first pick: each its own undo step, its own `along`
and its own signed value, kept as placed when later ones are added along
another axis.

## Local section boundaries

`add_local_section` (and each entry of `local_sections`) also takes:

- `sketch_at: [x, y]`: a sheet point on a line or arc drawn in the view
  (`add_drawing_annotation` `type` `line` or `arc` with `view`), within 3
  mm of paper: the boundary is the closed loop of the view's drawn lines
  and arcs through the nearest one whose ends lie within 0.5 mm of paper
  of each other (drawn lines' ends meet only as near as they were
  clicked), made to meet exactly by moving a line's end to the other's
  (two arcs must meet within 0.00001 mm), or a whole circle alone. Its
  shape is `sketched`; the loop is kept in the local section (`sides`)
  and, since mitcad#3614, linked to the lines and arcs (`sketch`, see
  "Linked sketched local-section boundaries" below): later edits of the
  lines move it. The lines stay drawn as they are. No `boundary` with
  it.

## Drawing picks: a round face only where the view draws it

A follow-up of "a plain click takes hidden and tangent lines only where
the view draws them" (mitcad#3499). `drawing_pick` (and
`add_drawing_annotation`'s picks given as sheet points), for every `type`
and `want` but `snap`:

- **A round face seen from the side** (`seen` `axis`) is left out of a
  plain click when none of its two outlines (its radius either side of
  its axis; half of four points along each within a tenth of its radius,
  as the automatic centrelines judge a drawn face) lies on a line the
  view draws (a visible line, a cut face's outline, a hidden line it
  shows) while one lies on a hidden or a tangent line of the view's
  projection with every line. A face on no line of that projection
  either is taken as before. **`choices`** lists it with `undrawn`:
  `hidden` where an outline lies on a hidden line the view leaves out
  (also when a tangent line lies there too), else `tangent`.

- **A straight edge the view draws along a round face's axis** (both its
  ends on the axis's line, within 0.05 mm of paper): a click on the axis
  (within half the radius) for `any`, `dimension` or `datum` takes that
  edge rather than the face, whichever is nearer the eye. `round` and
  `circle` still take the face.

- **Unchanged**: stored picks resolve as before; `snap` takes any point.

## A drawing dimension's text on several lines

- **Its texts.** `add_drawing_annotation` and `edit_drawing_annotation`
  keep, in `format`, a line break at the end of `before` and at the start
  of `after` (as a hole callout's, mitcad#2212) and every line break
  inside `before`, `after` and `replace`; spaces at their ends are
  trimmed. A break at the end of `before` puts its text on lines above the
  value, one at the start of `after` puts its text on lines below it; a
  break inside a text starts a new line there. The value and its
  tolerance are worked out as before while `replace` is null.

## Annotations on drawing views

**Datum labels on an extension line and on a face** (mitcad#1296, ISO
5459):

- `terminator`: `"triangle"` or `"dot"` (a filled dot, 1 mm radius,
  the leader from its middle), given on `add_drawing_annotation` and
  `edit_drawing_annotation` (`null`: back to the default); left out, a
  dot on a face picked face on and a triangle on anything else. Only a
  datum label has one.

## Tables on drawing views

`add_drawing_annotation` takes a table's place, `at` (its upper left
corner on the sheet, mm; needed), and `table`, its settings:

- `columns`: the columns shown, in order. A hole table's: `tag`, `x`,
  `y`, `size` (`Ø6.6`, with a counterbore or countersink), `depth`
  (`THRU` or the depth), `thread` (the designation, `-` without). A
  parts list's own: `item`, `quantity`, `name` (a library part's
  designation, else the component's name), `part_number` (the parts
  list's: the component's own `Part number`, else its library or BUILD
  entry's, mitcad#2138), `description`
  (the property `Description`), `material` (the computed `Material`);
  any other column is a property of the components, `Key` or
  `Set/Key`, as the `parts_list` query's `properties` give them (its
  header the key in capitals). Left out: all of a hole table's; `item`,
  `quantity`, `name`, `description`, `material` of a parts list's.

- `sort` (a column; a hole table's tags, a parts list's names when left
  out or `null`) and `descending` (false): numbers first, by value, then
  tags by their letters and numbers, then other text alphabetically
  (cells alike in that order by their texts as they are). A table sorts
  by a column it does not show too (mitcad#718). A parts list is
  numbered in that order; sorted by `item`, it is numbered by name and
  `descending` lists it from the last number up.

- A hole table's `tags`: `by_size` (default: a letter per size, depth
  and thread, A, B, … without I, O and Q, then AA, AB, …, and a number
  per hole of it along the view's x and then y: A1, A2, B1) or `numbers`
  (1, 2, … in that order); `origin` when it has no pick: `corner`
  (default: the view's lower left corner, marked with a cross) or `model`
  (the drawing's component's origin). Its X and Y are measured along the
  view's axes from its origin, in the sheet's unit; a picked origin is a
  point of the model, found again on every draw.

- A parts list's `levels`: `top` (default: the components of the
  occurrences right below the view's subject: a view of an occurrence
  lists what is in it, as do its balloons) or `parts` (the components
  whose bodies the view shows, at any depth); the bodies of the drawing's
  own component are rows of their own (their name and material). On a
  section, a detail or a broken view it lists only the bodies the view
  shows something of: those whose own projection keeps a line behind
  the plane, inside the circle or beside the breaks (mitcad#718). The
  components' BOM Structures act on its rows and balloons
  ([mitcad#1985](#bom-structure-and-the-bill-of-materials-views-mitcad1985)).

- `title`: over the table; `HOLES (mm)` (the sheet's unit) and `PARTS
  LIST` when left out or `null`.

## Drawing defaults, sketches, patterns and turned views

**The drawing's decimals and letters.** `add_drawing` and
`edit_drawing` take `decimals` (0 to 6) and `text_height` (paper mm,
more than 0 and at most 100); `edit_drawing` takes `null` for none (undo
step `Edit Drawing1`; `Rename Drawing1` for a name alone). They are what
every dimension and annotation of the drawing takes unless it has its
own: a dimension's value its `format`'s `decimals` (else the drawing's,
else as many as it needs, up to three), and the retrieved sketch
dimensions the drawing's; an annotation's letters (dimensions, leaders,
datum labels, frames, finish symbols, balloons, tables, whose cells and
rows grow with them) its own `height`, else the drawing's, else 3.5 mm;
a text note's and a text's likewise. `add_drawing_annotation` and
`edit_drawing_annotation` take `height` for every annotation now
(`null`: the drawing's again; before, a text note's only). The
`drawing` query gives the drawing's `decimals` and `text_height` (null
when none). File: the drawing's `defaults` (`decimals`, `text_height`),
an annotation's `height`; left out when none.

**Lines, arcs and texts outside the model.** `add_drawing_annotation`
takes `"type": "line"` (`points`: its two ends), `"arc"` (`points`: its
centre, its start and its end, counter-clockwise from the start; an end
the way the start lies makes a whole circle) and `"text"` with a `view`
(`at`, `text`, `height`), each with `pen` (`thin` (default), `thick`,
`extra_thick` (0.7 mm, ISO 128's extra wide line, mitcad#1402), `hidden`,
`chain`; not a text's) and, instead of a view, a `sheet` (0):
points are sheet millimetres. On the sheet they are kept in sheet
millimetres (a text on the sheet is a text note); in a view in its
coordinates (model millimetres in the view's plane), so that they move,
scale and turn with the view; they pick nothing of the model and follow
nothing else. Their ids are the drawing's annotation ids:
`edit_drawing_annotation` takes `points` (as when added), `pen`, `text`,
`height`, `at` (a text's place) and `move` (a drag on the sheet), undo
steps `Add line 4 to Drawing1`, `Move arc 5 of Drawing1`, `Edit text 6
of Drawing1`; `delete_drawing_annotation` deletes them, and a view's
deletion takes its own along. The `drawing` query lists them among the
sheet's `annotations` in their file form (`type`, `id`, `from` and `to`;
`center`, `radius`, `start`, `end` in radians; `text`, `at`, `height`;
`pen`) with `view` (null on the sheet), `label` (a text's lines joined by
` / `, else `line` or `arc`) and `box`; a view lists their ids under
`sketch`. Group: `sketch` (`A<id>`). Files: a sheet's and a view's
`sketch`, left out when empty. Refused: other annotations' fields on
them, a line of no length, an arc of no size or turning backwards, a
text without its text or place, a pen for a text, `points` or `pen` for
other annotations, a text in a sheet's `sketch` in a file.

**A drawn line's width and pattern (mitcad#1447).** A line's or an arc's
pen is a `width` (`thin` (default, 0.18 mm), `thick` (0.35 mm),
`extra_thick` (0.7 mm)) and a `pattern` (`continuous` (default),
`dashed` (3 mm dashes, 1 mm gaps), `chain` (long dash dotted, 12, 1.5,
0.5, 1.5 mm)), any width with any pattern; the dashes are the same at
every width. `add_drawing_annotation` and `edit_drawing_annotation` take
both (an edit changes the one given and keeps the other), and still take
`pen`: `thin`, `thick` and `extra_thick` are that width and continuous,
`hidden` thin and dashed, `chain` thin and chain; given with `width` or
`pattern`, `pen` sets both first and those change their part. Refused
where `pen` is (a text, other annotations: "no points or pen"), and an
unknown width or pattern. The `drawing` query gives every line and arc
its `width` and `pattern` beside its file form. Files: a pen one of the
five names says exactly is written as before, as `pen` (left out when
thin and continuous), so that a file of those pens is the same as before
and older versions read it; the four other combinations are written as
`width` and `pattern` (older versions do not read a file that has one). Old files'
`pen` is read as above: nothing an existing drawing draws changes. The
sheet draws a combination with its width's line width and its pattern's
dashes (the drawing query's pens `thin`, `thick`, `extra_thick`,
`hidden`, `chain` as before, and `dashed_thick`, `dashed_extra_thick`,
`chain_thick`, `chain_extra_thick`), and so do the PDF and SVG files; DXF
and DWG put each new combination on a layer of its own (`HIDDEN_THICK`,
`HIDDEN_EXTRA_THICK`, `SECTION_LINE_THICK`, `SECTION_LINE_EXTRA_THICK`;
`export_drawing`'s layers). Model edges, hatching, section lines and the frame keep their
fixed pens.

## Dimension spacing

| Query | Fields | Result |
|---|---|---|
| `drawing_snap` | `command`: an `add_drawing_annotation` with its `at`, or an `edit_drawing_annotation` with its `move`; `free` (false): placed as given, only the result's description | `at` (a new one) or `move` (a drag): the snapped place, or the one given; `snapped`; `line_offset` and `text_offset` that place gives; `family` and `beyond` (its distance as its family measures it, when it has one); when snapped `spacing`, `multiple` and `from` (the dimension the spacing came from). A note's, a datum label's or a frame's drag (*Leader angles*, below): `move`, `snapped`, `text_offset`, and when snapped `angle`. What else is no dimension (a table, a line drawn outside the model; a note's placing click) gets the place given and `"snapped": false`. Another command is refused |

## Read-only BOM grouping

A drawing parts-list annotation's `table.group_identical` boolean uses the
same comparison, defaults to false, and can be supplied to
`add_drawing_annotation` or `edit_drawing_annotation`. It is saved with the
table as usual, with every source key and placement retaining the grouped
item number for balloons. Row levels, sorting and shown property columns
continue to apply.

## Dimensions chosen by their picks

`add_drawing_annotation` with `"type": "dimension"` makes the dimension
its picks choose (*Annotations on drawing views*; the application's
Dimension tool sends it with its Type Auto, the default):

| Picks | Makes |
|---|---|
| one circle (whole) seen end on or from the side, or one round face seen from the side | `diameter` |
| one arc | `radius` |
| one straight edge | `linear` from its `start` to its `end` (two picks of it are kept: its length) |
| one piece of a section's cut line (`on_cut`, mitcad#1361) | `linear` from the piece's `start` to its `end`, as a straight edge's |
| one or both cut lines of a round face cut along its axis (`on_cut` on a round face, mitcad#4047), or one and the face | `diameter` of the face picked whole |
| two straight edges that are not parallel (on a view seen from an angle: none) | `angle` |
| any other two | `linear` |

## Line styles in drawing views

**The long dash double dotted pattern.** Every pattern takes `phantom`
now (ISO 128 type 05, the phantom line: 12, 1.5, 0.5, 1.5, 0.5, 1.5 mm),
the lines and arcs drawn by hand too (`add_drawing_annotation`,
`edit_drawing_annotation`; *Drawing defaults, sketches, patterns and
turned views*), written as `width` and `pattern` in files. Pens of the
`drawing` query: `phantom`, `phantom_thick`, `phantom_extra_thick`.

## A drawn line's own edge, the hovered body and the preview's value

**The preview's value.** `drawing_snap`'s answer to a placing click
(`add_drawing_annotation` with `at`) also gives `label`, what the
annotation writes there as the sheet writes it (a dimension's value with
its prefix, decimals and tolerance, its own words before and after), and
a dimension's `value` (mm or radians); neither when it would be broken.

## A drawing's own hole callouts

A drawing annotation of the type `hole_callout` (`add_drawing_annotation`
on a view, as the other leaders) writes a hole's size information on a
leader note, picked on the view instead of a hole table:

- **Its pick** is one circle seen end on, or a round face seen from the
  side, of a hole, picked as a center mark's is (`drawing_pick` with
  `"type": "hole_callout"` wants a circle or a round face). `at` is where
  its text goes; it is drawn as a note is, the text on a shoulder at the
  end of a leader with an arrow, in the drawing's letters (`height`: its
  own).

- **Its arrow** (mitcad#2212): on a circle seen end on its text is kept
  from the hole's centre, as a diameter dimension's is (`text_offset`:
  the shoulder from the centre, paper mm; stored with
  `"text_from_center": true`), and the arrow lands where the line from the
  shoulder to the centre crosses the circle, so the leader always points
  at the centre: placed left of the hole the arrow is on its left, and a
  drag of the text (`shift`) takes the arrow round the hole; the 45°
  snap of a leader's drag (`drawing_snap`) turns it about the centre.
  Without `at` its text goes up and right of the circle's right side. On
  a round face seen from the side the arrow stays at the pick's point
  nearest where it was clicked, its text kept from it. A callout written
  before keeps its text where it was drawn: its `text_offset` (from where
  its arrow was) is read so when it is drawn, its arrow then pointing at
  the centre, and stored from the centre at its next move;
  `edit_drawing_annotation`'s `text_offset` is from the centre.

- **Its lines** are the model's hole callout's (*Hole callouts*,
  `api/hole_callouts.rs`, the engine `mitcad_model_drawing::compose::hole_callout`),
  worked out whenever the sheet is drawn, so that they follow the hole's
  size, depth and thread: the count of the feature's holes (`4x`), the
  thread of a tapped hole or `Ø` and the drill, `THRU` or `↧` and the
  depth, then the counterbore (`⌴ Ø11 ↧ 6.8`) or countersink
  (`⌵ Ø12 × 90°`); a round face of a thread feature its thread; on a
  circle that is no hole feature's, the circle's `Ø`. In the sheet's
  length unit.

- **Its own texts** are `format`'s `before`, `after` and `replace`, as a
  dimension's (`edit_drawing_annotation`'s `format`; no `decimals`,
  `prefix` or `tolerance`, no `text`: refused). `before` goes in front of
  the first line and `after` after the last, a space between; a line
  break in either makes a line of its own (the lines of `before` but its
  last stand above the first line, the lines of `after` but its first
  below the last). A line break at the end of `before` puts all its lines
  above the first line (`"TYP\n"`: `TYP` on a line of its own), one at
  the start of `after` all its lines below the last (`"\n2 PLACES"`;
  mitcad#2212); `edit_drawing_annotation` keeps such a line break, the
  spaces around it and further empty lines trimmed, and the sheet trims
  each line's spaces and drops empty lines. They are kept while the
  hole's lines change. `replace` puts the drawing's own text (its lines
  split at line breaks) in place of the hole's lines, `before` and
  `after` kept, so that it no longer follows the hole while set; an empty
  one (`null`) is the hole's lines again.

- **The `drawing` query** gives its entry the hole's lines as they are
  now, `lines`, and on one line each (split at `\n`) `measured`, what
  `replace` takes the place of (the panel's placeholder and Measured
  row); `label` is what the sheet writes, its lines joined by ` / `.

- **Refused** when its pick gives no hole or circle, with the reason in
  words (`a hole callout points at a hole: a circle seen end on, or a
  round face seen from the side`); one whose hole is gone is broken as
  the other annotations are.

- One undo step each: `Add hole callout 3 to Drawing1`, `Edit hole
  callout 3 of Drawing1`, `Move hole callout 3 of Drawing1`. Kept in the
  design file with its pick and `format`; drawn into the PDF, SVG, DXF
  and DWG exports and prints as the sheet draws it (its group `hole-callout`).

- `keep_drawing_model_items` keeps a model hole callout as a drawing
  `hole_callout` on the same pick (*The model's items in drawing views*).
