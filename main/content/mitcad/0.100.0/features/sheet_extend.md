{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sheet_extend",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/sheet_extend.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/sheet_extend.json)

Feature definitions \> sheet\_extend

## Native reference text

### sheet_extend

Extend moves a straight free edge of a flat panel of a sheet outward in the
panel's plane by `distance`, square to the edge. The strip between the edge
and its moved place is the panel's own material through the sheet's
thickness: the body stays one sheet, and a panel of the same plane the
strip meets becomes one material with it (as material a Join adds between
walls side by side).

```json
{"type": "sheet_extend", "body": "F3.b0",
 "boundary": {"panel": {"feature": "F3", "slot": 0},
              "curve": {"type": "sketch", "sketch": "F2", "segment": "c3[c2,c4]"}},
 "distance": 5}
```

- `boundary` names the edge as a flange's does (the `sheet_reference`
  answer of a picked wall or edge: `panel`, `curve`, and `piece` where the
  curve has several); `distance` is a value above zero (an expression or a
  parameter, editable).
- The strip's curves are generated curves of the Extend: `/0` along the
  old edge (inside the united panel), `/1` the side at the edge's start,
  `/2` the moved edge, `/3` the side at its end. A Flange, Hem or another
  Extend on the moved edge names `{"type": "generated", "feature":
  "<Extend>", "slot": 2}`; the Flat Pattern develops the strip with the
  panel.
- Refused in words: an edge of a panel that is not flat (`only an edge of a
  flat face of the sheet can be extended`), a curved edge (`… this edge is
  curved`), the edge where a bend starts (`this edge is where a bend
  starts; only a free edge of a flat face can be extended`), and a strip
  that would overlap material of the body, its own panel's across a notch
  or a wall or bend in its way (`the extended edge would run into other
  material of the sheet; extend it by less, or pick another edge`; the
  strip alone, built as the sheet builds its panels, against the body with
  `Kernel::interferences`).
- A pattern or mirror of an Extend repeats its material change as for other
  sheet features.

Code: `core/model/src/features/sheet_extend.rs`,
`core/model/src/sheet/folded/extend.rs`; the application's
`app/commands/SheetCommands.cpp` (`sheetExtendCommand`). Tests (OCCT,
`tools/cli/tests/`): `cli.sheet_extend` (an edge of a flat sheet extended,
the Flat Pattern, a flange on the moved edge, the distance edited, a curved
edge refused), `cli.sheet_extend_folded` (a flange's wall extended and
flanged again, the Flat Pattern of both bends, the distance edited, the
edge where a bend starts refused), `cli.sheet_extend_overlap` (an edge of a
U that would run into its other arm refused); the UI's
`tools/ui-sheet-extend-test.sh`.
