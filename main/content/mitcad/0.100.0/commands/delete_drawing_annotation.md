{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_drawing_annotation",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_drawing_annotation.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_drawing_annotation.json)

Drawing annotations' commands and queries \> \`delete\_drawing\_annotation\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_drawing_annotation.json)

## Native command JSON Schema

Deletes annotations (one, or several at once). Its reference: model\_reference \{"command": "delete\_drawing\_annotation"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_drawing_annotation" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` annotation ` | ` integer ` | No | One annotation by its id |  |
| ` annotations ` | ` array ` of (` integer `) | No | Instead of annotation: several by their ids |  |


### Structure: ` annotations `

- ` Array item ` — ` integer `

### Upstream examples (not replay-verified)

```json
[
  {
    "annotation": 3,
    "cmd": "delete_drawing_annotation",
    "drawing": "D1"
  },
  {
    "annotations": [
      3,
      4
    ],
    "cmd": "delete_drawing_annotation",
    "drawing": "D1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes annotations (one, or several at once). Its reference: model_reference {\"command\": \"delete_drawing_annotation\"}.",
  "examples": [
    {
      "annotation": 3,
      "cmd": "delete_drawing_annotation",
      "drawing": "D1"
    },
    {
      "annotations": [
        3,
        4
      ],
      "cmd": "delete_drawing_annotation",
      "drawing": "D1"
    }
  ],
  "properties": {
    "annotation": {
      "description": "One annotation by its id",
      "type": "integer"
    },
    "annotations": {
      "description": "Instead of annotation: several by their ids",
      "items": {
        "type": "integer"
      },
      "type": "array"
    },
    "cmd": {
      "const": "delete_drawing_annotation"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "delete_drawing_annotation",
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

Drawing annotations' commands and queries > `delete_drawing_annotation`

| Command | Fields | Result |
|---|---|---|
| `delete_drawing_annotation` | `drawing`, `annotation` or `annotations` | `deleted`; undo step `Delete annotation 3 of Drawing1` |

### Lines, arcs, texts and centre patterns > Lines, arcs and texts outside the model

`add_drawing_annotation` takes `"type": "line"` (`points`: its two ends),
`"arc"` (`points`: its centre, its start and its end, counter-clockwise
from the start; an end the way the start lies makes a whole circle) and
`"text"` with a `view` (`at`, `text`, `height`), each with a pen (below;
not a text's) and, instead of a view, a `sheet` (0): points are sheet
millimetres. On the sheet they are kept in sheet millimetres (a text on
the sheet is a text note); in a view in its coordinates (model
millimetres in the view's plane), so that they move, scale and turn with
the view; they pick nothing of the model and follow nothing else. Their
ids are the drawing's annotation ids: `edit_drawing_annotation` takes
`points` (as when added), `pen`, `width`, `pattern`, `text`, `height`,
`at` (a text's place) and `move` (a drag on the sheet), undo steps `Add
line 4 to Drawing1`, `Move arc 5 of Drawing1`, `Edit text 6 of
Drawing1`; `delete_drawing_annotation` deletes them, and a view's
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

# Drawing annotations

Each command and query of this topic has one entry, a heading with its
name: [`add_annotation`](#add_annotation), [`edit_annotation`](#edit_annotation),
[`delete_annotation`](#delete_annotation), [`annotations`](#annotations-1),
[`next_datum_letter`](#next_datum_letter),
[`geometric_characteristics`](#geometric_characteristics),
[`set_annotation_text_height`](#set_annotation_text_height),
[`annotation_text_height`](#annotation_text_height) (the model's
annotations); [`add_drawing_annotation`](#add_drawing_annotation),
[`edit_drawing_annotation`](#edit_drawing_annotation),
[`delete_drawing_annotation`](#delete_drawing_annotation),
[`propose_drawing_welds`](#propose_drawing_welds),
[`drawing_pick`](#drawing_pick), [`drawing_snap`](#drawing_snap),
[`drawing`](#drawing) (a drawing's annotations, picks and sheets);
[`edit_drawing_sheet`](#edit_drawing_sheet),
[`edit_drawing_title_block`](#edit_drawing_title_block) (sheets and title
blocks); [`sheet_metal_list`](#sheet_metal_list). The sections before
the entries say what the entries share: the annotations' fields, the
picks on a drawing's views, the annotation types and how they are drawn.

## Annotations on drawing views

Dimensions, centre marks and centrelines, leader notes, datum labels,
feature control frames, surface finish, weld and edge break symbols, hole
callouts, tables and balloons on a drawing's views, lines, arcs, texts and
hatches drawn in them, and text notes, symbols, lines and texts on its
sheets (`core/model/src/drawing/annotate_def.rs`,
`core/model-drawing/src/annotate.rs`, `api/drawing_annotations.rs`). One
engine with the [annotations of the model](#annotations): a dimension's
value is written by the same code, with its prefix (Ø, R), decimals, own
text (`format`: `decimals`, `prefix`, `before`, `after`, `replace`, and
the length display), tolerance (`tolerance`: `symmetric`, `deviations`,
`limits` or an ISO 286 `fit` code) and the same checks; a datum label's
letter and a frame's `frame` are those of [Datums and feature control
frames](#datums-and-feature-control-frames). The commands are
[`add_drawing_annotation`](#add_drawing_annotation),
[`edit_drawing_annotation`](#edit_drawing_annotation) and
[`delete_drawing_annotation`](#delete_drawing_annotation); the queries
[`drawing_pick`](#drawing_pick) (what a click picks),
[`drawing_snap`](#drawing_snap) (where a placing click or a drag lands)
and [`drawing`](#drawing) (the sheet as drawn).

### Annotations on drawing views > Leaders and symbols

**Surface finish symbols** (ISO 1302). `finish` takes `process` (`any`,
`removal`, `no_removal`), `text` (the requirement, `Ra 1.6`), `rotation`
(degrees counter-clockwise from upright, a whole turn at most either way)
and `stand` (`"left"` or `"right"`: the side of its pick it stands on, by
the pick's own direction at the tip as its view shows it: an edge's from
its start to its end, a circle's counter-clockwise, a round face's outline
along its axis). Without `rotation`, a symbol with a `stand` rises square
to its pick at its tip on that side; with `rotation` it is turned so on
the sheet whatever its pick (and turns with its view when the view is
rotated); without either (a finish on a point, one of an older file) it
stands upright. Its requirement reads from the bottom or the right: where
it would read from the top or the left, the symbol is drawn mirrored, its
long leg on the other side. A new symbol on a view gets its `stand`
unless the command gives `rotation` or `stand`: the side its symbol was
placed to when `at` puts it off its tip, else the side where the view
shows no material 1 mm of paper from the tip (inside a section's cut
face, or inside a planar face the view sees face on), else, where both
sides or neither show material, the side away from the view's middle;
none on a pick that runs no way (a point). It is worked out again when the
symbol's `picks` change and when an edit leaves its `finish` with neither
`rotation` nor `stand`. **On the sheet**: `"type": "finish"` with no
`view` makes a symbol of the sheet (a general requirement, a legend's
symbol): `sheet` (0), `at` (its root, sheet mm), `finish` (`process`,
`text`, `rotation`; no `stand`), `height`; no picks, points, pen or
`text` (`a surface finish symbol has no text of its own: its requirement
is its finish's text`). It is kept as one of the sheet's `notes` with its
`finish` and no `text`; the `drawing` query lists it with `"type":
"finish"`, `"view": null`, its `finish` and its requirement as `label`;
its group is `surface-finish`, upright or turned by its rotation, no
leader. `edit_drawing_annotation` takes its `finish`, `at`, `move` and
`height` (anything else refused, and a `finish` for a text note);
`delete_drawing_annotation` deletes it. Undo steps `Add surface finish
symbol 4 to Drawing1`, `Move surface finish symbol 4 of Drawing1`, `Edit
surface finish symbol 4 of Drawing1`. The application: Surface Finish
clicked on the sheet away from every view adds the sheet's symbol there;
its panel's Rotation (°) row (empty: Auto) sends `finish` with `rotation`;
a drag that starts on a finish symbol's root (its leader's arrow once it
has one) or on a weld symbol's arrow slides the tip.

### Annotations on drawing views > Lines, arcs, texts, rectangles and hatches

- **`line`** (`points`: its two ends), **`arc`** (`points`: its centre,
  its start and its end, counter-clockwise from the start; an end the way
  the start lies makes a whole circle) and **`text`** (`at`, `text`,
  `height`), each with a `view` or, instead, a `sheet` (0): points are
  sheet millimetres. On the sheet they are kept in sheet millimetres (a
  text on the sheet is a text note); in a view in its coordinates (model
  millimetres in the view's plane), so that they move, scale and turn with
  the view. Their ids are the drawing's annotation ids. Undo steps `Add
  line 4 to Drawing1`, `Move arc 5 of Drawing1`, `Edit text 6 of
  Drawing1`; `delete_drawing_annotation` deletes them, and a view's
  deletion takes its own along. Refused: other annotations' fields on
  them, a line of no length, an arc of no size or turning backwards, a
  text without its text or place, a pen for a text, `points` or `pen` for
  other annotations (`… no points or pen`), a text in a sheet's `sketch`
  in a file.
