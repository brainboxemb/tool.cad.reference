{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "edit_drawing_annotation",
  "type": "reference",
  "url": "/mitcad/0.79.0/commands/edit_drawing_annotation.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.79.0/commands/edit_drawing_annotation.json)

Weld symbols on drawing views

[Schema-only JSON](../../../../mitcad/0.79.0/schemas/edit_drawing_annotation.json)

## Native command JSON Schema

Changes an annotation; what is given changes, null sets a field back to its default. Its reference: model\_reference \{"command": "edit\_drawing\_annotation"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` annotation ` | ` integer ` | Yes | The annotation by its id |  |
| ` cmd ` | ` "edit_drawing_annotation" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` along ` | ` string ` | No | A linear dimension's direction | enum: ` ["horizontal", "vertical", "aligned"] ` |
| ` at ` | ` array ` of (` number `) | No | Its dimension line or text through this point; a text note's new place: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finish ` | ` object \| null ` | No | A surface finish symbol; null removes it |  |
| ` format ` | ` object ` | No | What of its value's format changes (model\_reference \{"section": "Annotations on drawing views"\}) |  |
| ` frame ` | ` object ` | No | A feature control frame (model\_reference \{"section": "Annotations on drawing views"\}) |  |
| ` height ` | ` number \| null ` | No | Its letters' height, mm (null: the drawing's); null sets it back to its default |  |
| ` hidden ` | ` boolean ` | No | An annotation on a view hidden on the sheet (kept, not drawn, exported or printed), or shown again |  |
| ` letter ` | ` string ` | No | A datum label's letter |  |
| ` line_offset ` | ` number \| null ` | No | Its dimension line's offset, mm; null sets it back to its default |  |
| ` move ` | ` array ` of (` number `) | No | Its line or text moved by this (a drag): \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` pattern ` | ` string ` | No | A line's or an arc's pattern | enum: ` ["continuous", "dashed", "chain", "phantom"] ` |
| ` pen ` | ` string ` | No | A line's or an arc's pen by its older name | enum: ` ["thin", "thick", "extra_thick", "hidden", "chain"] ` |
| ` picks ` | ` array ` of (` object \| array `) | No | What it is attached to: picks of model topology seen in the view (\{"body", "occurrence", "edge" or "face", "point": start\|end\|center, ...\}, as the drawing\_pick query answers), or sheet points \[x, y\] (mm) where the nearest pick of the view is found |  |
| ` points ` | ` array ` of (` array ` of (` number `)) | No | A line's or an arc's points, as when it was added |  |
| ` slide ` | ` array ` of (` number `) | No | A datum label's triangle or a frame's arrow dragged by this: its tip slides along its pick: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` table ` | ` object ` | No | A hole table's or a parts list's settings (model\_reference \{"section": "Tables on drawing views"\}) |  |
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
    "annotation": {
      "description": "The annotation by its id",
      "type": "integer"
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
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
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
      "description": "A line's or an arc's pattern",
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
    "slide": {
      "description": "A datum label's triangle or a frame's arrow dragged by this: its tip slides along its pick: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "table": {
      "description": "A hole table's or a parts list's settings (model_reference {\"section\": \"Tables on drawing views\"})",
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

Annotations on drawing views

| Command | Fields | Result |
|---|---|---|
| `edit_drawing_annotation` | `drawing`, `annotation`, and what changes: `move` (`[dx, dy]`, a drag on the sheet), `slide` (`[dx, dy]`, a drag of a datum label's triangle or a frame's arrow: its tip slides along its pick, below; mitcad#1295), `at`, `picks` (drawn afresh), `along`, `format` (the fields that change; `null` back to the default), `tolerance` (`null`: none), `text`, `letter`, `frame`, `finish`, `weld`, `line_offset`, `text_offset` (`null`: the default); a text note's `text`, `at`, `move`, `height` | undo step `Move dimension 3 of Drawing1` (a move alone) or `Edit dimension 3 of Drawing1` |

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

## Annotations on drawing views

**Datum labels on an extension line and on a face** (mitcad#1296, ISO
5459):

- `terminator`: `"triangle"` or `"dot"` (a filled dot, 1 mm radius,
  the leader from its middle), given on `add_drawing_annotation` and
  `edit_drawing_annotation` (`null`: back to the default); left out, a
  dot on a face picked face on and a triangle on anything else. Only a
  datum label has one.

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
