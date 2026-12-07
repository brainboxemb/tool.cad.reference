{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "set_flat_pattern",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/set_flat_pattern.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/set_flat_pattern.json)

Sheet Unfold, Refold and Flat Pattern \> Flat Pattern

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/set_flat_pattern.json)

## Native command JSON Schema

Creates or changes a sheet-metal body's Flat Pattern; a field left out keeps its setting (a new one needs stationary). Its reference: model\_reference \{"command": "set\_flat\_pattern"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The sheet-metal body (its uid, F2.b0) | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |
| ` cmd ` | ` "set_flat_pattern" ` | Yes |  |  |
| ` reference_side ` | ` string ` | No | The material side the drawing looks at; back mirrors it | default: ` "front" `; enum: ` ["front", "back"] ` |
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
    "reference_side": {
      "default": "front",
      "description": "The material side the drawing looks at; back mirrors it",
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

### Flat Pattern

A Flat Pattern is a derived document item, one per sheet-metal body, saved in
the design file (`flat_patterns`). It is not a timeline feature and never a
body: body lists, occurrences and physical properties do not see it, and all
occurrences of a component share it. It is evaluated on demand at the timeline
marker from the body's current sheet state, so edits made after it was set are
included.

```json
{"cmd":"set_flat_pattern","body":"F3.b0","stationary":{"feature":"F3","slot":0},
 "x_axis":{"type":"panel_x"},"reference_side":"front"}
{"cmd":"remove_flat_pattern","body":"F3.b0"}
```

`set_flat_pattern` creates or changes the item; omitted fields keep their
previous values, and a new item fixes the body's first panel, the panel's own x
axis and the front side. It fails for a body that has no sheet state at the
marker or a panel the sheet does not have. Where the fixed panel's feature
gives the sheet no panel any more (the sheet made again, such as by Convert
to Sheet Metal on the body an import's fallback stored, mitcad#3407), the
item develops from the sheet's first panel, and `set_flat_pattern` without a
`stationary` fixes that one. Setting the same values again is no
undo step; each change and `remove_flat_pattern` is one undo step that
recomputes nothing.

Paste New and inserting a copy of a design (mitcad#125) copy the items of the
copied bodies, split pieces `F<cut>.b<k>` included, with their settings and the
fixed panel's feature mapped to its copy; each copy has its own item. A
component copied as bodies (made from bodies, or linked) has no sheet state
and no item.

```json
{"query":"flat_pattern","body":"F3.b0"}
```

Every bend is developed while the fixed panel stays where it is. The drawing
is in the fixed panel's material coordinates (its chart), so it does not move
with the body and does not depend on which bends the timeline has opened.
`reference_side: "back"` views the back surface: the drawing is mirrored
(`x -> -x`). A valid answer has `status: "valid"`, the source `sheet_version`,
`stationary`, `x_axis`, `reference_side`, `thickness`, the 3D `frame` of the
drawing on the viewed surface in the body's coordinates (`origin`, `x_axis`,
`y_axis`, `normal`), `regions` (the union of all developed charts: one closed
material region, exterior loop first, then holes, as exact bounded curves),
the developed `area`, the developed solid's `volume`, 2D `bounds`, `domains`
(`domain` and `to_flat`, each chart's isometry into the drawing) and `bends`.
Each bend has `bend`, signed `angle`, `radius`, `k_factor`, `allowance`,
`direction` (`up` when its inside is on the viewed side, otherwise `down`),
`centerlines` at `u = BA/2` and `tangents` at `u = 0` and `u = BA`, each line
clipped to the bend's remaining material. A sheet without a body or sheet state
at the marker gives `status: "unavailable"`; an invalid sheet, a stale or
inconsistent development, a self-overlap or a developed solid that does not
build gives `invalid`; a later failure that blocks the sheet gives `blocked`.
They return `diagnostics` and no `regions`, so nothing can be exported from
them. For an invalid or blocked sheet the one diagnostic says why in words,
as a sheet feature on that sheet does (mitcad#1636): the feature that took
the sheet meaning away by its name, its reason and what can be done
(mitcad#3407): a change that only removed material points to Sheet Cut
(`this body is no longer sheet metal: Extrude2 changed it in a way its sheet
metal cannot hold (the cut keeps the cutter's walls, …); to cut across
bends, use Sheet Cut instead`; so does a change without a sheet-metal form,
such as a Scale), one that added material to the sheet's features that add
it (`… (it adds material where it crosses a bend); to add material to sheet
metal, use Face, Flange or Extend instead`), and an import's fallback, the
body its file stores in place of an item the import could not rebuild (a
base feature that replaces the body), says so, why that body is no sheet in
words and that the feature's import note gives the import's reason (`this
body is no longer sheet metal: the import could not rebuild Flange5 and took
the body the file stores for it, which its sheet metal cannot hold (the
file's body adds material outside the sheet's flat faces); the feature's
import note says why it was not rebuilt; to unfold the finished part,
convert it with Convert to Sheet Metal`; where the feature carries the
import's note, the Flat Pattern names the import's reason from it instead,
mitcad#3560: `… could not rebuild Flange4 (sheet walls Flange4 (bend) and
Flange4 (bend 4) pass through each other) and took …`); or the feature that failed on a blocked
sheet (`this body's sheet metal is blocked: Move1 failed on it`), without
internal ids; the browser's Flat Pattern row shows it. The sheet's stored
diagnostics with the features' ids are its `causes` (`feature`, `message`),
for agents. Every other diagnostic is in words too (mitcad#1639): the body
is "this body", the walls a failed development names are named by their
features as the timeline names them (`SheetFlange3`, `SheetFlange3 (wall
2)`, `SheetFlange1 (bend)`), the feature of an overlay by its name; the
same diagnostics with the ids (`body F3.b0 has no Flat Pattern`, `panel F6
slot 0 does not develop flat: …`) are its `details`, given only where they
differ. Omitting `body` lists every item. Repeated queries reuse the evaluation
while the sheet state, rules, settings and algorithm are unchanged.

```json
{"query":"flat_point","body":"F3.b0","flat":[2.8,10]}
{"query":"flat_point","body":"F3.b0","model":[3.5,10,-0.5]}
```

`flat_point` maps a drawing position to the body (`model`, on the front
surface), or a point of the body (inside its material) to the drawing (`flat`),
both with the `domain`, its `chart` coordinates and the material `depth` from
the front surface. A point outside the material fails. Both queries are
available through MCP's read-only query interface. The DXF export and what
the command UI asks follow (mitcad#210).


## Contour Roll

The Flat Pattern (`set_flat_pattern`, `flat_pattern`,
`export_flat_pattern_dxf`) is the blank, each arc a bend line across it
(`bends`: its inside radius, its angle, positive when its inside is the
back, the allowance its developed width, its centre line and tangent
lines from the roll's start to its end). Other sheet metal features, and
the sheet's re-derivation after an ordinary feature changes the body,
refuse it in words (`a contour roll's sheet is changed by editing the
contour roll: other features do not take it as sheet metal yet`).

## Punch: forms of components and vertices as points

**The Flat Pattern on screen.** A sheet shown flat (`set_flat_pattern`
with `shown`) shows its forms as each punch's `flat` says: the
application draws `flat_pattern`'s `forms` on the pattern's viewed
surface (`frame`), as the DXF's layer `FORM` does.

### Sheet-metal command UI and Flat Pattern DXF > Showing the Flat Pattern

`set_flat_pattern` takes `shown` (default: as before, false for a new item):
the application then shows the developed solid in place of the folded body. It
is a display choice saved with the item (`flat_patterns[].shown`): an undo step
labelled `Show Flat Pattern` or `Show Folded Body` that evaluates nothing
again (it is not part of the evaluation's fingerprint). The solid comes from
`analysis_shape` `{"shape":"flat_pattern","body":"F3.b0"}`, in the body's
coordinates (the fixed panel where it is folded); null for a pattern that is
not valid.

### Sheet-metal command UI and Flat Pattern DXF > DXF export

Writes the body's (uid or name) Flat Pattern to a `.dxf` file: the item's
settings, or those a new item would get when the body has none (its lowest
panel, the panel's x axis, the front); `reference_side` views the other side
for this file only. Only a valid pattern is written; an invalid, blocked or
unavailable one fails with its reasons and writes nothing. The refusal a
person reads names the body as the browser does, or says "this body" or
"this sheet" when it has no name at the marker, never by its uid
(mitcad#1639, the rule of mitcad#1327): `the Flat Pattern of Bracket is
invalid: this body is no longer sheet metal: Scale1 changed it …`; its
detail for agents (the text after the error's `[placed: …]` line) has the
body's uid, the reasons with their ids and each cause as `[F5: …]`. The
Flat Pattern's own refusals (`set_flat_pattern`, `remove_flat_pattern`) do
the same (`Bracket has no Flat Pattern`, `the chosen fixed panel is not a
panel of Bracket`). The drawing is made
from the evaluated outline and bend lines, never from the solid: each cut
contour once (no front/back duplicates), with consecutive pieces of one line or
circle that chart seams split joined again (a straight edge across a bend is
one `LINE`, a hole one `CIRCLE`); exact arcs, ellipses and splines are kept.

With `folds` (mitcad#2442), a pattern laid flat by triangulation also has
the lines its triangles fold along on `BEND_UP` and `BEND_DOWN`
([Approximate development by
triangulation](#approximate-development-by-triangulation-mitcad2442)).
All four (five) layers are declared even when empty. Coordinates are the
pattern's frame (the fixed panel's material axes on the viewed side; `back`
mirrors `x`), so the drawing stays put when the body is edited, and are
written in `units` (the design's length unit when left out, mitcad#1408;
`mm`, `cm`, `m`, `in`, `ft` and the other units `set_units` reads; `unit` is
its older name) with `$INSUNITS` and `$MEASUREMENT` set
([DXF units](commands.md#the-length-unit-of-dxf-exports-mitcad1408)).
`version` is `r2000` (default) or `r12`. The answer has `path`, `body`, `unit`
and `units` (both the unit written), `stationary`, `reference_side`, `entities`, `layers` (`name`, `entities`),
`bends` (`up`, `down`) and `bounds` (in the unit). `mitcad-cli export-flat`
runs it; MCP's `model_export` takes `format: "dxf"` with `flat_pattern` (the
body) instead of `sketch`. The `sheet_reference`, `sheet_seam` and
`sheet_bodies` queries are MCP read-only queries, and the sheet feature types
and `set_flat_pattern`/`remove_flat_pattern` are MCP model commands.
