{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "set_property",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/set_property.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/set_property.json)

Properties

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/set_property.json)

## Native command JSON Schema

Sets a typed property of a component, occurrence or body. Result: owner, set, key, type, value (as stored), edited. Its reference: model\_reference \{"command": "set\_property"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_property" ` | Yes |  |  |
| ` key ` | ` string ` | Yes | The key (Mark), without / |  |
| ` owner ` | ` string ` | Yes | The owner by id or name: a component (C2, C0 the root), an occurrence (O3, Wall:2, O1/O4) or a body (F7.b0) | minLength: ` 1 ` |
| ` set ` | ` string ` | Yes | The property set (Identity); case does not matter |  |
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
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets a typed property of a component, occurrence or body. Result: owner, set, key, type, value (as stored), edited. Its reference: model_reference {\"command\": \"set_property\"}.",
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
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_property"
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Properties

| Command | Fields | Result |
|---|---|---|
| `set_property` | `owner`, `set`, `key`, `value` (optional with a type that has a default, or for an existing property), `type` (a standard or own type; the property's, else what the value is: text, integer, number, yes/no), `unit` (a quantity's: the unit a number or bare text is in; a number's label), `source` (default `user`; never `computed`) | `owner`, `set`, `key`, `type`, `value` (as stored), `edited`. One undo step, nothing recomputed. An empty or blank text for a component's (not the root's) `Part number` or `Description` removes the stored property instead (its standing row shows again; no step when none is stored; mitcad#2138) |

## Property forms

| Command | Fields | Result |
|---|---|---|
| `save_property_form` | `name`, `fields`: each `set`, `key`, `editor`, and optionally `label`, `choices` (a `choice` field's, at least one, none twice), `default` (text; a number or numeric text; `true`/`false` or `yes`/`no`; one of the choices), `required` | `name`, `fields` (how many). A new form, or the form of that name (case does not matter) replaced in its place; undo step `Save Property Form <name>` (nothing to recompute), none when nothing changes. Refused: no name, no fields, a set and key twice, the `Computed` set or a print settings set, a `choice` field without choices or another field with them, a default its editor does not take |
| `remove_property_form` | `name` | `{}`; undo step `Remove Property Form <name>`. The properties it filled in stay |
| `apply_property_form` | `name`, `owner` (a component, occurrence or body by id or name), `values`: one per field in the form's order (text, a number, `true`/`false`; `null` or blank text for an empty field) | `owner`, `changed` (how many properties changed). Every field is checked first; a blank required field or a value that does not fit refuses the whole form, its message naming each field (`Material number needs a value; Weight needs a number, not “12x”`). Then each value that differs from the one the owner shows is set as an ordinary typed property (`set_property` underneath: the existing property's type when the editor fits it, an own type's allowed values checked, else `text`, `number` or `boolean`), and a blank field removes the owner's own value; all as one undo step `Apply <form>`, none when nothing changes |
| `import_property_forms` | `text`: a forms file's text (the `property_forms` query's `file`) | `names`: its forms, in the file's order, each one new or replacing the design's form of its name. Every form is checked first: one that cannot be kept, or a text that is no forms file, refuses the file. One undo step `Import Property Forms`, none when nothing changes |

- **Required is the form's rule.** `set_property` and Property Sets
  never ask for a required field; only applying the form does.

## Bill of Materials editing

Each `parts_list` row (every view) of one owner has `owner`: its
component's id (`C3`, shared by its occurrences) or, for a body listed on
its own, the body's (`F7.b0`); and `edit`: `part_number`, `supplier` and,
in `properties`, each column's key, each the `{set, key}` to
`set_property` with that owner (the set the owner stores it in, its own
sets first; else the set `Set/Key` names; else the set the design keeps
that key in; else `Identity`), or null for a value worked out or a
library's alone (`Computed`, `Library`, `Mass`, `Designation`, `Version`…),
which stays read-only. A row combining several owners (Group identical
parts) has `owners`, their count, and no `edit`.

## Discard History

- **Bodies.** Every body the component has at the timeline marker (solid,
  surface, mesh; hidden ones stay hidden) becomes a body of the new base
  feature, its id new (`<base>.b<n>`, not `replaces`), with its name,
  colour, appearance, material, visibility, per-face appearances
  (renamed to the base feature's faces) and stored properties
  (`set_property` on the body, mitcad#3764: written as the new body's,
  the old body's entry removed; with Flatten every placement's new body
  gets the placed body's properties, and a compound body of several the
  first body's value where they hold the same set and key). A body of a
  base feature that no
  later feature changed (`body_last_features` is that base feature) keeps
  its base feature as it is (`kept_bodies`): an imported mesh is not
  copied. The base feature goes where the component's first removed
  feature was, before the marker.

## Print profiles

**The `Print` property sets.** On a component (`C0` the root: the
design's), an occurrence or a body ([Properties](#properties)):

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
  design's copy of it reused) in the same undo step (mitcad#655).

- `Print Filament` is the material's (`edit_material`): `set_property`
  refuses it.

- **Chosen in one step.** `set_body_material`, `set_component_material`
  and `set_property` (the `profile` of `Print Printer` or `Print
  Process`) take `library` (`base`, `user`, `project`) beside the id, and
  `project`: the design's copy of that item is used, else the item is
  copied in, in the same undo step as the choice (named as the choice).

## A body's own print values from the Make tab

- **Add Print Value…** sets the chosen printer or process key on the
  body at the value the body prints with now: `set_property` with the
  body's uid as `owner`, `set` `Print Process` (or `Print Printer`), the
  key and the `value` that `print_settings` gives for the body (its
  `values[].value`, as the profile or the nearer level holds it). One
  undo step, `Set perimeters`. A value typed on the card afterwards is
  another `set_property` (`Set perimeters` again).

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
  differ from the first's (mitcad#1312): a copy's occurrence shows the
  first body, whose properties are then the copy's; a copy's own entry
  goes with it.

## BOM Structure and the Bill of Materials' views

A component's **BOM Structure** says how it enters a Bill of Materials
(GitHub mitcad/Mitcad#414; code `core/model/src/document/bom_structure.rs`,
`document/properties.rs`, `api/libraries.rs`, `api/drawing_tables.rs`,
`api/drawing_annotations.rs`). It is the property `Bill of Materials / BOM
Structure` (text) and works as a library's values do: worked out when
asked for and never written to the design file, `Purchased` for a library
part that is not cut to length (a BUILD part with a length is made from
its stock), `Normal` otherwise. A value the user sets with `set_property`
in that set and key is stored and overrides it; the property then shows
`edited` with the worked-out value as its `source_value` (its
`source_of_value` `computed`). The property gives the five `choices`;
another value is refused (`BOM Structure is one of Normal, Purchased,
Phantom, Reference, Inseparable, not Maybe`), and the set and key are
written as here whatever their case.

```json
[{"cmd": "set_property", "owner": "C2", "set": "Bill of Materials", "key": "BOM Structure", "value": "Phantom"},
 {"query": "parts_list", "view": "structured", "properties": ["BOM Structure"]},
 {"query": "parts_list", "view": "parts", "bom_structure": ["Purchased"]}]
```

The application's Bill of Materials window has the view and the filter
([app/COMMANDS.md](../../../app/COMMANDS.md), *BOM Structure and the Bill
of Materials' views*). Tests: `core/model-tests/drawing/src/bom_structure_tests.rs`
(a small assembly with one component of each structure: the structured
and parts-only views' rows, quantities, numbers, masses and totals, a
structure changed; a drawing's parts list at both levels and its
balloons), `core/model-tests/sheet/src/bom_kind_tests.rs` (the default, an
override, a value refused, the filter),
`core/model-tests/build-frames/src/bom_kind_tests.rs` (a BUILD profile
Normal, a library cap Purchased), `tools/ui-bom-structure-test.sh` and
`app.ui-windows-bom-structure` (the shared
`tools/ui-scripts/bom-structure.mitcad-ui`: a subassembly set to
Inseparable, Phantom and Reference and both views changing).
