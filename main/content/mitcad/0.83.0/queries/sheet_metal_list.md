{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "sheet_metal_list",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/sheet_metal_list.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/sheet_metal_list.json)

Bill of Materials kinds and the Sheet Metal list

## Native reference text

## Bill of Materials kinds and the Sheet Metal list

A Bill of Materials says what each component is, lists the sheet-metal
parts with their developed blanks, and puts
their Flat Patterns on a cut sheet (GitHub mitcad/Mitcad#414; code
`core/model/src/document/bom_kind.rs`, `document/properties.rs`,
`api/libraries.rs`, `api/cut_sheets.rs`,
`core/model-drawing/src/cut_sheet.rs`).

**Kind** is a computed component property (`Computed / Kind`, read-only,
never stored; [Properties](commands-2.md#properties)): the component's form and origin,
worked out from its own bodies at the timeline marker. Each body takes the
first of these that holds:

| Kind | When |
|---|---|
| `Sheet part` | the body has a valid sheet state that belongs to its current shape (as the `sheet_state` query checks it); `Sheet metal`, its name before mitcad#3338, still reads as it |
| `Build profile` | the component is a BUILD part that is a profile or cut to length |
| `Library part` | the component is a library part or a BUILD part |
| `Imported` | the body has no history: a base feature from an imported file (not the bodies of a design linked as a component) |
| `Solid` | any other body |

All bodies of one kind give the component that kind; bodies of different
kinds give `Mixed`. A component without bodies of its own (a subassembly)
is an `Assembly`; a library or BUILD part without them keeps its own kind.
`Convert to Sheet Metal` makes an imported body sheet metal, so it is then
a `Sheet part`.

Kind is usable wherever properties are: a `parts_list` query's
`properties` column (`Kind`), a drawing parts list's column (`Kind`,
sortable as any column), `property_search` (`Kind = Sheet part`).

**The `parts_list` query** gives each row its `kind` (a row of one body
of a component of several says that body's kind) and takes a filter:

| Field | |
|---|---|
| `kind` | kinds (`["Sheet part", "Imported"]`, any case; `Sheet metal` reads as `Sheet part`): only rows of these; every kind when empty or left out. A kind that is none is refused (`there is no kind Gadget; the kinds are Sheet part, ...`) |

A filtered answer adds `kinds`, the filter as read. (A component's BOM
Structure, its filter and the structured and parts-only views:
[mitcad#1985](#bom-structure-and-the-bill-of-materials-views-mitcad1985).)

**The `sheet_metal_list` query** (no fields) lists every sheet-metal body
at the marker whose component the design places (`rows`, in the order of
the bodies' ids): `body`, `name` (the body's), `component`,
`component_name`, `quantity` (how many times the design places its
component), `thickness` (mm), `material` (its material's name, or `No
material`), `width` and `height` (the developed blank's box, mm), `area`
(mm²) and `bends`, from the body's Flat Pattern with its own settings and
side, or a new pattern's settings when it has none
(`Document::developed_flat_pattern`); a body whose Flat Pattern cannot be
developed has no blank's values and says why in `problem`, in words. It
changes nothing.

**Flat Pattern parts on cut sheets.** `add_cut_sheet` and
`add_cut_sheet_parts` take `"flat": true`: each body's part is then its
Flat Pattern instead of a face's silhouette, a new kind of part (`flat` in
the file's part and in the queries): its developed blank from the body's
own Flat Pattern settings and side, its outline (each region's exterior
and holes, pieces of one line or circle joined again) as cut edges on
`CUT_OUTER` and `CUT_INNER`, and its bends' centre lines on `BEND_UP` and
`BEND_DOWN` as the Flat Pattern's DXF has them (in the SVG, layers of open
paths). A body in `bodies` may give its own `count`
(`{"body": "F6.b0", "count": 2}`). A flat part takes no `face` (refused in
`add_cut_sheet_parts` and `edit_cut_sheet_part`). Adding a body whose
pattern cannot be developed is refused with the reason; a flat part whose
body is gone or whose pattern can no longer be developed stays on the
sheet with a warning (`part 2 (Body1): ...`), as a missing part does. The
`cut_sheet` query's parts add `flat` and `bends` (their count), with
`geometry` `bend_lines` (`[{"line": [a, b], "up"}]` on the sheet);
`export_cut_sheet` answers `bends` too.

```json
[{"query": "parts_list", "properties": ["Kind"], "kind": ["Sheet part"]},
 {"query": "sheet_metal_list"},
 {"cmd": "add_cut_sheet", "flat": true,
  "bodies": [{"body": "F3.b0", "count": 1}, {"body": "F6.b0", "count": 2}]}]
```

The application's Bill of Materials window has the filter and a Sheet
Metal tab ([app/COMMANDS.md](../../../app/COMMANDS.md), *Cut List and Bill
of Materials kinds*). Tests: `core/model-tests/sheet/src/bom_kind_tests.rs`
(the kinds of sheet-metal, imported, solid, mixed and subassembly
components, as the property, the rows and a search; the BOM Structure's
default, an override, a value refused, the filters; the Sheet Metal list of a
two-part assembly, one part placed twice; a cut sheet with two flat
patterns, one seen from its back, writing their developed outlines to DXF
and SVG, a solid refused and parts whose body is gone warned of),
`core/model-tests/build-frames/src/bom_kind_tests.rs` (a BUILD profile
Normal and a library cap Purchased, the user's choice over the library's),
`tools/ui-bom-kinds-test.sh` and `app.ui-windows-bom-kinds` (the shared
`tools/ui-scripts/bom-kinds.mitcad-ui`).


## Panelize's Sheet Parts

A [Panelize](commands-2.md#panelize) with `sheet_parts: true` makes each panel a sheet
part of one panel, so that it is listed with its dimensions in the
`sheet_metal_list` query (the Bill of Materials' Sheet Parts tab), goes
onto cut sheets with `add_cut_sheet`'s `flat` and is nested like any other
sheet part. Left out it is false: a Panelize saved before (or added
without it) makes plain bodies, as it did. The Panelize panel of the app
has it on for a new Panelize.
