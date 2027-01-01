{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "property_sets",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/property_sets.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/property_sets.json)

Properties

## Upstream example (not replay-verified)

```json
{
  "body": "F2.b0",
  "computed": true,
  "query": "property_sets"
}
```

## Native reference text

Properties

| Query | Fields | Result |
|---|---|---|
| `property_sets` | `body`, `occurrence`, `component` (at least one; the component follows from the occurrence or the body), `computed` (also the computed values) | `levels`, the given ones most specific first: `level` (`body`, `occurrence`, `component`), `owner`, `name`, an occurrence's `component`, `sets`: `name`, `properties`: `set`, `key`, `type`, `base`, `value` (as stored), `text` (in the shown unit, `1.2 m`, written as [Property value formats](#property-value-formats) say; a value that refers to other values filled in, with `written`, the value as stored, and `missing` and `warning` where it names something that is not there), `edit_text` (where `text` is rounded or grouped), `unit`, `source`, `read_only` (computed), `inherited`, `overrides`, `edited`, `source_value` (the source's value as text, where it differs), `choices` (an own type's values as text), `standing` (true on a component's empty `Identity/Part number` and `Identity/Description` rows: listed while the component stores no property of that key in any set, never stored, not on the root, an occurrence or a body) |

### Properties > Values that refer to other values

- **Stored as written** (`set_property`'s `value`), filled in wherever it
  is read: the `property_sets` answer's `text` (its `written` the value as
  stored), `property_search` (compared as filled in), the `parts_list`
  query's property columns (and so the Build tab's Bill of Materials with
  its CSV and PDF), a drawing's parts list columns and its `part_number`
  and `description` cells, title block fields (`{Weight}`), and a parts
  list row's `part_number` when the Part number refers.

### Properties > Property value formats

**Where.** The own decimals and the separator apply wherever a stored or
computed property value is filled in: the `property_sets` query's `text`
(Property Sets; a mass, area or volume there takes the design's decimals
too), `{Key}` references in other values, `property_search`'s `text`,
the `parts_list` query's `properties` (the Build tab's bill of materials,
its CSV and PDF), a drawing's parts list columns, title block fields and
the title block's mass; the separator also the parameters in drawings'
notes and texts. One function writes them all:
`DocState::value_text` in `core/model/src/document/physical_decimals.rs`,
so the design's decimals of physical quantities reach the same places.

**Edited and exported ungrouped.** A `property_sets` entry whose `text`
is rounded or grouped has `edit_text`: the value as `format_value` writes
it (`1234.5 kg`), what Property Sets edits. While the separator is on,
each `parts_list` row with `properties` has `properties_plain`: the same
texts never grouped, which the bill of materials' CSV writes so that a
spreadsheet reads them as numbers. Typed values are read with a decimal
comma or point and no group marks.

### Properties > Design properties

| Command | Fields | Result |
|---|---|---|
| `set_design_summary` | `title`, `subject`, `author`, `keywords`, `comments` (each optional: a field left out keeps its value; an empty or blank text removes the property), `component_name` (optional: the root component's name, as `rename_component` gives it, also in place of a formula; empty: the default again) | `changed` (how many changed), `summary` and `component_name` as the query's. A component name another component has refuses the whole command. One undo step, `Design Properties`; none when nothing changes. A user's text over an imported one keeps the import's value beside it (`edited` in `property_sets`) |

### Physical Properties > Volume, Area and Mass of a component

What reads them: the `property_sets` answer with `computed` (the
component's level, and an occurrence's inherited from it), references in
property values (`{Mass}`, `{Volume}`, `{Area}` on the component and its
occurrences, filled in without a warning), the `parts_list` query's
property columns (`Mass`, `Area`; one piece of the row), a drawing's parts
list columns, and a title block field that names the property (`{Mass}`,
`{Area}`, `{Volume}`, or a property that refers to one). The title
block's `{mass}` key is a stored `Mass` of the drawing's component, else
the mass of the bodies its views show.

## Bills of Materials

**Editing a row's owner.** Each `parts_list` row (every view) of one owner
has `owner`: its component's id (`C3`, shared by its occurrences) or, for
a body listed on its own, the body's (`F7.b0`); and `edit`:
`part_number`, `supplier` and, in `properties`, each column's key, each
the `{set, key}` to `set_property` with that owner (the set the owner
stores it in, its own sets first; else the set `Set/Key` names; else the
set the design keeps that key in; else `Identity`), or null for a value
worked out or a library's alone (`Computed`, `Library`, `Mass`,
`Designation`, `Version`…), which stays read-only. A row combining several
owners (Group identical parts, or equal library parts: [The parts
list](linked-designs.md#the-parts-list)) has `owners`, their count, and no
`edit`.
A component's own `Supplier` comes before its library's, which
`Library/Supplier` and `supplier_parts` keep. A body listed on its own has
its own `part_number`, `supplier` and property columns, a standing
`Identity/Part number` in `property_sets`, and a drawing's parts list's
body row reads them. The project's part numbering is in [Part
numbering](documents.md#part-numbering) (`bom_cell_target` in
`document/properties.rs`).
**Flat Pattern parts on cut sheets.** `add_cut_sheet_parts` with `"flat": true`
put the bodies' Flat Patterns on a cut sheet: [Flat Pattern parts, marks and
tears](manufacturing.md#flat-pattern-parts-marks-and-tears).

### Print profiles > The Print property sets

**Inheritance.** A body prints with the values of the root, then of the
components down the occurrence path that places it (each occurrence
after its component), then its own: the nearest wins. On a level a value
set there comes before the values of the profile chosen there, so that a
component that chooses a profile prints with that profile whatever the
root set, unless it sets a value itself. A [print plate](#print-plates)
is a level between the design's own values and the components'. The
filament is the body's material's ([Materials](app-and-agents.md#materials)):
its filament values (with the [variant](#a-filaments-variants)
its printer picks), its density as `filament_density` and the colour of
the [appearance](#a-filaments-colour-is-its-appearance) it prints with as
`filament_colour`; its own slicer keys follow those of the levels and
profiles. Without a path a body inherits from its own component and the
root. `property_sets` gives an occurrence only its component's values as
inherited.

### BUILD: profile assemblies > Sources

A row's `part_number` is the component's own stored `Part
number` (of any set, `Identity/Part number` as Property Sets' standing
row stores it) first; without one, its BUILD or options entry's, then
its library's. An empty number counts as none at every step. The drawing
Bill of Materials table, the Build tab's Bill of Materials window and
`bom_rows`' grouping read this row. The read-only `Library/Part number`
of `property_sets` keeps the entry's own number (none when that is
empty), also when the component's own wins here.
