{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "property_sets",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/property_sets.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/property_sets.json)

Properties

## Native reference text

Properties

| Query | Fields | Result |
|---|---|---|
| `property_sets` | `body`, `occurrence`, `component` (at least one; the component follows from the occurrence or the body), `computed` (also the computed values) | `levels`, the given ones most specific first: `level` (`body`, `occurrence`, `component`), `owner`, `name`, an occurrence's `component`, `sets`: `name`, `properties`: `set`, `key`, `type`, `base`, `value` (as stored), `text` (in the shown unit, `1.2 m`), `unit`, `source`, `read_only` (computed), `inherited`, `overrides`, `edited`, `source_value` (the source's value as text, where it differs), `choices` (an own type's values as text), `standing` (true on a component's empty `Identity/Part number` and `Identity/Description` rows: listed while the component stores no property of that key in any set, never stored, not on the root, an occurrence or a body; mitcad#2138) |

## Bill of Materials editing

A component's own `Supplier` comes before its library's, which
`Library/Supplier` and `supplier_parts` keep. A body listed on its own has
its own `part_number`, `supplier` and property columns, a standing
`Identity/Part number` in `property_sets`, and a drawing's parts list's
body row reads them. The project's part numbering (`part_numbering` of
the shared settings, `part_numbers`, `reserve_part_numbers`) is in
[commands-2.md](commands-2.md#part-numbering).

### BUILD: profile assemblies > Sources

A row's `part_number` (mitcad#2138) is the component's own stored `Part
number` (of any set, `Identity/Part number` as Property Sets' standing
row stores it) first; without one, its BUILD or options entry's, then
its library's. An empty number counts as none at every step. The drawing
Bill of Materials table, the Build tab's Bill of Materials window and
`bom_rows`' grouping read this row. The read-only `Library/Part number`
of `property_sets` keeps the entry's own number (none when that is
empty), also when the component's own wins here.

## Print profiles

**Inheritance.** A body prints with the values of the root, then of the
components down the occurrence path that places it (each occurrence
after its component), then its own: the nearest wins. On a level a value
set there comes before the values of the profile chosen there, so that a
component that chooses a profile prints with that profile whatever the
root set, unless it sets a value itself. The filament is the body's
material's ([Materials](#materials)): its filament values, its density as
`filament_density` and, when it sets no colour, its appearance's colour as
`filament_colour`; its own slicer keys follow those of the levels and
profiles. Without a path a body inherits from its own component and the
root. `property_sets` is unchanged: an occurrence shows only its
component's values as inherited.

## Design properties

| Command | Fields | Result |
|---|---|---|
| `set_design_summary` | `title`, `subject`, `author`, `keywords`, `comments` (each optional: a field left out keeps its value; an empty or blank text removes the property) | `changed` (how many changed), `summary` as below. One undo step, `Design Properties`; none when nothing changes. A user's text over an imported one keeps the import's value beside it (`edited` in `property_sets`) |
