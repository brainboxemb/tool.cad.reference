{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "make_differences",
  "type": "reference",
  "url": "/mitcad/0.79.0/queries/make_differences.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.79.0/queries/make_differences.json)

A body's own print values from the Make tab

## Native reference text

## A body's own print values from the Make tab

mitcad#1178: the Make tab's body card adds and clears a body's own print
values with the existing property commands; no command of its own.

- **Add Print Value…** sets the chosen printer or process key on the
  body at the value the body prints with now: `set_property` with the
  body's uid as `owner`, `set` `Print Process` (or `Print Printer`), the
  key and the `value` that `print_settings` gives for the body (its
  `values[].value`, as the profile or the nearer level holds it). One
  undo step, `Set perimeters`. A value typed on the card afterwards is
  another `set_property` (`Set perimeters` again).
- **Remove** is `remove_property` with the same `owner`, `set` and `key`:
  one undo step, `Remove perimeters`; the body prints with the value it
  inherits again (an occurrence's, a component's or the profile's).
- These are the body-level properties of [The `Print` property
  sets](commands-2.md#print-profiles): `print_settings` gives them `from: property`,
  `level: body`, `make_differences` lists their plain names, and the 3MF
  exports write them as the body's own (PrusaSlicer's object `perimeters`,
  Bambu Studio's part `wall_loops`, Cura's `wall_line_count`).

Test: `a_print_value_added_to_a_body_reaches_the_3mf_export`
(`core/model-tests/print/src/print_files_tests.rs`, mock kernel).
