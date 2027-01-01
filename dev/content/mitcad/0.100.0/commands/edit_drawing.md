{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_drawing",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_drawing.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_drawing.json)

Drawings in the design

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_drawing.json)

## Native command JSON Schema

Renames a drawing and sets the defaults of its dimensions and annotations. Result: drawing. Its reference: model\_reference \{"command": "edit\_drawing"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_drawing" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` alternate_units ` | ` string \| null ` | No | Alternate Units: the length every linear, aligned, ordinate, radius and diameter dimension of the drawing without its own format.alternate\_units writes again after its own (25.4 mm / 1 in); null: off | enum: ` ["fractional_inches", "feet_inches", "mm", "cm", "m", "in", "ft", null] ` |
| ` center_dimension_text ` | ` boolean ` | No | Center Dimension Text: while Snap to Grid is on, a linear dimension placed, dragged or re-attached on the grid keeps its text in the middle between its extension lines, the middle of its line on the grid |  |
| ` center_pattern ` | ` string \| null ` | No | The pattern of its center marks and centerlines added by hand without their own; null: long dash dotted (a small circle's cross continuous) | enum: ` ["continuous", "dashed", "chain", "phantom", null] ` |
| ` center_reach ` | ` number \| null ` | No | How much further every end of its center marks and centerlines added by hand reaches, paper mm, -100 to 100, added to each one's own; null: 0; null sets it back to its default |  |
| ` decimal_separator ` | ` string ` | No | Decimal Separator: the numbers the drawing writes (dimensions, tolerances, computed table cells, filled values) with a point (12.5) or a comma (12,5) | enum: ` ["point", "comma"] ` |
| ` decimals ` | ` integer \| null ` | No | The decimals of its dimensions and annotations without their own; null sets it back to its default |  |
| ` dimension_color ` | ` string \| null ` | No | New Dimension Color: the color a dimension (linear, angle, radius, diameter, ordinate) added from now on without its own takes; dimensions there keep theirs, other annotations stay Auto; null: none, new dimensions are Auto | enum: ` ["red", "yellow", "green", "cyan", "blue", "magenta", "gray", null] ` |
| ` drag_box ` | ` boolean ` | No | Show Dimension Drag Box: a dimension dragged in the app shows its whole box as well as itself |  |
| ` extension_gap ` | ` number \| null ` | No | Extension Line Gap: how far every extension line of its dimensions, edge extensions and datum labels stands off what it starts from (past the tip of a center mark's arm it runs along), paper mm, 0 to 10; null: 1; null sets it back to its default |  |
| ` extra_thick_width ` | ` number \| null ` | No | Custom Line Widths' Extra Thick Line Width, paper mm, 0.05 to 2; null: 0.7; null sets it back to its default |  |
| ` fraction_precision ` | ` integer \| null ` | No | Fraction Precision: the denominator its fractions are rounded to (1/2 to 1/64 inch); null: 64 | enum: ` [2, 4, 8, 16, 32, 64, null] ` |
| ` grid ` | ` number \| null ` | No | Its grid's step, paper mm, 0.1 to 100; null: 5; null sets it back to its default |  |
| ` label_height ` | ` number \| null ` | No | View Label Height: the letters' height of every view's label (SECTION A-A, DETAIL B) and of its section lines' and detail circles' letters, paper mm, 1.8 to 20; null: 5; null sets it back to its default |  |
| ` length_display ` | ` string ` | No | Length Display: the lengths its dimensions, hole callouts and tables write on its inch and foot sheets, as decimals (the default), fractional inches (122 1/2") or feet and fractional inches (10' 2 1/2"); metric sheets stay decimal | enum: ` ["decimal", "fractional_inches", "feet_inches"] ` |
| ` letter_gap ` | ` number \| null ` | No | How far its sections' letters stand behind their arrows on the cutting line, paper mm, 0 to 100; null: 1.5; null sets it back to its default |  |
| ` line_widths ` | ` string ` | No | Line Widths: the widths of every narrow, wide and extra wide line of the drawing (views, annotations, sheet, print and every export): iso\_128 0.18/0.35/0.7 mm (the default), asme\_y14\_2 0.3/0.6/1.2 mm (ASME Y14.2 gives the thin 0.3 and thick 0.6 mm; it has no extra-thick width, so 1.2 mm is MitCad's own, twice the thick line), custom its thin\_width, thick\_width and extra\_thick\_width; hatching and the frame keep theirs; Standard does not change it | enum: ` ["iso_128", "asme_y14_2", "custom"] ` |
| ` name ` | ` string ` | No | Its new name |  |
| ` paper_units ` | ` string \| null ` | No | Paper Units: the length unit (mm, cm, m, in, ft, um, mil) the application shows and takes its Drawing settings' paper lengths in on every sheet; they stay stored in paper mm and nothing drawn, printed or exported changes; null: the shown sheet's Units; null sets it back to its default |  |
| ` sections_along_line ` | ` boolean ` | No | New section views cut only along their line (bounded) unless the command says otherwise |  |
| ` snap_grid ` | ` boolean ` | No | Snap to Grid: views placed or dragged snap their place to the sheet's grid, annotations on a view to their view's grid (drawing\_snap tells where) |  |
| ` standard ` | ` string ` | No | The dimensioning standard: iso (ISO 129-1, values along their dimension lines) or asme (ASME Y14.5, values horizontal in a break of the line; inch values without a leading zero or the unit); every dimension of the drawing follows | enum: ` ["iso", "asme"] ` |
| ` text_height ` | ` number \| null ` | No | The letters' height of its annotations without their own, mm; null sets it back to its default |  |
| ` thick_width ` | ` number \| null ` | No | Custom Line Widths' Thick Line Width, paper mm, 0.05 to 2; null: 0.35; null sets it back to its default |  |
| ` thin_width ` | ` number \| null ` | No | Custom Line Widths' Thin Line Width, paper mm, 0.05 to 2; null: 0.18; null sets it back to its default |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_drawing",
    "decimals": 1,
    "drawing": "D1",
    "name": "Bracket"
  },
  {
    "cmd": "edit_drawing",
    "drawing": "D1",
    "standard": "asme"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a drawing and sets the defaults of its dimensions and annotations. Result: drawing. Its reference: model_reference {\"command\": \"edit_drawing\"}.",
  "examples": [
    {
      "cmd": "edit_drawing",
      "decimals": 1,
      "drawing": "D1",
      "name": "Bracket"
    },
    {
      "cmd": "edit_drawing",
      "drawing": "D1",
      "standard": "asme"
    }
  ],
  "properties": {
    "alternate_units": {
      "description": "Alternate Units: the length every linear, aligned, ordinate, radius and diameter dimension of the drawing without its own format.alternate_units writes again after its own (25.4 mm / 1 in); null: off",
      "enum": [
        "fractional_inches",
        "feet_inches",
        "mm",
        "cm",
        "m",
        "in",
        "ft",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "center_dimension_text": {
      "description": "Center Dimension Text: while Snap to Grid is on, a linear dimension placed, dragged or re-attached on the grid keeps its text in the middle between its extension lines, the middle of its line on the grid",
      "type": "boolean"
    },
    "center_pattern": {
      "description": "The pattern of its center marks and centerlines added by hand without their own; null: long dash dotted (a small circle's cross continuous)",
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
    "center_reach": {
      "description": "How much further every end of its center marks and centerlines added by hand reaches, paper mm, -100 to 100, added to each one's own; null: 0; null sets it back to its default",
      "type": [
        "number",
        "null"
      ]
    },
    "cmd": {
      "const": "edit_drawing"
    },
    "decimal_separator": {
      "description": "Decimal Separator: the numbers the drawing writes (dimensions, tolerances, computed table cells, filled values) with a point (12.5) or a comma (12,5)",
      "enum": [
        "point",
        "comma"
      ],
      "type": "string"
    },
    "decimals": {
      "description": "The decimals of its dimensions and annotations without their own; null sets it back to its default",
      "type": [
        "integer",
        "null"
      ]
    },
    "dimension_color": {
      "description": "New Dimension Color: the color a dimension (linear, angle, radius, diameter, ordinate) added from now on without its own takes; dimensions there keep theirs, other annotations stay Auto; null: none, new dimensions are Auto",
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
    "drag_box": {
      "description": "Show Dimension Drag Box: a dimension dragged in the app shows its whole box as well as itself",
      "type": "boolean"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "extension_gap": {
      "description": "Extension Line Gap: how far every extension line of its dimensions, edge extensions and datum labels stands off what it starts from (past the tip of a center mark's arm it runs along), paper mm, 0 to 10; null: 1; null sets it back to its default",
      "type": [
        "number",
        "null"
      ]
    },
    "extra_thick_width": {
      "description": "Custom Line Widths' Extra Thick Line Width, paper mm, 0.05 to 2; null: 0.7; null sets it back to its default",
      "type": [
        "number",
        "null"
      ]
    },
    "fraction_precision": {
      "description": "Fraction Precision: the denominator its fractions are rounded to (1/2 to 1/64 inch); null: 64",
      "enum": [
        2,
        4,
        8,
        16,
        32,
        64,
        null
      ],
      "type": [
        "integer",
        "null"
      ]
    },
    "grid": {
      "description": "Its grid's step, paper mm, 0.1 to 100; null: 5; null sets it back to its default",
      "type": [
        "number",
        "null"
      ]
    },
    "label_height": {
      "description": "View Label Height: the letters' height of every view's label (SECTION A-A, DETAIL B) and of its section lines' and detail circles' letters, paper mm, 1.8 to 20; null: 5; null sets it back to its default",
      "type": [
        "number",
        "null"
      ]
    },
    "length_display": {
      "description": "Length Display: the lengths its dimensions, hole callouts and tables write on its inch and foot sheets, as decimals (the default), fractional inches (122 1/2\") or feet and fractional inches (10' 2 1/2\"); metric sheets stay decimal",
      "enum": [
        "decimal",
        "fractional_inches",
        "feet_inches"
      ],
      "type": "string"
    },
    "letter_gap": {
      "description": "How far its sections' letters stand behind their arrows on the cutting line, paper mm, 0 to 100; null: 1.5; null sets it back to its default",
      "type": [
        "number",
        "null"
      ]
    },
    "line_widths": {
      "description": "Line Widths: the widths of every narrow, wide and extra wide line of the drawing (views, annotations, sheet, print and every export): iso_128 0.18/0.35/0.7 mm (the default), asme_y14_2 0.3/0.6/1.2 mm (ASME Y14.2 gives the thin 0.3 and thick 0.6 mm; it has no extra-thick width, so 1.2 mm is MitCad's own, twice the thick line), custom its thin_width, thick_width and extra_thick_width; hatching and the frame keep theirs; Standard does not change it",
      "enum": [
        "iso_128",
        "asme_y14_2",
        "custom"
      ],
      "type": "string"
    },
    "name": {
      "description": "Its new name",
      "type": "string"
    },
    "paper_units": {
      "description": "Paper Units: the length unit (mm, cm, m, in, ft, um, mil) the application shows and takes its Drawing settings' paper lengths in on every sheet; they stay stored in paper mm and nothing drawn, printed or exported changes; null: the shown sheet's Units; null sets it back to its default",
      "type": [
        "string",
        "null"
      ]
    },
    "sections_along_line": {
      "description": "New section views cut only along their line (bounded) unless the command says otherwise",
      "type": "boolean"
    },
    "snap_grid": {
      "description": "Snap to Grid: views placed or dragged snap their place to the sheet's grid, annotations on a view to their view's grid (drawing_snap tells where)",
      "type": "boolean"
    },
    "standard": {
      "description": "The dimensioning standard: iso (ISO 129-1, values along their dimension lines) or asme (ASME Y14.5, values horizontal in a break of the line; inch values without a leading zero or the unit); every dimension of the drawing follows",
      "enum": [
        "iso",
        "asme"
      ],
      "type": "string"
    },
    "text_height": {
      "description": "The letters' height of its annotations without their own, mm; null sets it back to its default",
      "type": [
        "number",
        "null"
      ]
    },
    "thick_width": {
      "description": "Custom Line Widths' Thick Line Width, paper mm, 0.05 to 2; null: 0.35; null sets it back to its default",
      "type": [
        "number",
        "null"
      ]
    },
    "thin_width": {
      "description": "Custom Line Widths' Thin Line Width, paper mm, 0.05 to 2; null: 0.18; null sets it back to its default",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "edit_drawing",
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

Drawings in the design

| Command | Fields | Result |
|---|---|---|
| `edit_drawing` | `drawing`, `name`, and the drawing's settings ([Drawing settings](#drawing-settings)): `decimals`, `text_height`, `standard`, `center_pattern`, `center_reach`, `letter_gap`, `sections_along_line`, `drag_box`, `extension_gap`, `decimal_separator`, `grid`, `snap_grid`, `label_height`, `paper_units`, `line_widths` with `thin_width`, `thick_width` and `extra_thick_width`, `length_display`, `fraction_precision`, `dimension_color`; a cut sheet takes its `name` only | `drawing`; undo step `Rename Drawing1` (a name alone) or `Edit Drawing1` |

## Drawings in the design

On a cut sheet ([Cut sheets](manufacturing.md#cut-sheets)) the generic
commands work on its parts as on views: `edit_drawing_view` with `place`,
`move` or `rotation` (any other field is refused), `delete_drawing_view`,
`edit_drawing` (its name) and `delete_drawing`; `add_drawing_view` is
refused. `export_drawing` with the cut sheet as `drawing` writes it as
`export_cut_sheet` does, without labels.

## Drawing settings

`edit_drawing` sets the drawing's settings (Drawing settings in the
application; `add_drawing` takes `decimals`, `text_height`, `standard` and
`dimension_color`). They are kept in the drawing's `defaults` in the file, each
left out while unset, so that a drawing without them draws as their
defaults say; the `drawing` query gives each under its name (null while
unset, where a default is named). Every change is one undo step
(`Edit Drawing1`).

```json
{"cmd": "edit_drawing", "drawing": "D1", "decimals": 1, "text_height": 2.5}
{"cmd": "edit_drawing", "drawing": "D1", "decimal_separator": "comma"}
{"cmd": "edit_drawing", "drawing": "D1", "paper_units": "in"}
{"cmd": "edit_drawing", "drawing": "D1", "paper_units": null}
{"cmd": "edit_drawing", "drawing": "D1", "dimension_color": "blue"}
{"cmd": "edit_drawing", "drawing": "D1", "alternate_units": "in"}
```

A value out of its range or not one of its values is refused in words.
`add_drawing_annotation` and `edit_drawing_annotation` take `height` for
every annotation (`null`: the drawing's again). File: the drawing's
`defaults` (`decimals`, `text_height`, `standard`, …) and an annotation's
`height`, each left out when none.

Code: `core/model/src/drawing/def.rs` (`DrawingDefaults`),
`core/model-api/src/drawings.rs` (`edit_drawing`).

### Drawing settings > The dimensioning standard

A drawing's dimensions are written to ISO 129-1 (`iso`, the default) or
ASME Y14.5 (`asme`); the model's 3D annotations keep ISO 129-1.
`add_drawing` takes `standard`; left out, the template's (the built-in
ANSI template's is `asme`, ISO's `iso`; [Drawing templates and revisions](#drawing-templates-and-revisions)),
else `iso`. `edit_drawing` takes `standard`: every dimension of the
drawing follows. The `drawing` query gives `standard`; the file the
drawing's `defaults.standard`, left out for `iso`, so a file without it
opens as ISO. A template's optional `standard` is what a drawing made
with it starts with, as its `projection`; `save_drawing_template` keeps
the drawing's.

### Drawing settings > Labels and letters of views

Code: `DrawingDefaults::label_height` and `DrawingView::letter_offsets`
in `core/model/src/drawing/def.rs`; `PlacedView::label_group`,
`section_letters`, `section_letters_at`, `section_letter_box`,
`SectionMark::letter_offsets` and `detail_circle` in
`core/model-drawing/src/compose.rs`; `edit_drawing` and
`edit_drawing_view` in `core/model-api/src/drawings.rs`;
`core/model-api/src/drawing_spacing.rs`. Tests:
`core/model-tests/drawing-views/src/label_height_tests.rs` (5 mm while
unset; 3.5 mm for a section's label and letters and a detail's label and
letter, saved, undone and redone; a 12 mm label 16 mm under its view and
its letters moved behind their arrows; dragged labels keeping their
offsets; heights out of range refused),
`core/model-tests/drawing-views/src/section_letter_tests.rs` (each letter
alone, reset, the parent moved, flipped, saved and reopened, the letters'
gap, a half section's mark, new sections along their line). The panel:
[app/COMMANDS.md](../../../../app/COMMANDS-3.md#drawing-center-line-ends-section-letters-and-drawing-settings-mitcad3466-github-1169).

### Lines of a view > Pens

Lines follow ISO 128's 0.35 series, from one table (`Pen::width` in
`core/model-drawing/src/sheet.rs`) for the PDF and SVG writers and the
application's sheet: visible edges 0.35 mm; dimensions, leaders, tangent
edges and a thread's roots 0.18 mm; hidden edges 0.18 mm dashed, as ISO
128 draws hidden outlines narrow; hatching 0.13 mm; the frame 0.5 mm; the
cutting plane 0.18 mm long dash dotted with its arrows and letter. A
drawing's Line Widths (`edit_drawing`'s `line_widths`,
[Drawing settings](#drawing-settings)) set other widths for the width
classes. The `drawing` query's `pens` give the writers' widths and dashes
in sheet millimetres; the application draws the sheet with them.

## Snap to Grid

A drawing keeps a grid and a switch with its Drawing settings
(`DrawingDefaults`, saved with it): `edit_drawing` takes `grid` (the step,
paper mm, 0.1 to 100; `null`: 5 mm) and `snap_grid` (true or false).
Refused in words: `a drawing's grid step is 0.1 to 100 mm`. The `drawing`
query answers both, `grid` as the step in use (5 when the drawing has
none of its own).

### Snap to Grid > Labels and letters moved

Code: `core/model-drawing/src/grid.rs` (the grid's arithmetic and the
snaps), `annotate::placing_point`, `core/model-api/src/drawing_spacing.rs`
(`drawing_snap`, `snap_point`, `snap_new`), `core/model-api/src/drawings.rs`
(`edit_drawing`, `add_drawing_view`'s `on_grid`, `edit_drawing_view`'s
letters, `label_move`, `label_offset`, the sheet's `label_at` and
`letter_at`), `mitcad_model_drawing::compose` (`PlacedView::label_group`,
`PlacedView::label_at`, `detail_letter_at`, `detail_letter_box`,
`DetailMark::letter_offset`). Tests:
`core/model-tests/drawing-views/src/grid_snap_tests.rs` (the mock kernel:
the grid and the switch kept, refused out of range, saved and read back,
undone; a view dragged lands its place on a 5 mm point, free and off as
dragged; a projected view snaps along its parent only and stays in line;
a new view placed `on_grid` takes a grid point, its projected view along
it; a dimension's line and text, and a note's text, land on the view's
grid (through its place, not the sheet's origin) and stay on it when the
view is dragged onto the sheet's grid; a text on the sheet snaps to the
sheet's grid), `core/model-tests/drawing-views/src/grid_picks_tests.rs`
(points, labels, letters, Line, Arc, Break and Detail View),
`core/model-tests/drawing-views/src/silhouette_tests.rs` (a section's and
a detail's labels dragged, moved with their views, put back and kept in
the file), the unit tests of `grid.rs`; the Linux UI test
`tools/ui-drawing-snap-grid-test.sh`.

#### Annotations on drawing views > Dimensions > Linear and ordinate dimensions

**Extension lines.** Every extension line of a drawing stands off what it
starts from by the drawing's Extension Line Gap (`edit_drawing`'s
`extension_gap`, paper mm, 0 to 10, 1 when unset: [Drawing settings that
annotations follow](#drawing-settings-that-annotations-follow)): linear
and aligned dimensions (also a radius or a diameter across a round face
seen from the side), ordinate dimensions, angular dimensions' rays, edge
extensions (one edge run on, or two to their corner), the run-on lines of
datum labels, feature control frames, surface finish and weld symbols,
and the dimensions a view retrieves from sketches. The overall dimensions
an export without a stored drawing adds (`compose::compose` by
`DrawingOptions::dimensions`) keep 1 mm. When an end of a linear, aligned
or ordinate dimension is a circle's centre (a circle picked, its centre
or a point there) that a centre mark of the view marks (its automatic
centre marks while they are on, or a shown `center_mark` annotation on
the circle seen end on) and its extension line runs along one of the
mark's arms within a degree, the line starts at that arm's tip plus the
gap: the rim, 2.5 mm, the arm's own reach and the drawing's
`center_reach` (`annotate::center_mark_arms`). Otherwise (across the
arms, no mark, a mark hidden) it starts at the centre plus the gap. The
measured value stays the centre's. Where the dimension line's foot lies
within the arm and its gap, no extension line is drawn. A pick of an
arm's outer end is a point of its own and starts the gap off that end.
The sheet's groups carry the lines, so picks on them, a dimension's drag
preview, print and every export show the same lines (`Frame::extension_gap`,
`Frame::marks`, `MarkTips`, `extension_start` in `annotate.rs`;
`ViewAt::extension_gap`, `ViewAt::mark_tips`, `marks_drawn` in
`drawing_annotations.rs`; tests `core/model-drawing/src/extension_gap_4359_tests.rs`,
`core/model-tests/drawing-views/src/extension_gap_tests.rs`).

#### Annotations on drawing views > Dimensions > A dimension's value

- **Its own unit and alternate units** (`format`; the model's annotations
  take them too): `length_display`: `decimal` (of its sheet's unit),
  `fractional_inches`, `feet_inches`, or `mm`, `cm`, `m`, `in`, `ft`
  (decimals in that unit, with the format's `decimals`); `null` or left
  out: its sheet's. `fraction_precision`: 2, 4, 8, 16, 32 or 64; `null`:
  the drawing's. `alternate_units`: `null` or left out: the drawing's
  (`edit_drawing`'s `alternate_units`, off unless set; an annotation in the
  3D view has none); `off`: none, whatever the drawing shows; else the
  length written again after its own,
  in a unit (`mm`, `cm`, `m`, `in`, `ft`: up to two decimals and the unit,
  the drawing's decimal separator, no leading zero for inches under ASME)
  or a fractional display (at its Fraction Precision): `12 mm / .47 in`,
  `12 mm / 1/2"`. Both values then name their unit. `decimal` is refused
  (`alternate units are a unit (mm, cm, m, in, ft) or a fractional
  display`). Not written after a Replace Value text, a thread's
  designation or an angle, nor beside Limits sizes. A length written as
  fractions has no unit after it; tolerance deviations and symmetric
  tolerances stay decimals of the unit (`1 5/8" ±0.005`); angles stay in
  degrees; ASME's inch rules and the Decimal Separator apply to decimal
  values (`dimension_label_as`, `alternate_text` in `annotations.rs`;
  `core/model-api/src/annotations_fractional_5022_tests.rs`). The
  drawing's own length display: [Drawing settings that annotations
  follow](#drawing-settings-that-annotations-follow).

## Weld symbols on drawing views

A drawing annotation of the type `weld` on a view, drawn by the drawing's
standard (`edit_drawing`'s `standard`, a template's default): **ISO 2553**
under `iso`, **AWS A2.4** under `asme`. [`propose_drawing_welds`](#propose_drawing_welds)
proposes them for BUILD's joints or the model's welds.

## Drawing settings that annotations follow

Settings of a drawing and of its views that decide how annotations and
lines are written and drawn. The commands that set them,
`edit_drawing`, `add_drawing_view` and `edit_drawing_view`, are described
in [Drawing views](drawing-views.md); the [`drawing`](#drawing) query
answers each setting under its name.

**Line Widths.** `edit_drawing` takes `line_widths`: `iso_128` (0.18,
0.35, 0.7 mm; the default, left out of the file), `asme_y14_2` (0.3, 0.6,
1.2 mm: ASME Y14.2 gives the thin and the thick width, 0.3 and 0.6 mm; it
has no extra-thick width, so the 1.2 mm is MitCad's own, twice the thick
line, the step ISO 128's series takes) or `custom`, with
`thin_width`, `thick_width` and `extra_thick_width` (paper mm, 0.05 to 2,
refused in words outside; `null` ISO 128's; kept while another set is
chosen). One undo step (`Edit <drawing>`). The `drawing` query answers
`line_widths`, the three Custom widths and `widths` (the three it draws
with). Every pen of a width class takes its width (`Pen::width_in` with
`LineWidths`, from `DrawingDefaults::line_widths`): Thin, Hidden, Chain,
Phantom; Thick and Extra Thick with their dashed, long dash dotted and long
dash double dotted forms. Hatch (0.13) and Frame (0.5) keep theirs. The
sheet carries them (`Sheet::widths`, set by `SheetSetup::widths`): the
drawing query's `pens`, the SVG (and so print), the PDF, the DXF's layer
line weights (the nearest standard weight) and the DWG, and the details
smaller than the pen and the short edges measured by it
(`convention::simplified_with`). The drawing's `standard` does not change
them. A File › Export Drawing laid out without a stored drawing and a cut
sheet draw ISO 128's. A thread's crests and its end line take the body's
or the component's Edit Line pen, and an edge's (This Edge) where they lie
on it (the crest circle on a hole's mouth seen end on); the roots stay
thin. Code: `core/model-drawing/src/convention.rs` (`detail_size_with`,
`simplified_with`, `ThreadInput::pen_source`),
`core/model-drawing/src/sheet.rs` (`LineWidths`, `Pen::width_in`,
`Sheet::widths`), `svg.rs`, `pdf.rs`, `dxf.rs`, `compose.rs`;
`core/model/src/drawing/def.rs` (`LineWidthSet`,
`DrawingDefaults::line_widths`); `core/model-api/src/drawings.rs`
(`edit_drawing`, `pens_json`). Tests: `core/model-drawing/src/convention_tests.rs`
(the body's and the edge's pens on a fitting bore's crests, the SVG, PDF,
DXF and DWG writers);
`core/model-tests/drawing-views` (`line_widths_4683_tests`: ASME Y14.2 and
Custom on every pen, undo, refusals, the file).

**Extension Line Gap.** `edit_drawing` takes `extension_gap`: how far
every extension line stands off what it starts from, paper mm, 0 to 10
(`null`: 1; outside the range refused with `an extension line's gap is 0
to 10 mm`). It is stored in the drawing's `defaults` (left out while
unset) and listed by the `drawing` query as `extension_gap` (`null` while
unset). One undo step, as the other Drawing settings. Where it applies:
[Linear and ordinate dimensions](#linear-and-ordinate-dimensions)
(`DrawingDefaults::extension_gap`, `EXTENSION_GAP`, `MAX_EXTENSION_GAP`).

**Fractional lengths.** `edit_drawing` takes `length_display`: `decimal`
(the default, left out of the file), `fractional_inches` (`122 1/2"`) or
`feet_inches` (`10' 2 1/2"`), for every sheet whose Units are `in` or `ft`
(`drawing::Units::for_drawing`; a metric sheet stays decimal), and
`fraction_precision`: 2, 4, 8, 16, 32 or 64; `null` (and left out) is 64,
as the design's display (another number refused: `a fraction precision is
1/2, 1/4, 1/8, 1/16, 1/32 or 1/64 inch`). The `drawing` query answers both
(`fraction_precision` always a number); one undo step `Edit <drawing>`.
The formatter `mitcad_model::fractional_length_text(millimetres, display,
precision)` (`core/model/src/document/length_display.rs`) rounds to
1/`precision` inch (`FRACTION_PRECISIONS`) with the rules of the
application's `fractionalLengthText`: the fraction in lowest terms, feet
from a whole foot up (`1' 0"` for 11.999 in), the sign in front, `0"` for
what rounds to nothing; None for `decimal`. Every drawing text that writes
a length uses it: dimension values (linear, radius, diameter, ordinate,
arc length), Limits sizes, hole callouts and hole tables
(`drawing::Units::length`), and through them the sheet, print and every
export. A dimension's own display and alternate units: [A dimension's
value](#a-dimensions-value). Tests: the model's `length_display` unit
tests (the application's `fractionalTests` cases at 1/64, each precision,
signs, zero, the carry over an inch and a foot);
`core/model-tests/drawing/src/fractional_inches_5022_tests.rs` (the
settings saved and undone, the sheet and the PDF, DXF and DWG, a
dimension's own unit and alternate units, the scales chosen and typed).

## Centered dimension text on the grid

`edit_drawing` takes `center_dimension_text` (a boolean, false when a
drawing has none; the `drawing` query answers it): the drawing's Center
Dimension Text. It acts only while `snap_grid` is on too, on `linear`
dimensions, whatever their direction, on a view (its view's grid) or of
what is drawn on the sheet (the sheet's grid):

- the text stays in the middle between the extension lines (no
  `text_offset`);

- the middle of the dimension line goes to where the way it moves out
  along (square to the dimension, through the middle of its picks) crosses
  the grid's line nearest the click or the drop: a horizontal dimension's
  line lies on a grid row, a vertical one's on a column, a slanted one's
  middle on a row when it runs nearer horizontal, else on a column.
  Dimensions over the same middle, one outside the other, are then evenly
  spaced. Along its line the middle is the picks' own, so that it is a grid
  point only where that way passes through one.

```json
{"cmd": "edit_drawing", "drawing": "D1", "snap_grid": true, "center_dimension_text": true}
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 3, "center_text": true}
```

Files: the drawing's `center_dimension_text`, left out when false.

### Cut sheets > Cut sheet parts

The generic drawing commands work on a cut sheet's parts as on views:
`edit_drawing_view` with `place`, `move` or `rotation` (any other field
is refused), `delete_drawing_view`, `edit_drawing` (its name),
`delete_drawing`; `add_drawing_view` is refused. `export_drawing` with
the cut sheet as `drawing` writes it as `export_cut_sheet` does, without
labels.

#### 2D drafting > Snaps and tracking > `drafting_snap`

- `sheet_snaps` (default false; the application sends it on a sheet):
  the point also snaps to what the sheet's views show of the model, as
  the sheet's Line does (`drawing_pick` with `"want": "snap"` and
  `"quadrants": true`), within the aperture: an edge's end (`endpoint`),
  a straight edge's middle (`midpoint`), a circle's or an arc's `center`
  and its `quadrant`s, whichever snaps run, while the object snaps are
  on; with an override the nearest of its kind, though a point of
  another kind is nearer. The nearer of such a point and the space's own object
  snap holds; the answer's `view` is the view it is of. Where no object
  snap holds and the drawing's Snap to Grid is on (`snap_grid`, `grid` of
  `edit_drawing`), the point lands on the sheet's grid (`guide` `grid`),
  before polar tracking and tracking; with ortho it slides along its
  axis onto the grid.
