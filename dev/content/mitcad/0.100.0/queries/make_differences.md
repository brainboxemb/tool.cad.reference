{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "make_differences",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/make_differences.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/make_differences.json)

Bodies that differ from their component

## Native reference text

Bodies that differ from their component

| Query | Fields | Result |
|---|---|---|
| `make_differences` | | the bodies that differ, each `{body, name, material, print}`: `material` the name of the body's own material when it is not the one its components give it in one of its placements (the nearest component's default up the occurrence path, else the root's, else the built-in default, as `body_material` takes it), null when it has none of its own or the same; `print` what the body itself sets of its print settings, in its property sets' order: a printer or process value by its plain name (`Walls`), a profile choice as `Printer profile` or `Process profile`, a slicer's own key with the slicer's name (`Print Filament` is the material's and is not listed). A body with neither is left out; a design without such bodies gives `[]` |

### Print profiles > The Print property sets

**A body's own values from the Make tab.** The Make tab's body card adds
and clears a body's own print values with the property commands; there
is no command of its own:

- These are the body-level properties of the `Print` property sets:
  `print_settings` gives them `from: property`, `level: body`,
  [`make_differences`](#bodies-that-differ-from-their-component) lists
  their plain names, and the 3MF exports write them as the body's own
  (PrusaSlicer's object `perimeters`, Bambu Studio's part `wall_loops`,
  Cura's `wall_line_count`). Test:
  `a_print_value_added_to_a_body_reaches_the_3mf_export`
  (`core/model-tests/print/src/print_files_tests.rs`, mock kernel).

## Bodies that differ from their component

```json
{"query": "make_differences"}
→ [{"body": "F2.b0", "name": "Body1", "material": "ABS",
    "print": ["Walls", "Process profile", "gcode_comments (PrusaSlicer)"]}]
```

The values a body sets are those of [A body's own values from the Make
tab](#print-profiles). Test:
`the_bodies_whose_material_or_print_settings_differ_are_listed`
(`core/model-tests/analysis/src/body_note_tests.rs`).
