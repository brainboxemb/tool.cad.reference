{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "set_flat_pattern",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/set_flat_pattern.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/set_flat_pattern.json)

Commands \> set\_flat\_pattern

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/set_flat_pattern.json)

## Native command JSON Schema

Creates or changes a sheet-metal body's Flat Pattern; a field left out keeps its setting (a new one needs stationary). Its reference: model\_reference \{"command": "set\_flat\_pattern"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The sheet-metal body (its uid, F2.b0) | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |
| ` cmd ` | ` "set_flat_pattern" ` | Yes |  |  |
| ` face ` | ` string \| null ` | No | A lofted flange's or contour roll's own sheet: the face picked as the Fixed Face (a face name of either body), which the blank is laid in the plane of; null clears it |  |
| ` reference_side ` | ` string ` | No | The material side the drawing looks at, from outside the sheet; the other side mirrors it | default: ` "front" `; enum: ` ["front", "back"] ` |
| ` shown ` | ` boolean ` | No | The view shows the developed solid in place of the body |  |
| ` stationary ` | ` object ` | No | The panel that stays fixed and gives the 2D frame (as the sheet query names panels) |  |
| ` x_axis ` | ` object ` | No | The 2D x axis: the fixed panel's own material x axis |  |


### Structure: ` stationary `

- ` feature ` — ` string ` (required in this object): The sheet feature (F3)
- ` slot ` — ` integer ` (required in this object): The panel's number in it; minimum: ` 0 `

### Structure: ` x_axis `

- ` type ` — ` "panel_x" ` (required in this object)

### Upstream examples (not replay-verified)

```json
[
  {
    "body": "F3.b0",
    "cmd": "set_flat_pattern",
    "reference_side": "front",
    "stationary": {
      "feature": "F3",
      "slot": 0
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Creates or changes a sheet-metal body's Flat Pattern; a field left out keeps its setting (a new one needs stationary). Its reference: model_reference {\"command\": \"set_flat_pattern\"}.",
  "examples": [
    {
      "body": "F3.b0",
      "cmd": "set_flat_pattern",
      "reference_side": "front",
      "stationary": {
        "feature": "F3",
        "slot": 0
      }
    }
  ],
  "properties": {
    "body": {
      "description": "The sheet-metal body (its uid, F2.b0)",
      "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "cmd": {
      "const": "set_flat_pattern"
    },
    "face": {
      "description": "A lofted flange's or contour roll's own sheet: the face picked as the Fixed Face (a face name of either body), which the blank is laid in the plane of; null clears it",
      "type": [
        "string",
        "null"
      ]
    },
    "reference_side": {
      "default": "front",
      "description": "The material side the drawing looks at, from outside the sheet; the other side mirrors it",
      "enum": [
        "front",
        "back"
      ],
      "type": "string"
    },
    "shown": {
      "description": "The view shows the developed solid in place of the body",
      "type": "boolean"
    },
    "stationary": {
      "description": "The panel that stays fixed and gives the 2D frame (as the sheet query names panels)",
      "properties": {
        "feature": {
          "description": "The sheet feature (F3)",
          "type": "string"
        },
        "slot": {
          "description": "The panel's number in it",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "feature",
        "slot"
      ],
      "type": "object"
    },
    "x_axis": {
      "additionalProperties": false,
      "description": "The 2D x axis: the fixed panel's own material x axis",
      "properties": {
        "type": {
          "const": "panel_x"
        }
      },
      "required": [
        "type"
      ],
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "body"
  ],
  "title": "set_flat_pattern",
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

### set_flat_pattern

Creates or changes a sheet-metal body's Flat Pattern item
([Flat Pattern items](#flat-pattern-items)). An MCP model command.

```json
{"cmd": "set_flat_pattern","body":"F3.b0","stationary":{"feature":"F3","slot":0},
 "x_axis":{"type":"panel_x"},"reference_side":"front"}
{"cmd": "set_flat_pattern","body":"F3.b0","shown":true}
```

Arguments: `body` (uid or name), and any of `stationary` (the fixed panel),
`x_axis` (`{"type":"panel_x"}`), `reference_side` (`front` or `back`, Seen
From) and `shown` (show the developed solid in place of the folded body).
Omitted fields keep their previous values; a new item fixes the body's first
panel, the panel's own x axis and the front side, and is not shown. Where the
fixed panel's feature gives the sheet no panel any more, a `set_flat_pattern`
without `stationary` fixes the sheet's first panel. A call that gives
`stationary`, `x_axis` or `reference_side` (Edit Flat Pattern's OK) gives the
item the frame of the Seen From side (`seen_side`) and moves what its drawings'
Flat Pattern views keep with the blank in the same undo step; one that gives
only `shown` (Show Flat Pattern) keeps the frame and carries nothing
([Seen From and the drawing's frame](#seen-from-and-the-drawings-frame)).
On a lofted flange's or a contour roll's sheet, `face` (a face name) is the
face picked as the Fixed Face: the blank lies in the plane touching it (see
[The Flat Pattern by the picked face](#the-flat-pattern-by-the-picked-face));
a call with `stationary` and no `face` drops the face kept, one with neither
keeps it.

Setting the same values again is no undo step; each change is one undo step
(`Edit Flat Pattern`, or `Show Flat Pattern` / `Show Folded Body` for `shown`)
that recomputes nothing. Refused for a body that has no sheet state at the
marker and for a panel the sheet does not have. The refusals a person reads
name the body as the browser does, never by its uid (`the chosen fixed panel is
not a panel of Bracket`).

Code: `core/model/src/document/flat_patterns.rs` (`set_flat_pattern`),
`core/model-api/src/lib.rs` (`set_flat_pattern`).


### Feature definitions > sheet_punch

**The Flat Pattern.** The Flat Pattern keeps the blank flat and lists the
forms (the `forms` of [flat_pattern](#flat_pattern)); the DXF draws them on
the layer `FORM`, as `flat` says. A
component's form draws its `outline` as `formed` (its footprint when it has
no outline); `mark` is a cross of half its reach, at most 2.5 mm a side, as
for the built-in forms. A sheet without forms has no `FORM` layer and an
empty `forms`. A sheet shown flat (`set_flat_pattern` with `shown`) shows
its forms as each punch's `flat` says: the application draws
`flat_pattern`'s `forms` on the pattern's viewed surface (`frame`), as the
DXF's layer `FORM` does.

### Flat Pattern > Seen From and the drawing's frame

Code: `core/model/src/sheet/flat.rs` (`FlatPatternDef::seen_side`,
`FlatPatternDef::keeps_frame`, `mirrors_chart`, the frame in `evaluate`),
`core/model/src/document/flat_patterns.rs` (`set_flat_pattern`,
`flat_settings`), `core/model/src/file/v2.rs` (`FlatPatternIn`),
`core/model-api/src/drawing_annotations/flat_flip.rs`
(`FlatFlipOps::fixed_panel_moves`), `core/model-api/src/cut_sheets.rs`,
`core/model-api/src/sheet_process.rs`. Tests:
`core/model-api/src/drawing_annotations/flat_flip_views_4967_tests.rs`
(mock kernel: a Face seen from its front below and from its back above; an
item without `seen_side` keeps its frame, Show keeps it, Edit Flat Pattern
gives the frame of the side and carries a drawn line and a detail mirrored,
undo and redo; turned to its back it keeps its picture; projected and section
views of a Flat Pattern view refused), `sheet_flat_tests`,
`flat_pattern_view_tests`, `flat_pattern_flip_4696_tests`, and
`cli.drawing_flat_pattern_fixed_panel` (OCCT: an L with a Face and a Flange,
each panel fixed, from each side: the frame on the named surface, its normal
away from the material, the Face's chart the same way round in both blanks;
the Flat Pattern view's detail, circle and line following the Flange fixed, a
half turn).

### Sheet process profiles > The Flat Pattern by the picked face

Code: `core/model/src/sheet/flat.rs` (`FlatPatternDef::face`,
`picked_point`), `core/model/src/sheet/folded/lofted.rs` (`facet_frame`,
`with_flanges`), `core/model/src/sheet/folded/curved.rs` (`developed`),
`core/model/src/document/flat_patterns.rs` (`set_flat_pattern`). Tests:
`cli.sheet_lofted_flange_across_bends` (a press brake lofted flange's Flat
Pattern by its second facet: the blank's normal and area worked out apart
from the model), `cli.sheet_contour_roll_across_bends` (a U section rolled
about an axis, picked on a flat region) and the UI design
`tools/ui-scripts/sheet-lofted-flange-cut.mitcad-ui` (the pick kept in
`face`).

### Flat Pattern views > What a view keeps follows its blank

**The other side.** A Flat Pattern view turns to the other side of its
blank when its Flip changes (`edit_drawing_view` `flipped`) and when the
Seen From of the body it shows changes (`set_flat_pattern`
`reference_side`). It then looks along the reversed eye with its x axis
reversed, and every point of the blank lies at its mirror image in the
view's coordinates (about the view's origin, which stays at the view's
place). What the view keeps in its coordinates follows, so that it stays
on the same features:

- each detail view of it keeps enlarging what it enlarged: its circle's
  centre (in the view's coordinates) is mirrored; the detail's own place
  on the sheet stays;

- its breaks (and its details') take out the mirrored band;

- each annotation of the view and of its details keeps its picks (model
  topology of the developed blank and bend lines, found again on the
  other side with the same names and values) and its places are
  mirrored: where a leader's pick was clicked (`at`); a note's, a datum
  label's, a feature control frame's, a surface finish symbol's, a
  balloon's, a weld symbol's, an edge break symbol's and a hole callout's
  text (or circle, or reference line) moves to the mirrored place by its
  arrow; a dimension's line and text go to the mirrored places on the
  features (its text on the same side of its line), a horizontal or
  vertical dimension measuring along the mirrored direction (an ordinate
  with `turn` 180, so that it gives the same value); a surface finish
  symbol's rotation is mirrored and it stands on the other side of its
  pick's own direction; a center mark's ends moved by hand swap left and
  right. A dimension's line or text at its default place stays at its
  default place; tables stay where they are on the sheet;

- what is drawn in the view and in the views from it, and their local
  sections, are mirrored with the projection: a line's ends and a hatch's
  place are mirrored; an arc lies about its mirrored centre and runs
  counter-clockwise from where its end went to where its start went (its
  references of the centre, the start and the end with them); a text's
  letters still read from left to right: its letters' box lies about the
  mirrored middle of its box (its first line starting where that puts
  it); a local section's corners and sides are mirrored, each side still
  starting where the one before it ends, a sketched one staying linked to
  the lines and arcs it runs along; its depth stays: it cuts as deep from
  the side the view looks from.

The mirror is worked out from the view's axes before and after, as it is
drawn, so it holds for a view turned on the sheet too (a view with breaks
turns by quarter turns only). A Flip edit is one undo step. A Seen From
change turns every Flat Pattern view of the body in every drawing,
flipped or not, carrying their details and annotations, and the change
and the drawings are one undo step (`Edit Flat Pattern`); a drawing the
design cannot change (a linked component's) keeps its places. A
`set_flat_pattern` that keeps the side and the fixed panel (Show Flat
Pattern) carries nothing.

**Another fixed panel.** Another fixed panel (`set_flat_pattern`
`stationary`; the x axis setting has one value, `panel_x`, so it never
changes) lays the blank elsewhere: the new fixed panel stays where it is
and the rest of the blank, the old fixed panel too, unfolds from it. In a
Flat Pattern view the blank turns in the view's plane and moves. How it
moves is worked out from where the new fixed panel lies in the view
before and after (its chart's place in each Flat Pattern, on the side the
view shows). Each Flat Pattern view of the body in every drawing and its
detail views carry along what they keep in their coordinates: their
details' circles; their breaks (a quarter turn makes a band across x one
across y; a view with breaks whose blank would turn by another angle
refuses the change in words: Remove Breaks first); their annotations
(turned as a view turned in its own plane turns them, then moved: where
a leader's pick was clicked); what is drawn in them (lines, arcs, texts
by their letters' box, hatches) and their local sections. The view's
stored direction becomes the one it is drawn along. The change and the
drawings are one undo step (`Edit Flat Pattern`); with a Seen From change
in the same command the views turn to the other side first and then
follow the move. With a frame that looks from the Seen From side, both
panels of an L are seen from that side and the Flange fixed turns the
blank a half turn
([A Flat Pattern seen from the side Seen From names](sheet-metal.md)).

Code: `core/model-api/src/drawing_annotations/flat_flip.rs`
(`FlatFlipOps::follow_flat_flip`, `seen_from_turns`, `drawn_carried`,
`text_carried`, `FlatFlipOps::fixed_panel_moves`, `blank_moved`,
`follow_blank`), `core/model-drawing/src/annotate.rs`
(`mirrored_with_view`), `SketchItem::mirrored`
(`core/model/src/drawing/annotate_def.rs`), `LocalSection::mirrored`
(`core/model/src/drawing/def.rs`), `BoundarySide::mirrored`
(`core/model-base/src/drawing_view.rs`), `Document::flat_pattern_with`
(public, `core/model/src/document/flat_patterns.rs`),
`core/model-api/src/drawings.rs` (`edit_view_command`),
`core/model-api/src/lib.rs` (`set_flat_pattern`). Tests:
`core/model-drawing/src/annotate_mirror_4781_tests.rs` (a note, a
horizontal and a vertical dimension, a dimension at its default place,
an ordinate's value, a finish symbol, a center mark's ends, a broken
note), `core/model-tests/drawing-views/src/flat_pattern_flip_follow_4781_tests.rs`
(mock kernel: a detail circle with Flip on and off, undo and redo; the
Seen From changed with a plain and a flipped view in one undo step),
`tools/cli/tests/drawing_flat_pattern_flip_follow.json`
(`cli.drawing_flat_pattern_flip_follow`, OCCT: a dimension, a note and a
diameter on the developed blank's edges and hole keep their picks and
values, their places mirrored, and a detail circle, through Flip on,
undo, redo, Flip off and a Seen From change and its undo),
`core/model-tests/drawing-views/src/flat_pattern_flip_drawn_4827_tests.rs`
(mock kernel: a line, a quarter arc, a text, a hatch, a straight local
section and a sketched one through Flip on, undo, redo and Flip off, and
through a Seen From change in one undo step),
`core/model-api/src/drawing_annotations/flat_flip_move_4827_tests.rs`
(the blank's quarter turn and move worked out from the fixed panel's
place before and after; a line, an arc, a text, a local section, a
detail circle and the view's direction carried with it; a break across
the other axis after a quarter turn, refused after a turn of 30 degrees;
the real kernel's L laid mirrored worked out as a mirror and a move, and
a line, an arc, a text, a local section, a break, a detail circle and the
view's direction carried with a mirror) and
`tools/cli/drawing-flat-pattern-fixed-panel-test.py`
(`cli.drawing_flat_pattern_fixed_panel`, OCCT: an L's Flange panel made
the fixed one, which lays the blank mirrored; a detail circle and a drawn
circle stay about the hole and a drawn line on the blank's edge, through
undo and redo).
