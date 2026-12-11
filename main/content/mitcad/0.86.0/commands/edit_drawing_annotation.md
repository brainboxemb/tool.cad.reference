{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "edit_drawing_annotation",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/edit_drawing_annotation.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/edit_drawing_annotation.json)

Weld symbols on drawing views

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/edit_drawing_annotation.json)

## Native command JSON Schema

Changes an annotation; what is given changes, null sets a field back to its default. Its reference: model\_reference \{"command": "edit\_drawing\_annotation"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` annotation ` | ` integer ` | Yes | The annotation by its id |  |
| ` cmd ` | ` "edit_drawing_annotation" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` add_missing_balloons ` | ` boolean ` | No | Given alone on a parts list: a balloon on each of its rows that no balloon of its view shows (hidden ones count), placed as its balloons are and clear of every balloon's circle, in one undo step; the result lists their ids (balloons) and the rows left without one (unfilled: item and reason, no\_edge, other\_list or no\_room) | default: ` false ` |
| ` along ` | ` string ` | No | A linear dimension's direction | enum: ` ["horizontal", "vertical", "aligned"] ` |
| ` angle ` | ` integer ` | No | A hatch's angle, degrees | enum: ` [45, 135] ` |
| ` arrows ` | ` string \| null ` | No | A linear, a diameter's or an angle's arrows inside pointing out or outside pointing in; null: Auto, outside where the line or the circle is too small for two arrows | enum: ` ["inside", "outside", null] ` |
| ` at ` | ` array ` of (` number `) | No | Its dimension line or text through this point; a text note's new place: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` color ` | ` string \| null ` | No | A dimension's, a hole callout's, a center mark's or a centerline's own color on the sheet and in the exported files; null: Auto, the sheet's ink | enum: ` ["red", "yellow", "green", "cyan", "blue", "magenta", "gray", null] ` |
| ` edge_break ` | ` object ` | No | An edge break symbol's type of edge and signed limits as a whole (model\_reference \{"section": "Edge break symbols on drawing views"\}) |  |
| ` finish ` | ` object \| null ` | No | A surface finish symbol; null removes it |  |
| ` format ` | ` object ` | No | What of its value's format changes (model\_reference \{"section": "Annotations on drawing views"\}) |  |
| ` frame ` | ` object ` | No | A feature control frame (model\_reference \{"section": "Annotations on drawing views"\}) |  |
| ` height ` | ` number \| null ` | No | Its letters' height, mm (null: the drawing's); null sets it back to its default |  |
| ` hidden ` | ` boolean ` | No | An annotation on a view hidden on the sheet (kept, not drawn, exported or printed), or shown again |  |
| ` letter ` | ` string ` | No | A datum label's letter |  |
| ` line_offset ` | ` number \| null ` | No | Its dimension line's offset, mm; null sets it back to its default |  |
| ` move ` | ` array ` of (` number `) | No | Its line or text moved by this (a drag): \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` pattern ` | ` string \| null ` | No | A line's or an arc's pattern; a center mark's or a centerline's own (null: Auto, the drawing's) | enum: ` ["continuous", "dashed", "chain", "phantom", null] ` |
| ` pen ` | ` string ` | No | A line's or an arc's pen by its older name | enum: ` ["thin", "thick", "extra_thick", "hidden", "chain"] ` |
| ` picks ` | ` array ` of (` object \| array `) | No | What it is attached to: picks of model topology seen in the view (\{"body", "occurrence", "edge" or "face", "point": start\|end\|center, ...\}, as the drawing\_pick query answers), or sheet points \[x, y\] (mm) where the nearest pick of the view is found |  |
| ` points ` | ` array ` of (` array ` of (` number `)) | No | A line's or an arc's points, as when it was added |  |
| ` reach ` | ` object \| null ` | No | A center mark's or a centerline's ends, paper mm, signed (positive runs on, negative stops short, 0 where it always ended): a line's or an arc's start and end, a cross's left, right, top and bottom arms; each given changes; with linked (Link Ends) an end given moves its opposite by as much; null: all 0, not linked |  |
| ` refs ` | ` array ` of (` object \| null `) | No | With points: what a line's or an arc's points refer to, one per point (a pick or null); without it a point left where it was keeps its reference and one moved drops it |  |
| ` slide ` | ` array ` of (` number `) | No | A datum label's triangle or a frame's arrow dragged by this: its tip slides along its pick: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` spacing ` | ` number ` | No | A hatch's spacing, paper mm, 0.5 to 20 |  |
| ` table ` | ` object ` | No | A hole table's, a parts list's or a bend table's settings (model\_reference \{"section": "Tables on drawing views"\}) |  |
| ` terminator ` | ` string \| null ` | No | A datum label's terminator; null: by its pick | enum: ` ["triangle", "dot", null] ` |
| ` text ` | ` string ` | No | Its words |  |
| ` text_offset ` | ` array \| null ` | No | Its text's offset \[x, y\], mm; null sets it back |  |
| ` tolerance ` | ` object \| null ` | No | Its tolerance; null removes it (model\_reference \{"section": "Annotations on drawing views"\}) |  |
| ` weld ` | ` object ` | No | A weld symbol's welds, sizes and tail as a whole (model\_reference \{"section": "Weld symbols on drawing views"\}) |  |
| ` width ` | ` string ` | No | A line's or an arc's width | enum: ` ["thin", "thick", "extra_thick"] ` |


### Structure: ` at `

- ` Array item ` — ` number `

### Structure: ` move `

- ` Array item ` — ` number `

### Structure: ` picks `

- ` Array item ` — ` object \| array `

### Structure: ` points `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` reach `

- ` bottom ` — ` number `
- ` end ` — ` number `
- ` left ` — ` number `
- ` linked ` — ` boolean `
- ` right ` — ` number `
- ` start ` — ` number `
- ` top ` — ` number `

### Structure: ` refs `

- ` Array item ` — ` object \| null `

### Structure: ` slide `

- ` Array item ` — ` number `

### Structure: ` text_offset `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "annotation": 3,
    "cmd": "edit_drawing_annotation",
    "drawing": "D1",
    "move": [
      5,
      0
    ]
  },
  {
    "annotation": 4,
    "cmd": "edit_drawing_annotation",
    "drawing": "D1",
    "height": null,
    "text": "2x"
  },
  {
    "add_missing_balloons": true,
    "annotation": 6,
    "cmd": "edit_drawing_annotation",
    "drawing": "D1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes an annotation; what is given changes, null sets a field back to its default. Its reference: model_reference {\"command\": \"edit_drawing_annotation\"}.",
  "examples": [
    {
      "annotation": 3,
      "cmd": "edit_drawing_annotation",
      "drawing": "D1",
      "move": [
        5,
        0
      ]
    },
    {
      "annotation": 4,
      "cmd": "edit_drawing_annotation",
      "drawing": "D1",
      "height": null,
      "text": "2x"
    },
    {
      "add_missing_balloons": true,
      "annotation": 6,
      "cmd": "edit_drawing_annotation",
      "drawing": "D1"
    }
  ],
  "properties": {
    "add_missing_balloons": {
      "default": false,
      "description": "Given alone on a parts list: a balloon on each of its rows that no balloon of its view shows (hidden ones count), placed as its balloons are and clear of every balloon's circle, in one undo step; the result lists their ids (balloons) and the rows left without one (unfilled: item and reason, no_edge, other_list or no_room)",
      "type": "boolean"
    },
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
      "description": "A hatch's angle, degrees",
      "enum": [
        45,
        135
      ],
      "type": "integer"
    },
    "annotation": {
      "description": "The annotation by its id",
      "type": "integer"
    },
    "arrows": {
      "description": "A linear, a diameter's or an angle's arrows inside pointing out or outside pointing in; null: Auto, outside where the line or the circle is too small for two arrows",
      "enum": [
        "inside",
        "outside",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "at": {
      "description": "Its dimension line or text through this point; a text note's new place: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "edit_drawing_annotation"
    },
    "color": {
      "description": "A dimension's, a hole callout's, a center mark's or a centerline's own color on the sheet and in the exported files; null: Auto, the sheet's ink",
      "enum": [
        "red",
        "yellow",
        "green",
        "cyan",
        "blue",
        "magenta",
        "gray",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "edge_break": {
      "description": "An edge break symbol's type of edge and signed limits as a whole (model_reference {\"section\": \"Edge break symbols on drawing views\"})",
      "type": "object"
    },
    "finish": {
      "description": "A surface finish symbol; null removes it",
      "type": [
        "object",
        "null"
      ]
    },
    "format": {
      "description": "What of its value's format changes (model_reference {\"section\": \"Annotations on drawing views\"})",
      "type": "object"
    },
    "frame": {
      "description": "A feature control frame (model_reference {\"section\": \"Annotations on drawing views\"})",
      "type": "object"
    },
    "height": {
      "description": "Its letters' height, mm (null: the drawing's); null sets it back to its default",
      "type": [
        "number",
        "null"
      ]
    },
    "hidden": {
      "description": "An annotation on a view hidden on the sheet (kept, not drawn, exported or printed), or shown again",
      "type": "boolean"
    },
    "letter": {
      "description": "A datum label's letter",
      "type": "string"
    },
    "line_offset": {
      "description": "Its dimension line's offset, mm; null sets it back to its default",
      "type": [
        "number",
        "null"
      ]
    },
    "move": {
      "description": "Its line or text moved by this (a drag): [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "pattern": {
      "description": "A line's or an arc's pattern; a center mark's or a centerline's own (null: Auto, the drawing's)",
      "enum": [
        "continuous",
        "dashed",
        "chain",
        "phantom",
        null
      ],
      "type": [
        "string",
        "null"
      ]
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
      "description": "A line's or an arc's points, as when it was added",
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
    "reach": {
      "description": "A center mark's or a centerline's ends, paper mm, signed (positive runs on, negative stops short, 0 where it always ended): a line's or an arc's start and end, a cross's left, right, top and bottom arms; each given changes; with linked (Link Ends) an end given moves its opposite by as much; null: all 0, not linked",
      "properties": {
        "bottom": {
          "type": "number"
        },
        "end": {
          "type": "number"
        },
        "left": {
          "type": "number"
        },
        "linked": {
          "type": "boolean"
        },
        "right": {
          "type": "number"
        },
        "start": {
          "type": "number"
        },
        "top": {
          "type": "number"
        }
      },
      "type": [
        "object",
        "null"
      ]
    },
    "refs": {
      "description": "With points: what a line's or an arc's points refer to, one per point (a pick or null); without it a point left where it was keeps its reference and one moved drops it",
      "items": {
        "type": [
          "object",
          "null"
        ]
      },
      "type": "array"
    },
    "slide": {
      "description": "A datum label's triangle or a frame's arrow dragged by this: its tip slides along its pick: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "spacing": {
      "description": "A hatch's spacing, paper mm, 0.5 to 20",
      "type": "number"
    },
    "table": {
      "description": "A hole table's, a parts list's or a bend table's settings (model_reference {\"section\": \"Tables on drawing views\"})",
      "type": "object"
    },
    "terminator": {
      "description": "A datum label's terminator; null: by its pick",
      "enum": [
        "triangle",
        "dot",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "text": {
      "description": "Its words",
      "type": "string"
    },
    "text_offset": {
      "description": "Its text's offset [x, y], mm; null sets it back",
      "items": {
        "type": "number"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "tolerance": {
      "description": "Its tolerance; null removes it (model_reference {\"section\": \"Annotations on drawing views\"})",
      "type": [
        "object",
        "null"
      ]
    },
    "weld": {
      "description": "A weld symbol's welds, sizes and tail as a whole (model_reference {\"section\": \"Weld symbols on drawing views\"})",
      "type": "object"
    },
    "width": {
      "description": "A line's or an arc's width",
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
    "annotation"
  ],
  "title": "edit_drawing_annotation",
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
| `edit_drawing_annotation` | `weld` (the whole symbol: what is not given goes), `move`, `at`, `picks`, `height` | `Edit weld symbol 3 of Drawing1`, `Move weld symbol 3 of Drawing1` |

Edge break symbols on drawing views

| Command | Fields | Result |
|---|---|---|
| `edit_drawing_annotation` | `edge_break` (the whole requirement: what is not given goes), `move`, `at`, `picks`, `height` | `Edit edge break symbol 3 of Drawing1`, `Move edge break symbol 3 of Drawing1` |

Annotations on drawing views

| Command | Fields | Result |
|---|---|---|
| `edit_drawing_annotation` | `drawing`, `annotation`, and what changes: `move` (`[dx, dy]`, a drag on the sheet), `slide` (`[dx, dy]`, a drag of a datum label's triangle, a frame's arrow, or a note's or a balloon's arrowhead: its tip slides along its pick, below; mitcad#1295, mitcad#3186), `at`, `picks` (drawn afresh), `along`, `format` (the fields that change; `null` back to the default), `tolerance` (`null`: none), `text`, `letter`, `frame`, `finish`, `weld`, `line_offset`, `text_offset` (`null`: the default), `arrows` (`inside`, `outside`; `null`: Auto, mitcad#4120); a text note's `text`, `at`, `move`, `height` | undo step `Move dimension 3 of Drawing1` (a move alone) or `Edit dimension 3 of Drawing1` |

## Hidden views and annotations, and the sheets' contents

**Hidden, kept.** `edit_drawing_view` with `"hidden": true` hides a view
on its sheet, `false` shows it again; `edit_drawing_annotation` with
`hidden` does the same for an annotation on a view (dimensions, centre
marks, notes, symbols, tables, balloons). Alone, the undo step is `Hide
view 3 of Drawing1`, `Show view 3 of Drawing1`, `Hide dimension 4 of
Drawing1`, `Show note 5 of Drawing1`; with other fields it is the edit's
(`Edit view 3 of Drawing1`). Hiding or showing projects nothing and
recomputes nothing, and an annotation is hidden without its view being
worked out (so one whose view cannot be drawn hides too). A text note on
the sheet and a line, an arc or a text drawn on the sheet or in a view
are not hidden (`a text note has a text, a place and a height only`,
`only an annotation on a view is hidden or shown again`). Nothing is
removed: the view keeps its place, scale, style, subject, breaks, label,
annotations and the views from it; the annotation its picks and places.
The design file writes `"hidden": true` on them (left out when shown);
a MitCad from before reads no such field and refuses the file.

## Moving a note's or a balloon's arrow

`edit_drawing_annotation` with `slide` (`[dx, dy]`, a drag on the sheet)
takes a note and a balloon too, besides a datum label and a feature
control frame (commands-2.md, *Annotations on drawing views*, `slide`
and `tip_along`). The arrow's tip moves to the point of its pick nearest
where the drag takes it, clamped to the pick's ends (a point pick keeps
its point; a face picked face on moves the point over the face's plane);
`at` and `tip_along` become that point's, so the arrow keeps its place
along the edge when the model or the view changes. Unlike a datum's
square or a frame, which keep their `text_offset` and follow the tip, a
note's shoulder and a balloon's circle stay where they are on the sheet:
`text_offset` is set again from the new tip (from the default, 10, 8 for
a note and 12, 10 for a balloon, when it was left out). The picks stay,
so a balloon, also one a parts list placed (`balloons`), keeps its body
and occurrence and with them its row's number. One undo step, `Move note
3 of Drawing1` or `Move balloon 7 of Drawing1`. A `move` still moves the
text or the circle alone. A note's and a balloon's `tip_along` is a
fraction from 0 to 1, as a frame's; left out until the arrow is first
slid (the arrow then is the pick's point nearest `at`, as before). The
other annotations still refuse `slide`.

Code: `core/model-drawing/src/annotate.rs` (`slid`, `kept_label`,
`keep_label`), `core/model-api/src/drawing_annotations.rs`
(`edit_drawing_annotation`), `core/model/src/drawing/annotate_def.rs`
(`ViewAnnotation::check`). Tests: `core/model-drawing/src/annotate.rs`
(`a_notes_and_a_balloons_arrow_slides_along_its_edge_and_its_label_stays`:
the slide, its clamp, an edge made twice as long, the label dragged
alone), `core/model-tests/drawing-views/src/drawing_annotation_tests.rs`
(`a_notes_arrow_slides_along_its_edge_and_its_text_stays`: the slide,
its undo, the text dragged alone, the file, a longer edge in the model)
and `core/model-tests/drawing/src/table_tests.rs`
(`a_parts_list_balloons_arrow_slides_along_its_edge_and_keeps_its_row`:
a balloon the parts list placed slid to its edge's ends, its circle,
pick and number kept, the file, undo).

## Drawing annotation colors

A drawing's dimension (`linear`, `angle`, `radius`, `diameter`,
`ordinate`), `hole_callout`, `center_mark`, `centerline` and
`center_pattern` take a color of their own: `edit_drawing_annotation`'s
`color`, one of `red`, `yellow`, `green`, `cyan`, `blue`, `magenta`,
`gray`; `null` sets it back to Auto (the sheet's ink). It is stored as the
annotation's `color` (left out for Auto, so drawings written before open
as they were) and listed in the `drawing` query's annotation entries. A
color on another annotation, a text note, or a line, arc or text drawn on
the sheet is refused in words ("only a dimension, a hole callout, a center
mark or a centerline has a color of its own"). A color alone (or with
`hidden`) changes nothing else and is one undo step, `Color <kind> <id> of
<drawing>`, without working the view out, so a broken annotation takes
one too; several annotations are colored or reset as one step by running
one edit each and `merge_undo` (the Drawing panel's multiple selection).
The model's annotations a view brings in and the center marks and
centerlines a view draws by itself are always in Auto.

Code: `core/model/src/drawing/annotate_def.rs` (`AnnotationColor`,
`ViewAnnotation::color`, `AnnotationType::takes_color`),
`core/model-drawing/src/annotate.rs` (`lay_out`), `svg.rs`, `pdf.rs`,
`dxf.rs` (`annotation_layer`), `core/model-api/src/drawing_annotations.rs`
(`edit_drawing_annotation`), `core/model-api/src/drawings.rs`
(`group_json`, `annotation_colors_json`). Tests:
`core/model-drawing/src/annotation_color_tests.rs` (the groups and the four
writers, the DWG read back), `core/model-tests/drawing/src/annotation_color_tests.rs`
(mock kernel: two dimensions in two colors, a multiple selection set and
reset in one step, save and reopen, a model and a view change, the
exported files read back, Auto as before). The panel:
[app/COMMANDS.md](../../../app/COMMANDS.md#drawing-annotation-colors-mitcad3188).

## Lines and arcs that follow their snaps, and Hatch

`edit_drawing_annotation` keeps the references when the pen changes. An
item that refers is edited where it is drawn now: given new `points`, a
point left where it was keeps its reference and a point moved drops its
own, unless `refs` comes with the `points` (then those, checked as when
added); a `move` (a drag of the whole item) drops them all. `refs` alone,
on the sheet, or on a text or a hatch is refused. Paths and names of the
references follow the design as annotations' picks do (an occurrence
moved to another parent, a component's drawing copied).

**Hatch.** `"type": "hatch"` with a `view`, `at` (a sheet point inside
the area), `angle` (45 (default) or 135 degrees) and `spacing` (paper mm,
0.5 to 20; default 2.5, section hatching's plain one): the area of the
view around `at` that its visible edges (lines, arcs and circles as they
are, polylines as lines, B-splines as themselves) and its own lines and
arcs as drawn close, found with the sketches' region finder
(`mitcad_model::sketch::regions`): the area the point lies in, its holes
left out. The point is kept in the view's coordinates and the area found
again on every draw, so it follows the design. Drawn by
`hatching::draw` on the hatch pen in its group (`sketch`, `A<id>`), so it
is in the sheet and in every export and print as section hatching is
(DXF and DWG on the `HATCH` layer). Where no area closes around the
point it is `broken: true` with "no closed area lies around its point: …"
and listed beside the view. `edit_drawing_annotation` takes `angle`,
`spacing`, `at` and `move`; `delete_drawing_annotation` deletes it.
Refused: on the sheet ("a hatch is drawn in a view"), `points`, a pen, a
text or a height, a spacing out of range, `angle` or `spacing` on
anything else.

## Drawing center line ends, section letters and Drawing settings

**A center mark's and a centerline's ends and pattern.** A `center_mark`
or `centerline` added by hand takes a reach and a pattern of its own:
`edit_drawing_annotation`'s `reach`, an object of signed paper mm, each
end given changing and the others staying: a line's or an arc's `start`
and `end` (a centerline's first and second end by its picks, between
parallel edges along the first edge's direction; a curved slot's arc its
counter-clockwise start and its end, along the arc; a round face's axis
seen from the side from its start), a cross's `left`, `right`, `top` and
`bottom` arms on the sheet's axes it draws them along. Positive runs the
end on beyond where it always ended (the circle's rim or the line's last
pick and 2.5 mm), negative stops it short, 0 is where it always ended.
`linked` (Link Ends, off by default) is stored with them: an end given
while it is on moves the opposite end on its axis (start with end, left
with right, top with bottom) by as much, unless that one is given too.
`reach: null` sets every end back to 0 and Link Ends off. `pattern` sets
its pattern (`continuous`, `dashed`, `chain`, `phantom`, narrow); `null`
is Auto, the drawing's `center_pattern`, else long dash dotted (a small
circle's cross continuous, as always). They are stored as the
annotation's `reach` (its non-zero ends and `linked`) and `pattern`, left
out when unset, so drawings written before draw as they did; the
`drawing` query's annotation entries list them. An edit of the ends lays
the annotation out on its picks first and is refused in words where an
arm would end at or behind its center ("a center mark's arm is shortened
past its center"), a line's ends would meet or pass one another, or an
arc's would ("… past its other end"); every end moves at most 500 mm
either way. A reach or a pattern on another annotation, a pattern of
Auto or a reach on a line or an arc drawn in a view, is refused in words.
The undo step is `Edit <kind> <id> of <drawing>`.

## Linked sketched local-section boundaries

- **Edits follow:** every drawing change (`set_drawing`) makes a linked
  boundary's `sides` again of its lines and arcs when one of them changed
  (`edit_drawing_annotation` `points`, a move, a turn of the view): the
  loop of those lines and arcs only, from the first, their ends joining
  within 0.5 mm of paper as when picked. Lines drawn since do not change
  it, even where they branch from it. While the lines and arcs do not
  close it (a corner moved by editing one line after the other) the local
  section keeps the sides it had, and follows again once they close. A
  change of anything else (a view's scale) leaves it as it is.

## A drawing dimension's text on several lines

- **Its texts.** `add_drawing_annotation` and `edit_drawing_annotation`
  keep, in `format`, a line break at the end of `before` and at the start
  of `after` (as a hole callout's, mitcad#2212) and every line break
  inside `before`, `after` and `replace`; spaces at their ends are
  trimmed. A break at the end of `before` puts its text on lines above the
  value, one at the start of `after` puts its text on lines below it; a
  break inside a text starts a new line there. The value and its
  tolerance are worked out as before while `replace` is null.

## Missing balloons of a parts list

A parts list's rows follow the design, its balloons do not: a row added
after the list was placed with `"balloons": true` (or after its balloons
were placed by hand) has none ([Tables on drawing
views](commands-2.md#tables-on-drawing-views)). `edit_drawing_annotation`
on a parts list with `"add_missing_balloons": true` fills the gaps once,
on the list's own view; the model never does it on its own when the
design changes.

```json
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 6, "add_missing_balloons": true}
```

The app's Bill of Materials has **Add Missing Balloons** in its context
menu on the sheet (app/COMMANDS.md).

## Linked faces followed by their names in the design, Update Link's preview and Re-attach

**Re-attach.** The query `reattach_proposal` (`{"pick": <any JSON>}`: a
drawing's pick, a joint's origin, a feature's definition, a face's name)
answers `pick` with each face marked gone replaced by the face proposed
for it, also inside edges' and vertices' names, or `null` when none is
proposed. The command `reattach_feature` (`{"uid": "F12"}`) puts the
proposed faces into a feature's definition, everything else of it (its
parameters, offsets, limits) as it was, one undo step `Re-attach
<name>`; refused with nothing changed when none of its faces has a
proposal ("Joint1 uses no geometry of a linked design that another was
proposed for; pick it again in its panel"). A drawing's annotation takes
its new pick through `edit_drawing_annotation`'s `picks`, its format,
tolerance, place and texts kept.

## A side-on radius's or diameter's value dragged along its line

A radius or a diameter of a circle seen edge on or a round face seen from
the side is drawn as a linear dimension across it. Its drag
(`edit_drawing_annotation`'s `move`, and the `drawing_snap` query's
answer for it) now moves it as a linear dimension's drag does: the
drag's part across the line moves the line (`line_offset`), its part along
the line moves the value along it (`text_offset`'s along part), also past
either extension line, the line run on to it, under ISO and ASME. Before,
only the line moved and the value stayed between the extension lines.

Code: `core/model-drawing/src/annotate.rs` (`moved`, `side_on`, shared
with `round`; `asme_drawn_between`), `core/model-api/src/drawing_annotations.rs`
(`edit_drawing_annotation`), `core/model-api/src/drawing_spacing.rs`.
Tests: `core/model-drawing/src/annotate_side_on_drag_tests.rs` (a 10 mm
hole seen from the side at 1:5 and a 40 mm one at 1:1, its value dragged
past either extension line with the line run on to it, a drag across, a
drag of nothing, under ISO and ASME; a radius and a circle seen edge on;
an ASME value past the end dragged from there; a circle seen end on as
before).

## Dimension arrows inside or outside

- **`arrows`** on the annotation: `"inside"` or `"outside"`, kept in the
  file (left out for Auto). Taken by a linear dimension (horizontal,
  vertical or aligned), a diameter (seen end on or from the side) and an
  angle; anything else refuses it in words (`only a linear, a diameter or
  an angle dimension has its arrows inside or outside by choice`; a text
  note: `a text note has a text, a place and a height only`).
  `edit_drawing_annotation` sets it (`"arrows": "outside"`) or sets it
  back to Auto (`"arrows": null`), one undo step (`Edit dimension 3 of
  Drawing1`); other edits keep it. An ASME dimension on an upright line
  too short for its value (its value on an elbow, mitcad#2621) set to
  Inside keeps the line run on from its end to the elbow. An angle set to
  Outside has its arrows beyond the arc's ends, pointing in, the arc run
  on past each; where that run-on would close the arc into a circle, its
  arrows stay inside.

Code: `core/model/src/drawing/annotate_def.rs` (`ArrowSide`,
`ViewAnnotation::arrows`, `outside_arrows`, `AnnotationType::takes_arrows`),
`core/model-drawing/src/annotate.rs` (`dimension_line`,
`unidirectional_text`, `round`, `diameter_end_on`, `angle`),
`core/model-drawing/src/compose.rs` (`too_short_for_arrows`),
`core/model-api/src/drawing_annotations.rs` (`edit_drawing_annotation`).
Tests: `core/model-drawing/src/annotate_arrows_tests.rs` (a Ø13 circle
at 1:2 outside, its run-on, ISO and ASME; a Ø40 at 1:1 inside; Inside
and Outside forcing a diameter seen end on and from the side and a
linear dimension of room and of none, ISO and ASME; an angle's arrows
outside with its arc run on; a radius refused a choice) and
`core/model-tests/drawing/src/arrow_side_4120_tests.rs` (the Ø13 hole at
1:2 through the api: its arrows outside by themselves; a linear set
Outside and the diameter Inside, one undo step each, saved and opened
again; back to Auto; a center mark, a text note and an unknown side
refused).

## Annotations on drawing views

**Datum labels on an extension line and on a face** (mitcad#1296, ISO
5459):

- `terminator`: `"triangle"` or `"dot"` (a filled dot, 1 mm radius,
  the leader from its middle), given on `add_drawing_annotation` and
  `edit_drawing_annotation` (`null`: back to the default); left out, a
  dot on a face picked face on and a triangle on anything else. Only a
  datum label has one.

- `arrows` (mitcad#4120): a linear's, a diameter's or an angle's arrows
  `"inside"` or `"outside"`, set by `edit_drawing_annotation` (`null`:
  Auto, outside where the line or a circle's diameter is too short for
  two arrows); see *Dimension arrows inside or outside* in commands.md.

**Datum letters** are one set for the model and its drawings: a datum
label of a drawing takes the first letter that neither the model's nor
any drawing's datum labels have and no frame refers to (the model's
`next_datum_letter`, which counts the drawings' too), and a letter in use
anywhere is refused (`datum A exists: DatumA`, `datum B exists: a datum
label of Drawing1`), in the model as on a drawing. An edit that keeps an
annotation's letter is no new claim (a file where two drawings share a
letter edits as before). A copy of a component (Paste New, Insert
Component as a copy) gives its drawings' datum labels the next free
letters where theirs are in use in the design, and their frames refer
to the new letters (mitcad#718). A datum's new letter reaches every frame
that refers to its old one, in the same undo step (mitcad#745): a model
datum's (`edit_annotation` with `letter`) the model's frames and every
drawing's, a drawing datum's (`edit_drawing_annotation` with `letter`)
its own drawing's frames, the other drawings' and the model's. A frame,
of the model or of a drawing, warns of a datum no label has only when
neither the model nor any drawing has that label.

## Tables on drawing views

`edit_drawing_annotation` takes `table` with what changes, `picks` (a
hole table's origin; `[]`: none), and `move` or `at` (a table's place on
the sheet: whatever its picks); undo steps `Add hole table 5 to
Drawing1`, `Edit parts list 6 of Drawing1`, `Move balloon 7 of Drawing1`.
A balloon is dragged as a note is: its circle's place is kept from its
pick (`text_offset`, 12, 10 mm when left out), so it moves with its
component.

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

**Leader angles** (mitcad#1294). A drag of a note's text, a datum
label's square or a feature control frame (`edit_drawing_annotation`
with `move`) snaps in `drawing_snap` so that its leader runs at a
multiple of 45 degrees (0, 45, 90, … 315, counter-clockwise from the
sheet's x) when it would run within 4 degrees of one, its length kept:
a note's leader from its arrow to its shoulder, a frame's from its
arrow to the side of the frame it leaves, a datum's from its triangle's
apex to the side of its square it meets (*Annotations on drawing
views*). `free`: as dragged. The answer's `angle` is the snapped one.
A hole callout's drag also returns `preview` when the callout can be
drawn. Its `group` has the same items as in the drawing's `groups` and
its `box` gives the bounds in sheet millimetres. The group is laid out
after applying the answer's `move`, with or without a snap (mitcad#2253).
The logic is `core/model-drawing/src/annotate.rs` (`leader_line`,
`snap_leader`, `datum_label`); tests there (a datum on a horizontal edge
with its square below left, above, left and right; a frame left, right,
above and below its arrow; drags near 45, 90 and 180 degrees and ten
degrees off) and in `spacing_tests.rs`.

## Read-only BOM grouping

A drawing parts-list annotation's `table.group_identical` boolean uses the
same comparison, defaults to false, and can be supplied to
`add_drawing_annotation` or `edit_drawing_annotation`. It is saved with the
table as usual, with every source key and placement retaining the grouped
item number for balloons. Row levels, sorting and shown property columns
continue to apply.

## Line styles in drawing views

**The long dash double dotted pattern.** Every pattern takes `phantom`
now (ISO 128 type 05, the phantom line: 12, 1.5, 0.5, 1.5, 0.5, 1.5 mm),
the lines and arcs drawn by hand too (`add_drawing_annotation`,
`edit_drawing_annotation`; *Drawing defaults, sketches, patterns and
turned views*), written as `width` and `pattern` in files. Pens of the
`drawing` query: `phantom`, `phantom_thick`, `phantom_extra_thick`.

## ASME values past a line's end dragged from where they are

Under ASME a linear (or aligned) dimension's value that does not fit
between the feet of its line is drawn beyond the line's end, past an arrow
(above). A drag of such a dimension without a `text_offset`
(`edit_drawing_annotation`'s `move`, and the `drawing_snap` query's
answer for it) starts from where the value is drawn, as far beyond the end
as the value's width in its own letters (`height`, else the drawing's)
takes it: a drag of nothing leaves the value where it is, and the value
follows the pointer from there (its `text_offset` gets the along part
that keeps it in place, plus the drag's along part). A value that fits,
a short upright line's elbow and every ISO dimension start their drag as
before. `annotate::moved` takes the dimension's words for this (`None`:
from the line's middle, as before); the api passes them for linear
dimensions.

Code: `core/model-drawing/src/annotate.rs` (`moved`, `linear_feet`,
`asme_drawn_along`), `core/model-api/src/drawing_annotations.rs`
(`value_words`, `edit_drawing_annotation`), `drawing_spacing.rs`. Tests:
`core/model-drawing/src/annotate_asme_drag_tests.rs` (a drag of 0 mm and
of 5 mm past the end, either end and an aligned line, a value that fits,
ISO unchanged) and
`core/model-tests/drawing-views/src/asme_leader_tests.rs`
(`an_asme_value_past_its_line_s_end_is_dragged_from_where_it_is`: the
`drawing` query's text at the place the PDF export writes it, before and
after each drag).

## A drawing's own hole callouts

A drawing annotation of the type `hole_callout` (`add_drawing_annotation`
on a view, as the other leaders) writes a hole's size information on a
leader note, picked on the view instead of a hole table:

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
