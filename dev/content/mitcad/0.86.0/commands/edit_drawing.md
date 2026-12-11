{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "edit_drawing",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/edit_drawing.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/edit_drawing.json)

Drawings in the design

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/edit_drawing.json)

## Native command JSON Schema

Renames a drawing and sets the defaults of its dimensions and annotations. Result: drawing. Its reference: model\_reference \{"command": "edit\_drawing"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_drawing" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` center_pattern ` | ` string \| null ` | No | The pattern of its center marks and centerlines added by hand without their own; null: long dash dotted (a small circle's cross continuous) | enum: ` ["continuous", "dashed", "chain", "phantom", null] ` |
| ` center_reach ` | ` number \| null ` | No | How much further every end of its center marks and centerlines added by hand reaches, paper mm, -100 to 100, added to each one's own; null: 0; null sets it back to its default |  |
| ` decimal_separator ` | ` string ` | No | Decimal Separator: the numbers the drawing writes (dimensions, tolerances, computed table cells, filled values) with a point (12.5) or a comma (12,5) | enum: ` ["point", "comma"] ` |
| ` decimals ` | ` integer \| null ` | No | The decimals of its dimensions and annotations without their own; null sets it back to its default |  |
| ` drag_box ` | ` boolean ` | No | Show Dimension Drag Box: a dimension dragged in the app shows its whole box as well as itself |  |
| ` letter_gap ` | ` number \| null ` | No | How far its sections' letters stand behind their arrows on the cutting line, paper mm, 0 to 100; null: 1.5; null sets it back to its default |  |
| ` name ` | ` string ` | No | Its new name |  |
| ` sections_along_line ` | ` boolean ` | No | New section views cut only along their line (bounded) unless the command says otherwise |  |
| ` standard ` | ` string ` | No | The dimensioning standard: iso (ISO 129-1, values along their dimension lines) or asme (ASME Y14.5, values horizontal in a break of the line; inch values without a leading zero or the unit); every dimension of the drawing follows | enum: ` ["iso", "asme"] ` |
| ` text_height ` | ` number \| null ` | No | The letters' height of its annotations without their own, mm; null sets it back to its default |  |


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
    "drag_box": {
      "description": "Show Dimension Drag Box: a dimension dragged in the app shows its whole box as well as itself",
      "type": "boolean"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "letter_gap": {
      "description": "How far its sections' letters stand behind their arrows on the cutting line, paper mm, 0 to 100; null: 1.5; null sets it back to its default",
      "type": [
        "number",
        "null"
      ]
    },
    "name": {
      "description": "Its new name",
      "type": "string"
    },
    "sections_along_line": {
      "description": "New section views cut only along their line (bounded) unless the command says otherwise",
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
| `edit_drawing` | `drawing`, `name` | undo step `Rename Drawing1` |

## Weld symbols on drawing views

Weld symbols (mitcad#2350): a drawing annotation of the type `weld` on a
view, drawn by the drawing's standard (`edit_drawing`'s `standard`, a
template's default): **ISO 2553** under `iso`, **AWS A2.4** under `asme`.
For a drawing of a BUILD design, `propose_drawing_welds` proposes one for
each joint of the chosen members.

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

Code: `core/model/src/drawing/annotate_def.rs` (`CenterReach`,
`ViewAnnotation::reach`, `pattern`, `with_drawing_defaults`),
`core/model/src/drawing/def.rs` (`DrawingDefaults`,
`DrawingView::letter_offsets`), `core/model-drawing/src/annotate.rs`
(`center_mark_reaching`, `centerline_reaching`, `slot_arc_ends`,
`centerline_ends_reaching`), `core/model-drawing/src/compose.rs`
(`section_letters`, `SectionMark::letter_offsets`),
`core/model-api/src/drawing_annotations.rs` (`ReachEdit`,
`resolve_drawn`), `core/model-api/src/drawings.rs` (`edit_drawing`,
`edit_drawing_view`), `core/model-api/src/drawing_spacing.rs`. Tests:
`core/model-drawing/src/center_reach_tests.rs`,
`core/model-tests/drawing/src/center_reach_tests.rs` (mock kernel: one
end alone and linked, a cross's arms, refusals, pattern and color, undo,
redo, save and reopen, the SVG, a dimension and a click on the edited
lines, the drawing's settings),
`core/model-tests/drawing-views/src/section_letter_tests.rs` (each letter
alone, reset, the parent moved, flipped, saved and reopened, the letters'
gap, a half section's mark, new sections along their line). The panel:
[app/COMMANDS.md](../../../app/COMMANDS.md#drawing-center-line-ends-section-letters-and-drawing-settings-mitcad3466).

## Edge break symbols on drawing views

Edge break symbols (ISO 13715, mitcad#3793): a drawing annotation of the
type `edge_break` on a view, the requirement on an edge of undefined
shape (an external edge's burr or deburring, an internal corner's
rounding or relief) without a fillet or a chamfer in the design. It is
drawn by ISO 13715 whatever the drawing's standard (`edit_drawing`'s
`standard`): choosing the type puts that notation on the sheet.

## A drawing's Decimal Separator

`edit_drawing` takes `decimal_separator`, `point` or `comma` (Drawing
settings › Decimal Separator): the numbers the drawing writes, with a
decimal point (`12.5`) or a decimal comma (`12,5`). It is one of the
drawing's defaults (`DrawingDefaults::decimal_separator`), saved with the
drawing as `"decimal_separator": "comma"` and left out at `point`, so a
drawing saved before reads with a point; one undo step (`Edit <drawing>`).
Another value is refused. The `drawing` query answers it as
`decimal_separator` (`point` when the drawing has none).

```json
{"cmd": "edit_drawing", "drawing": "D1", "decimal_separator": "comma"}
```

With `comma`, every number the drawing writes itself takes a comma, on the
sheet (`drawing` query: the groups' texts, the annotations' `label`, the
`title_fields`), in print and in `export_drawing` (PDF, SVG, DXF, DWG):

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

## Cut sheets

The generic drawing commands work on a cut sheet's parts as on views:
`edit_drawing_view` with `place`, `move` or `rotation` (any other field
is refused), `delete_drawing_view`, `edit_drawing` (its name),
`delete_drawing`; `add_drawing_view` is refused. `export_drawing` with
the cut sheet as `drawing` writes it as `export_cut_sheet` does, without
labels.

## Drawings: the dimensioning standard

- **Commands.** `add_drawing` takes `standard` (`iso`, `asme`); left out,
  the template's (`template`), else `iso`. `edit_drawing` takes `standard`
  (undo step `Edit Drawing1`): every dimension of the drawing follows. The
  `drawing` query gives `standard`. File: the drawing's
  `defaults.standard`, left out for `iso`, so drawings and files of before
  open as ISO and are written as they were.
