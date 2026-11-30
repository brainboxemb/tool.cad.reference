{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "set_units",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/set_units.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/set_units.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/set_units.json)

## Native command JSON Schema

Sets the design's length unit. Result: changed (the parameters whose values changed). Its reference: model\_reference \{"command": "set\_units"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_units" ` | Yes |  |  |
| ` length ` | ` string ` | Yes | A length unit: mm, cm, m, in, ft | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_units",
    "length": "mm"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets the design's length unit. Result: changed (the parameters whose values changed). Its reference: model_reference {\"command\": \"set_units\"}.",
  "examples": [
    {
      "cmd": "set_units",
      "length": "mm"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_units"
    },
    "length": {
      "description": "A length unit: mm, cm, m, in, ft",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "length"
  ],
  "title": "set_units",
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

Commands > Timeline and parameters

| Command | Fields | Result |
|---|---|---|
| `set_units` | `length`: the document's length unit (`mm`, `cm`, `m`, `in`, `ft`, …) | `changed` |

## Values

- An expression in a length slot reads its bare numbers in the document's
  length unit, as `evaluate` reads them (mitcad#1452): in a design in
  inches `"0.875"` is 22.225 mm, for a new parameter and for the slot's own
  one alike. A slot's own length parameter made in another length unit
  (before `set_units` changed the document's) takes the document's unit
  with a new expression, so `"0.25 * 2"` typed into a dimension made in
  millimetres is 12.7 mm, not 0.5 mm; a number keeps its unit, and a
  parameter a slot names by name is never changed. JSON numbers stay
  millimetres in every design: a client that takes lengths in the
  design's unit converts them, or writes them as texts (`"0.875"`,
  `"0.875 in"`); positions (`corner`, `center`, `at`) take numbers only.
  Tests: `inch_entry_tests` (core/model-tests/api).

- New dimension parameters show lengths in the document's length unit
  (`set_units`) and angles in degrees. A slot whose name ends in `angle`
  (`size.angle`, `extent.angle`, `dimensions[k3].angle`) is an angle,
  every other slot a length unless it is one of the unitless slots below.
  A slot refuses a parameter of another kind; a unitless parameter's
  number is used as it is.

### Import and export > The length unit of DXF exports

Every DXF export writes its coordinates in the design's length unit
(`set_units`) unless it names another in `units`: `export_sketch`,
`export_flat_pattern_dxf`, `export_face_dxf`, `export_cut_sheet` and
`export_drawing` as DXF. `units` takes the units `set_units` reads (`mm`,
`cm`, `m`, `in`, `ft`, `um`, `km`, `yd`, `mi`, `mil`); an unknown one is
refused. The header names the unit: `$INSUNITS` its code (inches 1,
millimetres 4, centimetres 5, …) and `$MEASUREMENT` 0 for the imperial
units, 1 for the metric ones. So an inch design's files are in inches
(`$INSUNITS` 1, `$MEASUREMENT` 0) and a millimetre design's in millimetres,
as before. The file holds the same geometry in either unit: its
coordinates, radii and text heights are the millimetres divided by the
unit's length (25.4 for inches). A drawing's DXF is the sheet in that unit
of paper: an A3 sheet in inches is 16.54 x 11.69, and a 1:1 view measures
the model in inches; its texts scale with it, and line widths are not
written (each pen is a layer). `sketch.import_dxf` and `dxf_info` read the
unit back from `$INSUNITS`, so a MitCad DXF comes back at its size in a
design of any unit. Each command's result names the unit written (`units`;
`export_drawing`: `file_units`, as its `units` is the unit of the values).

#### Import and export > .f3d import with the timeline > The design's length unit and up direction

The design comes in with its length unit (`millimeter`, `centimeter`,
`meter`, `inch` or `foot` in the file; `set_units`), its parameters with
their own units. A design modelled with Y up (its Front view looking
along -Z with +Y up) is turned after the replay so that it stands on Z
up as MitCad models: Front shows its front and Top looks down on it. The
turn is Reorient Design's ([Reorient Design](commands-2.md#reorient-design): 90
degrees about X for Y up), part of the import's undo step, so the design
stays parametric, its sketches on the turned origin planes, and its
coordinates and exports are those of the turned design. The report's
`upright`: `up` (the design's up direction, `+Y`), `matrix` (the turn's
rows), `turned`, and `error` with a warning where Reorient Design refused
the turn; the design then lies as modelled. A design modelled with Z up,
or one without a Front view along the axes, is not turned; the documents
a design refers to are never turned (its placements of them are in their
own coordinates). How the file says it: `core/import/docs/f3d.md`, *Units
and up direction*.

## New designs in other units

A design's length unit is its own (`set_units`, [Timeline and
parameters](#timeline-and-parameters)), and a new design starts in
millimetres. The application's Preferences › General › Default units for
new designs (mitcad#1036) makes new designs start in another unit, as
their initial state rather than a change: no undo step, and the design
is not modified, as a new design in millimetres is not. Three ways make
one:

- `Document::new_design_in(kernel, length)`: as `Document::new_design`
  (the root and an active `Component1`, [Design policy](commands-2.md#design-policy)),
  with `length` as the document's length unit; bare numbers in its
  expressions are read in it (`1` is 25.4 mm in inches). The bridge's
  `new_design_document_in(unit)` takes the unit's name and refuses a name
  that is not a length unit.

- A project's `new_design` with `units` ([Folders and designs](commands-2.md#folders-and-designs)):
  the file `mitcad_model::file::empty_design_in(length)` writes, the same
  as `Document::new_design_in(..).to_json()`; a name that is not a length
  unit, a value that is not a string, or `units` with `text` is refused
  and nothing is written; `null` is as left out.

- `mitcad_model::file::parse_length_unit(text)` reads the unit's name as
  `set_units` does (`mm`, `cm`, `m`, `in`, `ft`, …).

### Sheet-metal command UI and Flat Pattern DXF > DXF export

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

## Properties

**Values in commands.** A JSON number of a quantity is canonical (mm,
mm², mm³, kg, radians); text is read in the type's unit, else the
design's (`set_units`: a bare `1.2` in a metre design is 1.2 m), unless
it names its own (`1.2 m`, `2 m^2`, `500 g`, `30 deg`; a decimal comma
works). `yes`/`no`, `true`/`false`, `1`/`0` for yes/no; integers and
numbers as text too. A value of another dimension or kind is refused.
