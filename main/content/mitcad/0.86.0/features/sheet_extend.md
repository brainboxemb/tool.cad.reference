{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sheet_extend",
  "type": "reference",
  "url": "/mitcad/0.86.0/features/sheet_extend.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.86.0/features/sheet_extend.json)

Extend and Joins that stay sheet

## Native reference text

## Extend and Joins that stay sheet

**Extend** (`sheet_extend`, GitHub #1057) moves a straight free edge of a
flat panel of a sheet outward in the panel's plane by `distance`, square to
the edge. The strip between the edge and its new place is the panel's own
material through the sheet's thickness: the body stays one sheet, and a
panel of the same plane the strip now meets becomes one material with it
(as material a Join adds between walls side by side, mitcad#2117).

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
  `/2` the new edge, `/3` the side at its end. A Flange, Hem or another
  Extend on the new edge names `{"type": "generated", "feature": "<Extend>",
  "slot": 2}`; the Flat Pattern develops the strip with the panel.
- Refused in words: an edge of a panel that is not flat (`only an edge of a
  flat face of the sheet can be extended`), a curved edge (`… this edge is
  curved`), the edge where a bend starts (`this edge is where a bend
  starts; only a free edge of a flat face can be extended`), and a strip
  that would overlap material of the body, its own panel's across a notch or
  a wall or bend in its way (`the extended edge would run into other
  material of the sheet; extend it by less, or pick another edge`; the strip
  alone, built as the sheet builds its panels, against the body with
  `Kernel::interferences`). A pattern or mirror of an Extend repeats its
  material change as for other sheet features.

**Extrude Joins on a sheet.** The sheet-domain adapter
([Sheet rules and base Face](commands-2.md#sheet-rules-and-base-face))
keeps a body a sheet when an Extrude's added material is sheet material: in
the plane of a flat panel, through the sheet's thickness with sides square
to it, and touching that panel's material. The reported case is one: a
sketch on the sheet's top face, a profile sharing part of an edge, extruded
by the thickness into the sheet (Flip), or drawn on the sheet's other
surface and extruded the default way into it. The added material's edges
that lie on the Extrude's profile curves keep those sketch curves'
identities, as a joined Face's do: a Flange on the far edge of the added
material names `{"type": "sketch", "sketch": "<the Extrude's sketch>",
"segment": "c3[c2,c4]"}`, which a recompute or an edit of the sketch keeps.

An Extrude Join the adapter cannot take makes the body an ordinary solid, as
before; the Extrude then has a remark (an `info` notice, listed in its
`remarks`; [Notices](commands-2.md#notices)) that the command panel shows while its
preview is open, so the user can change it before accepting it:

| The added material | Remark (after `This body stops being sheet metal: `) |
|---|---|
| outside the sheet's thickness (extruded away from the sheet) | `the added material lies outside the sheet's thickness. Extrude it the other way, into the sheet, or add it with Face or Extend.` |
| between its surfaces but thinner | `the added material does not go through the sheet's whole thickness. Extrude it by the sheet's thickness, or add it with Face or Extend.` |
| thicker than the sheet | `the added material is thicker than the sheet. Extrude it by the sheet's thickness, or add it with Face or Extend.` |
| tapered | `the added material's sides are not square to the sheet. …` |
| in no flat face's plane | `the added material does not lie in the plane of a flat face of the sheet. …` |
| in a panel's plane, touching no panel | `the added material touches no flat face of the sheet in its plane. …` |
| anything else | `the extrusion's result cannot be read as the sheet's material. …` |

The added material is measured as the Extrude's result less the body before
it (`Kernel::boolean` Cut), its faces parallel to each flat panel against
that panel's front and back surfaces (`sheet/rederive_words.rs`). The
sheet's invalid state keeps the added material's reason (the Flat Pattern's
`this body is no longer sheet metal: Extrude3 changed it … (the added
material lies outside the sheet's thickness)`), except where the adapter's
own reason is more precise (material added across a bend, mitcad#1628).

Code: `core/model/src/features/sheet_extend.rs`,
`core/model/src/sheet/folded/extend.rs`, `core/model/src/sheet/rederive.rs`
(`said_why`, `sketch_identities`, `merge_coplanar_panels`),
`core/model/src/sheet/rederive_words.rs`; the app's
`app/commands/SheetCommands.cpp` (`sheetExtendCommand`). Tests (OCCT,
`tools/cli/tests/`): `cli.sheet_extend` (an edge of a flat sheet extended,
the Flat Pattern, a flange on the new edge, the distance edited, a curved
edge refused), `cli.sheet_extend_folded` (a flange's wall extended and
flanged again, the Flat Pattern of both bends, the distance edited, the
edge where a bend starts refused), `cli.sheet_extend_overlap` (an edge of a
U that would run into its other arm refused), `cli.sheet_extrude_join` (the
reported case flanged on its sketch curve, a Join drawn on the sheet's
surface, one extruded out of the sheet with its remark); the UI's
`tools/ui-sheet-extend-test.sh`.
