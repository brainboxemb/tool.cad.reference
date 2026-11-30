{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "add_standard_box",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/add_standard_box.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/add_standard_box.json)

Sheet process profiles \> Standard boxes

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/add_standard_box.json)

## Native command JSON Schema

Makes a board box of a standard style from its options: board rules, its blank and creases as sketches, a Face and a Fold at every crease, and its Flat Pattern, in one undo step (mitcad#1939). Result: rules, outline, creases, face, body, folds, component. Its reference: model\_reference \{"command": "add\_standard\_box"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_standard_box" ` | Yes |  |  |
| ` height ` | ` number ` | Yes | Inside height, mm |  |
| ` length ` | ` number ` | Yes | Inside length, mm |  |
| ` style ` | ` string ` | Yes | fefco\_0201 (a slotted box) or ecma\_a20 (a reverse tuck end carton) | enum: ` ["fefco_0201", "ecma_a20"] ` |
| ` width ` | ` number ` | Yes | Inside width, mm |  |
| ` board ` | ` string ` | No | A board of the board profile (the sheet\_process query's boards): its thickness, flute and crease deduction |  |
| ` component ` | ` boolean ` | No | In a new component of its own, activated: a part to save into a library | default: ` false ` |
| ` deduction ` | ` number ` | No | The measured deduction of a 90 degree crease, mm |  |
| ` flute ` | ` string ` | No | The board's flute |  |
| ` folded ` | ` boolean ` | No | Folded; false: the flat blank with its creases | default: ` true ` |
| ` glue_flap ` | ` number ` | No | The glue flap's width, mm; 30 when left out |  |
| ` radius ` | ` number ` | No | The creases' inside radius, mm; an eighth of the thickness when left out |  |
| ` thickness ` | ` number ` | No | The board's thickness, mm (needed without a board) |  |
| ` tuck ` | ` number ` | No | A tuck end's tuck depth, mm |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "board": "c_flute",
    "cmd": "add_standard_box",
    "height": 150,
    "length": 300,
    "style": "fefco_0201",
    "width": 200
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes a board box of a standard style from its options: board rules, its blank and creases as sketches, a Face and a Fold at every crease, and its Flat Pattern, in one undo step (mitcad#1939). Result: rules, outline, creases, face, body, folds, component. Its reference: model_reference {\"command\": \"add_standard_box\"}.",
  "examples": [
    {
      "board": "c_flute",
      "cmd": "add_standard_box",
      "height": 150,
      "length": 300,
      "style": "fefco_0201",
      "width": 200
    }
  ],
  "properties": {
    "board": {
      "description": "A board of the board profile (the sheet_process query's boards): its thickness, flute and crease deduction",
      "type": "string"
    },
    "cmd": {
      "const": "add_standard_box"
    },
    "component": {
      "default": false,
      "description": "In a new component of its own, activated: a part to save into a library",
      "type": "boolean"
    },
    "deduction": {
      "description": "The measured deduction of a 90 degree crease, mm",
      "type": "number"
    },
    "flute": {
      "description": "The board's flute",
      "type": "string"
    },
    "folded": {
      "default": true,
      "description": "Folded; false: the flat blank with its creases",
      "type": "boolean"
    },
    "glue_flap": {
      "description": "The glue flap's width, mm; 30 when left out",
      "type": "number"
    },
    "height": {
      "description": "Inside height, mm",
      "type": "number"
    },
    "length": {
      "description": "Inside length, mm",
      "type": "number"
    },
    "radius": {
      "description": "The creases' inside radius, mm; an eighth of the thickness when left out",
      "type": "number"
    },
    "style": {
      "description": "fefco_0201 (a slotted box) or ecma_a20 (a reverse tuck end carton)",
      "enum": [
        "fefco_0201",
        "ecma_a20"
      ],
      "type": "string"
    },
    "thickness": {
      "description": "The board's thickness, mm (needed without a board)",
      "type": "number"
    },
    "tuck": {
      "description": "A tuck end's tuck depth, mm",
      "type": "number"
    },
    "width": {
      "description": "Inside width, mm",
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "style",
    "length",
    "width",
    "height"
  ],
  "title": "add_standard_box",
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

### Standard boxes

```json
{"cmd":"add_standard_box","style":"fefco_0201","length":300,"width":200,"height":150,
 "board":"c_flute"}
```

A board box of a standard style from its options (`sheet_process.rs`):
board rules (`process` `board`, a measured `bend_deduction`), the blank's
outline as a sketch, its creases as another, a Face of the blank and a
Fold at every crease, and the Flat Pattern item; one undo step "Standard
Box". The answer names the `rules`, `outline`, `creases`, `face`, `body`
and `folds`. `length`, `width` and `height` are inside sizes, mm. The board
is `board`, one of `sheet_process`'s `boards` (folding carton 0.5 mm, E, B,
C flute and BC double wall corrugated board, corrugated polypropylene 3, 4
and 5 mm), whose thickness, flute and crease deduction are taken unless
`thickness`, `flute` or `deduction` are given (the deductions are starting
values: calibrate them from a folded sample); without a board, `thickness`
is needed and the deduction defaults to the thickness. `radius` (the
creases' inside radius) defaults to an eighth of the thickness,
`glue_flap` to 30 mm, `tuck` to a third of the height, at most 20 mm.
`"folded": false` leaves the blank flat with its creases.

Styles: `fefco_0201`, the regular slotted box (four flaps at each end,
each half the width deep less the thickness); `ecma_a20`, the reverse tuck
end carton (a closing panel with its tuck at the top of one long side and
at the bottom of the other, dust flaps on the short sides: its tuck and
lock flaps). The blank (`blank`): the four side panels along x (short,
long, short, long) and the glue flap after the last; creases fold at their
middle, so two creases are a wall's straight plus one allowance apart; the
long panels' end creases lie a thickness further out than the short
panels', so their flaps fold over the short panels'; the glue flap folds
under the first panel's free edge and touches it inside; slots between
the flaps are a thickness wider than the creases' strips. The folds run:
the short panels' flaps, then the long panels' (a stack outermost first,
tucks before their closing panels), the glue flap, then the walls from the
far end, so that each crease lies on the flat remainder of the blank's
panel when it folds and no earlier bend's seam lies past a crease outside
its ends (a fold refuses that). The slots reach half a crease strip into
the band, and the walls' creases run past the blank at both ends, through
the slots, so the whole side past a wall's crease folds with it. Sheets
that lie against each other in the folded box keep a seam gap (a tenth of
the thickness, at least 0.05 mm), since a sheet body holds no two walls
touching over a face: the long panels' flaps over the short panels', the
glue flap inside the first panel, a tuck inside its wall. The first
panel's flaps keep half a slot off its free edge, the glue flap and its
crease a thickness clear of the flaps' creases, and a tuck end's dust flaps
clear of the tucks. Flaps that touch each other or a panel
(the glue flap, a tuck inside the opposite wall) build: `cli.sheet_board_box`
and `cli.sheet_board_polypropylene` fold and unfold both styles. Its options
are kept in its rules (`standard_box`: style, sizes, board and the rest but
`folded` and `component`), so the box is a part with options:

```json
{"cmd":"edit_standard_box","rules":"F1","height":200}
```

`edit_standard_box` makes the box's rules, blank outline and creases again
from its options with those given changed (null takes an option away),
one undo step "Edit Standard Box"; its Face and Folds name the same curves
and follow. Options that change the blank's shape (another style) are
refused: "these options change the shape of the box's blank: make the box
again". With `"component": true`, `add_standard_box` makes the box in a new
component of its own, activated (`FEFCO 0201 Box`, `ECMA A20 Carton`): a
part to save into a library; the answer names it as `component`.

A **Glue Flap** is a Flange whose wall is tapered, as glue flaps are:

```json
{"cmd":"add_glue_flap","taper":15,"inset":2,"def":{"type":"sheet_flange","body":"F3.b0",
 "boundary":{"panel":{"feature":"F3","slot":0},"curve":{"type":"sketch","sketch":"F2","segment":"c6[c5,c7]"}},
 "angle":1.5707963267948966,"length":{"mode":"tangent","value":30},"position":"inside"}}
```

`add_glue_flap` makes the flange's profile sketch on its wall
(`sheet_flange_profile`), turns its rectangle into a trapezoid (its root
along the edge `inset`, default 0, in from each end, its sides slanting in
by `taper` degrees, default 15, 0 to 60) and adds the flange with that
`profile`, one undo step "Glue Flap"; the answer has the flange's `uid` and
its `profile`. A taper and inset that leave no flap are refused in words.
OCCT: `cli.sheet_glue_flap`; a **reverse crease** is a fold whose inside is on the
sheet's back: its crease row is matched as `inner`/`outer` by its side, and
the die line writes it on `CREASE_REVERSE`.
