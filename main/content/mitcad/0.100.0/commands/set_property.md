{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_property",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_property.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_property.json)

Properties

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_property.json)

## Native command JSON Schema

Sets a typed property of a component, occurrence or body. Result: owner, set, key, type, value (as stored), edited; warnings when bodies then print 100 % infill in a pattern that does not work at it. Its reference: model\_reference \{"command": "set\_property"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_property" ` | Yes |  |  |
| ` key ` | ` string ` | Yes | The key (Mark), without / |  |
| ` owner ` | ` string ` | Yes | The owner by id or name: a component (C2, C0 the root), an occurrence (O3, Wall:2, O1/O4) or a body (F7.b0) | minLength: ` 1 ` |
| ` set ` | ` string ` | Yes | The property set (Identity); case does not matter |  |
| ` decimals ` | ` integer \| null ` | No | A number's or quantity's own decimals, over the design's wherever its value is shown; null clears them, left out keeps them. Given alone, only the decimals change | minimum: ` 0 `; maximum: ` 6 ` |
| ` library ` | ` string ` | No | The profile of Print Printer or Print Process as a library's item: copied in, or the design's copy reused | enum: ` ["base", "user", "project"] ` |
| ` project ` | ` string ` | No | The project's folder, when the design is in one |  |
| ` source ` | ` string ` | No | Where the value came from; default user (never computed) | enum: ` ["user", "rvt", "ifc", "ipt", "f3d", "library", "3mf"] ` |
| ` type ` | ` string ` | No | Its type: text, integer, number, length, area, volume, mass, angle, boolean (yes/no) or date, or an own type's name; left out: the property's, else what the value is |  |
| ` unit ` | ` string ` | No | A quantity's unit a number or bare text is in; a number's label |  |
| ` value ` | ` number \| string \| boolean ` | No | The value; optional with a type that has a default, or for an existing property: a JSON number of a quantity is canonical (mm, mm², mm³, kg, radians); text is read in the type's unit, else the design's, unless it names its own ("1.2 m", "500 g") |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_property",
    "key": "Mark",
    "owner": "C0",
    "set": "Identity",
    "value": "W-12"
  },
  {
    "cmd": "set_property",
    "key": "Width",
    "owner": "C0",
    "set": "Identity",
    "type": "length",
    "value": "1.2 m"
  },
  {
    "cmd": "set_property",
    "decimals": 1,
    "key": "Width",
    "owner": "C0",
    "set": "Identity"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets a typed property of a component, occurrence or body. Result: owner, set, key, type, value (as stored), edited; warnings when bodies then print 100 % infill in a pattern that does not work at it. Its reference: model_reference {\"command\": \"set_property\"}.",
  "examples": [
    {
      "cmd": "set_property",
      "key": "Mark",
      "owner": "C0",
      "set": "Identity",
      "value": "W-12"
    },
    {
      "cmd": "set_property",
      "key": "Width",
      "owner": "C0",
      "set": "Identity",
      "type": "length",
      "value": "1.2 m"
    },
    {
      "cmd": "set_property",
      "decimals": 1,
      "key": "Width",
      "owner": "C0",
      "set": "Identity"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_property"
    },
    "decimals": {
      "description": "A number's or quantity's own decimals, over the design's wherever its value is shown; null clears them, left out keeps them. Given alone, only the decimals change",
      "maximum": 6,
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "key": {
      "description": "The key (Mark), without /",
      "type": "string"
    },
    "library": {
      "description": "The profile of Print Printer or Print Process as a library's item: copied in, or the design's copy reused",
      "enum": [
        "base",
        "user",
        "project"
      ],
      "type": "string"
    },
    "owner": {
      "description": "The owner by id or name: a component (C2, C0 the root), an occurrence (O3, Wall:2, O1/O4) or a body (F7.b0)",
      "minLength": 1,
      "type": "string"
    },
    "project": {
      "description": "The project's folder, when the design is in one",
      "type": "string"
    },
    "set": {
      "description": "The property set (Identity); case does not matter",
      "type": "string"
    },
    "source": {
      "description": "Where the value came from; default user (never computed)",
      "enum": [
        "user",
        "rvt",
        "ifc",
        "ipt",
        "f3d",
        "library",
        "3mf"
      ],
      "type": "string"
    },
    "type": {
      "description": "Its type: text, integer, number, length, area, volume, mass, angle, boolean (yes/no) or date, or an own type's name; left out: the property's, else what the value is",
      "type": "string"
    },
    "unit": {
      "description": "A quantity's unit a number or bare text is in; a number's label",
      "type": "string"
    },
    "value": {
      "description": "The value; optional with a type that has a default, or for an existing property: a JSON number of a quantity is canonical (mm, mm², mm³, kg, radians); text is read in the type's unit, else the design's, unless it names its own (\"1.2 m\", \"500 g\")",
      "type": [
        "number",
        "string",
        "boolean"
      ]
    }
  },
  "required": [
    "cmd",
    "owner",
    "set",
    "key"
  ],
  "title": "set_property",
  "type": "object",
  "x-mitcad-restrictions": [
    "MCP refuses its library form: library given as a library's name (or based_on as an object) reads or writes that library's folder; leave them out to work on the design's own items.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Properties

| Command | Fields | Result |
|---|---|---|
| `set_property` | `owner`, `set`, `key`, `value` (optional with a type that has a default, for an existing property, or with `decimals` alone), `type` (a standard or own type; the property's, else what the value is: text, integer, number, yes/no), `unit` (a quantity's: the unit a number or bare text is in; a number's label), `source` (default `user`; never `computed`), `decimals` (0 to 6, its own decimals; `null` takes them away; [Property value formats](#property-value-formats)), and for the `profile` of `Print Printer` or `Print Process` `library` (`base`, `user`, `project`) and `project` ([Print profiles](printing.md#print-profiles)) | `owner`, `set`, `key`, `type`, `value` (as stored), `edited`, `decimals` when the property has them; a value that refers to other values ([Values that refer to other values](#values-that-refer-to-other-values)) also `text` (filled in) and, where it names something that is not there, `missing` and `warning`; `warnings` where bodies then print 100 % infill in a pattern that does not work at it ([100 % infill](printing.md#100--infill-and-its-patterns)). One undo step `Set <key>` (`Decimals of <key>` for decimals alone), nothing recomputed |

## Discard History

- **Bodies.** Every body the component has at the timeline marker (solid,
  surface, mesh; hidden ones stay hidden) becomes a body of the new base
  feature, its id new (`<base>.b<n>`, not `replaces`), with its name,
  colour, appearance, material, visibility, print orientation (a piece of
  a split for the print bed: the one it took from the body that was split,
  as a direction), per-face appearances
  (renamed to the base feature's faces) and stored properties
  (`set_property` on the body: written as the new body's,
  the old body's entry removed; with Flatten every placement's new body
  gets the placed body's properties, and a compound body of several the
  first body's value where they hold the same set and key). The faces an
  appearance that follows a removed feature's faces paints
  (`set_feature_appearance`) get that appearance as per-face appearances
  of the new body, so they look the same; the link goes with its feature,
  and undo brings it back. A body of a
  base feature that no
  later feature changed (`body_last_features` is that base feature) keeps
  its base feature as it is (`kept_bodies`): an imported mesh is not
  copied. The base feature goes where the component's first removed
  feature was, or the feature that made the component (Flatten: or one that
  goes with it), before the marker.

## Properties

- `set_property`: an empty or blank text for a component's (not the
  root's) `Part number` or `Description` removes the stored property
  instead (its standing row shows again; no undo step when none is
  stored). A value that would refer back to itself is refused ([Values
  that refer to other values](#values-that-refer-to-other-values)). A
  value set over a `linked` one is the user's
  ([Linked designs' properties](#linked-designs-properties)). The
  `Print` sets take MitCad's print keys ([Print
  profiles](printing.md#print-profiles)).

### Properties > Values that refer to other values

- **Stored as written** (`set_property`'s `value`), filled in wherever it
  is read: the `property_sets` answer's `text` (its `written` the value as
  stored), `property_search` (compared as filled in), the `parts_list`
  query's property columns (and so the Build tab's Bill of Materials with
  its CSV and PDF), a drawing's parts list columns and its `part_number`
  and `description` cells, title block fields (`{Weight}`), and a parts
  list row's `part_number` when the Part number refers.

- **A number written as one parameter**. A value of a
  number or quantity type (`number`, `length`, `area`, `volume`,
  `angle`, and own types based on them) may be exactly one parameter
  reference, `{param:Name}` and nothing else: stored as written (the
  file's value is the text; `PropertyValue::conform_stored`), it reads
  as the parameter's value would as a number typed in: with the
  property's own decimals (else the design's for an area or volume), in
  its type's unit, grouped while the Thousands separator is on
  (`{param:total_length1}` of 12345.6789 mm in a `length` with 3
  decimals: `12,345.679 mm`), wherever the property is shown, through
  `{Key}` on a drawing too; `property_search` compares the parameter's
  value. The parameter's unit must fit the type: a length for a
  `length`, an area for an `area`, a volume for a `volume`, an angle
  for an `angle`, a unitless number for a `number` (its label stays the
  property's); `set_property` refuses another in words (`the parameter
  is a length, not an area`, `the parameter is a text, not a length`),
  and a `mass` takes none (no parameter has a mass unit). A parameter
  the design lacks is accepted and shows as written with `missing` and
  the warning below; one whose unit changed since shows as written with
  a `warning` (`The parameter it refers to is a length, not an area;
  shown as written`). An own type with listed values checks the
  parameter's value when it is set. A component linked from the design
  takes the parameter's value as its number. A whole number, a yes/no
  and a date take no reference.

- **Names that name nothing** (`{param:Finish}` in a design without
  Finish, `{Coating}` without such a property) stay as written and are
  listed in `missing` (each once, as written inside its braces) with a
  `warning` for a person (`Refers to nothing in this design:
  {param:Finish}; shown as written`); the `set_property` answer has
  `text`, `missing` and `warning` likewise. Braces with nothing in them
  stay as they are.

### Properties > Linked designs' properties

When the linked file is read again after it changed (`update_link`,
`update_links`, opening, Edit in Place's taking of an edit), the
component follows the design: a value the user changed (`set_property`
over a `linked` one) stays, the design's kept as its `source_value`
(`edited`); a value the user gave the component before the design gave
one of the same set and key stays too, of source `linked` with the
design's as its source value (the same value: the design's); a value the
design stops giving goes unless the user changed it. An
unchanged file is not read for them, so a design opens with the values it
was saved with. Chosen parts of a design do not take them so; a Copy insert copies
the properties as they are written, with the parameters they refer to
(`copy_properties`, [Values that refer to other
values](#values-that-refer-to-other-values)); a linked board's
properties (`pcb`) follow its file.

### Properties > Property value formats

**Own decimals.** A stored property of a number or quantity type
(`number`, `length`, `area`, `volume`, `mass`, `angle`, and own types
based on them) or of a text type (`text` and own types based on it)
may have `decimals` of its own, 0 to 6: an optional field
of the property in the file (`properties[].sets[].properties[].decimals`),
left out when it has none; a file with more than 6, or with decimals on a
whole number, yes/no or date value, is refused. A text's decimals are
those of the numbers its `{param:Name}` references fill in (`Length:
{param:total_length1}` with 2 reads `Length: 359.63 mm`). `set_property`
takes `decimals`: a number gives them, `null` takes them away, left out
keeps the property's (a new value of an occurrence over its component's
takes the component's). Given without a `value`, the value stays as it is
and the undo step is named `Decimals of <key>`. Refused in words: `only
numbers, quantities and texts have decimals of their own, not a date
value`, `a property is shown with 0 to 6 decimals, not 7`, `print
settings have no decimals of their own`. The answer has `decimals` when
the property has them.

Code: `core/model/src/document/physical_decimals.rs`
(`set_thousands_separator`, `ValueStyle`, `value_text`),
`core/model-api/src/physical_decimals.rs`; `Property::decimals`,
`takes_own_decimals`, `shown_decimals`, `format_value_fixed`,
`group_thousands`, `check_own_decimals` in
`core/model-base/src/properties.rs`; `set_property`, `shown_text`,
`component_property_text_plain` and `owner_property_text_plain` in
`core/model/src/document/properties.rs`;
`core/model-api/src/properties.rs`, `core/model-api/src/libraries.rs`.
Tests: `core/model-tests/drawing/src/physical_decimals_tests.rs` (the
command, its query, undo, the file, the `properties` answer, the title
block's worked-out and stored mass, a weighed note, a computed volume
field, the exported sheet; area and volume parameters in a title field
beside lengths, a parts list's Mass column, both exported),
`core/model-base/src/properties.rs` (`physical_decimals_tests`, and
`own_decimals_4791_tests`),
`core/model-tests/drawing/src/property_formats_4791_tests.rs`. The window:
[app/COMMANDS.md](../../../../app/COMMANDS-3.md#decimals-of-physical-properties-mitcad3189).

### Properties > Property forms

A property form is a named, ordered list of fields that fills in typed
properties ([Properties](#properties)) the same way on every component:
consistent keys, types and allowed values without typing them each time.
Each field writes one property, named by its `set` and `key`, with an
`editor`: `text` (kept as typed, leading zeros too), `number` (in the
property's unit when it is a quantity), `yes_no`, or `choice` (one of its
`choices`); or, the types Add Property offers, `integer`,
`length`, `area`, `volume`, `mass`, `angle`, `date`, or `own_type` with
the design's own type in `own_type`. A field of one of these makes a
property of that type when the owner has none (one of the same base it
has keeps its type) and reads its value as `set_property` does: a number
in the type's unit, a value with its unit (`359.6 mm`), or
`{param:Name}` of a parameter that fits (an `area` field refuses a length
parameter: `Face: the parameter is a length, not an area`). A `number`
field on an existing length still writes the length. A field may have a
`label` (shown instead of the key), a `default` (shown when the owner has
no value yet) and be `required`. The design keeps its forms (file field
`property_forms`, in the order they were saved); a forms file takes them
to another design. A forms file is written as version 2 when a field
has an editor other than `text`, `number`, `yes_no` and `choice`, else as version 1 (older MitCad
versions read it as before); files of both versions are read.

| Command | Fields | Result |
|---|---|---|
| `save_property_form` | `name`, `fields`: each `set`, `key`, `editor`, and optionally `label`, `own_type` (an `own_type` field's type, only there), `choices` (a `choice` field's, at least one, none twice), `default` (text; a number or numeric text; `true`/`false` or `yes`/`no`; one of the choices), `required` | `name`, `fields` (how many). A new form, or the form of that name (case does not matter) replaced in its place; undo step `Save Property Form <name>` (nothing to recompute), none when nothing changes. Refused: no name, no fields, a set and key twice, the `Computed` set or a print settings set, a `choice` field without choices or another field with them, a default its editor does not take |
| `remove_property_form` | `name` | `{}`; undo step `Remove Property Form <name>`. The properties it filled in stay |
| `apply_property_form` | `name`, `owner` (a component, occurrence or body by id or name), `values`: one per field in the form's order (text, a number, `true`/`false`; `null` or blank text for an empty field) | `owner`, `changed` (how many properties changed). Every field is checked first; a blank required field or a value that does not fit refuses the whole form, its message naming each field (`Material number needs a value; Weight needs a number, not “12x”`). Then each value that differs from the one the owner shows is set as an ordinary typed property (`set_property` underneath: the existing property's type when the editor fits it, an own type's allowed values checked, else the editor's type: `text`, `number`, `boolean`, or the type the editor names; a parameter reference that does not fit says why), and a blank field removes the owner's own value; all as one undo step `Apply <form>`, none when nothing changes |
| `import_property_forms` | `text`: a forms file's text (the `property_forms` query's `file`) | `names`: its forms, in the file's order, each one new or replacing the design's form of its name. Every form is checked first: one that cannot be kept, or a text that is no forms file, refuses the file. One undo step `Import Property Forms`, none when nothing changes |

- **Required is the form's rule.** `set_property` and Property Sets
  never ask for a required field; only applying the form does.

## Find Repeated Parts

A file whose parts are copies with their placements baked in (a STEP
file without an assembly, a flat export) comes in as one base feature of
many bodies, each its own B-rep. Find Repeated Parts
(`document/repeated_parts.rs`) finds the bodies of a base feature that
are copies of one another moved by a rigid motion and makes each kind
one component placed once per copy:

- **Copies** ([`Kernel::rigid_copies`], `geometry/repeated_parts.hpp`):
  bodies of the same topology counts (faces, edges, vertices), volume,
  area and principal moments of inertia, of which a frame of principal
  axes through the centre of mass, fitted by least squares, puts every
  vertex and face centroid within `tolerance` mm (beside the vertices'
  own tolerances, the file's precision) of the other's. A body with a
  symmetry has several frames (the axes' signs; about an axis of equal
  moments, the directions to its farthest points): they are tried until
  one matches. A mirror image is not a rigid motion: the mirror image of
  a body without a mirror symmetry stays its own body. Bodies of
  another colour, material, appearance, visibility or transparency than
  the first of their kind are another kind, and so are bodies whose own
  properties (print values among them, `set_property` on the body)
  differ from the first's: a copy's occurrence shows the first body,
  whose properties are then the copy's; a copy's own entry goes with it.

### Component libraries > The parts list

- **Editing.** `owner` is the row's component's id (`C3`, shared by its
  occurrences) or, for a body listed on its own, the body's (`F7.b0`);
  `edit` gives `part_number`, `supplier` and, in `properties`, each
  column's key, each the `{set, key}` to `set_property` with that owner, or
  null for a value worked out or a library's alone; a row combining several
  owners has `owners` and no `edit` ([Bill of Materials
  editing](drawing-annotations.md#bills-of-materials)).

## Order lists

- **`unresolved`**: a part with several articles of the supplier and none
  chosen: `designation`, `name`, `pieces` and `choice` (`name`, `owner`,
  `set`, `key`, `articles`: each `part_number`, `shop_part_number`,
  `material`). An article is never chosen silently. Choose one with
  `set_property` of the `owner`, `set` (`Order Articles`), `key` (the
  supplier's id) and the article's `part_number` as the `value`; it is
  kept with the design. `remove_property` takes the choice away. A choice
  the library no longer has counts as none.

```json
[{"query": "order_list", "supplier": "wurth", "region": "FI"},
 {"cmd": "set_property", "owner": "C5", "set": "Order Articles", "key": "wurth", "value": "0096 6 20"},
 {"query": "order_list", "supplier": "Acme", "pack_suppliers": ["Acme"],
  "packs": [{"part_number": "R-4", "packs": 3, "pieces": 25}]}]
```

A supplier that sells none of the parts and names none of them, a region
that is no code and a form the supplier does not have are refused in
words.

## Bills of Materials

**BOM Structure** says how a component enters a Bill of Materials. It is
the property `Bill of Materials / BOM Structure` (text) and works as a
library's values do: worked out when asked for and never written to the
design file, `Purchased` for a library part that is not cut to length (a
BUILD part with a length is made from its stock), `Reference` for a
connector and its screws that are ordered mounted in their profile
([Connections](build.md#connections)), `Normal` otherwise. A
value the user sets with `set_property` in that set and key is stored and
overrides it; the property then shows `edited` with the worked-out value
as its `source_value` (its `source_of_value` `computed`). The property
gives the five `choices`; another value is refused (`BOM Structure is one
of Normal, Purchased, Phantom, Reference, Inseparable, not Maybe`), and
the set and key are written as here whatever their case.

```json
[{"cmd": "set_property", "owner": "C2", "set": "Bill of Materials", "key": "BOM Structure", "value": "Phantom"},
 {"query": "parts_list", "view": "structured", "properties": ["BOM Structure"]},
 {"query": "parts_list", "view": "parts", "bom_structure": ["Purchased"]}]
```

**Grouping identical parts.** `{"query": "parts_list", "group_identical":
true}` (false when left out) combines equal measured parts. In the list
of every component: single-body components have component rows; root
bodies and the bodies of unstructured multi-body components have `body`
rows instead of also being counted as a component row. Explicit
feature-created, linked and library parts keep their component identity
(including multi-body parts and their separate purchased-item rows). So
does a component with a part number of its own (the row's `part_number`:
Identity › Part number, which Insert › Component from Web sets from the
file's name, or a library or BUILD part's): it is one row with `body` null
and its quantity by its placements, whatever its body count, so a
downloaded bearing of nine bodies is one bearing. A multi-body component
without a part number keeps a row per body. Bodyless component rows remain
available, and purchased items remain separate. Each row has
`group_names` for the source names and its summed `quantity`. Library,
supplier and requested `properties` columns come from the first source.
Grouping is a query only: it changes no saved state, body or undo item.
The model's internal component and library list and the BUILD cut list
keep their own contracts.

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

On a component (`C0` the root: the design's), an occurrence or a body
([Properties](parameters.md#properties)):

- `Print Printer` and `Print Process` hold the profile chosen there
  (`profile`, of the own type `Print printer profile` or `Print process
  profile`, whose values are the design's profiles of the kind) and
  values set there under MitCad's keys, typed by the key: yes/no,
  integers, lengths in mm (`length`, shown in the design's units), areas
  and volumes, other numbers with their unit as a label (`°C`, `mm/s`,
  percentages `%`), a number or a percentage, text, colours and outlines
  as text, choices as an own type `Print <key>` with the choices as its
  values. `set_property` takes the key and a value of it (its `type` and
  `unit` are the key's); a key of another set, a value not of the key, a
  profile the design has not and a key kept per slicer are refused.
  The queries give each such property its plain `name` too. The profile
  choice is the undo step `Use Printer Bench printer` (`Use Process
  ...`); with `library` (`base`, `user`, `project`) and `project` the
  `profile` value is that library's item, copied in first (or the
  design's copy of it reused) in the same undo step.

- `Print Filament` is the material's (`edit_material`): `set_property`
  refuses it.

`set_property` of `Print Process` answers with `warnings` when a body then
prints 100 % sparse infill in a pattern that does not work at it
([100 % infill](#100--infill-and-its-patterns)).

**A body's own values from the Make tab.** The Make tab's body card adds
and clears a body's own print values with the property commands; there
is no command of its own:

- **Add Print Value…** sets the chosen printer or process key on the
  body at the value the body prints with: `set_property` with the
  body's uid as `owner`, `set` `Print Process` (or `Print Printer`), the
  key and the `value` that `print_settings` gives for the body (its
  `values[].value`, as the profile or the nearer level holds it). One
  undo step, `Set perimeters`. A value typed on the card afterwards is
  another `set_property` (`Set perimeters` again). 100 % infill can bring
  the pattern with it, a second `set_property` before it in the same undo
  step ([100 % infill](#100--infill-and-its-patterns)).

## 100 % infill and its patterns

At 100 % the sparse infill is solid, and a slicer lays it only in a pattern
it can also lay a top surface in: `rectilinear`, `alignedrectilinear`,
`concentric`, `hilbertcurve`, `archimedeanchords` and `octagramspiral`.
With another it asks to change the pattern or refuses the print. The rule
holds for every `dialect` but `cura`. It is in one place,
`core/print-keys/src/full_infill.rs`, and `print_keys` gives it with
`fill_pattern`:

- **Nothing is changed by itself.** `set_property`, `edit_print_profile`
  and the rest set what they are given, and a design that has such a pair
  keeps it. (The application's fields set `stand_in` with 100 %, in one
  undo step.)

- **`set_property`** of `fill_density`, `fill_pattern` or `profile` in
  `Print Process` answers with `warnings` when bodies that take one of the
  two from that owner then print 100 % in a pattern that does not work, or
  in none that is set: one line per case, the bodies' names first. The
  slicer is the design's: the one its printer is a preset of, else Bambu
  Studio.

```json
{"cmd": "set_property", "owner": "F1.b0", "set": "Print Process", "key": "fill_density", "value": 100}
```
