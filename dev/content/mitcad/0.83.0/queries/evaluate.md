{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "evaluate",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/evaluate.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/evaluate.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `evaluate` | `expression`, `kind`: `length` (default), `angle` or `unitless`; `parameter` (optional, [Parameter limits](commands-2.md#parameter-limits)) | `value` (mm or rad), `text` (in the document's unit, `"40 mm"`), `references` (parameter names used), `expression` (with decimal points: `"d1 * 1,5"` gives `"d1 * 1.5"`); with `parameter` also `limited`, `limited_value`, `limited_text` |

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

## Queries

- `evaluate` reads the expression as a value slot of that kind does: a
  bare number takes the document's unit of the kind (`"90"` as an angle
  is 90 degrees); a result of the wrong dimensions, a syntax error or an
  unknown name rejects the query with the reason.

## Refused expressions in words

- **While it is typed.** `formula_help`'s `error` has `message` in the
  same words (`table_lenght is not a parameter. Did you mean
  table_length?`), `detail` with the offset and `start` and `end`, the
  UTF-8 byte range a field marks; a `selection`'s `error` is in words with
  its `detail` beside it. Its optional `unit` (`"mm"`, `"deg"`, `"mm^2"`,
  `""` for a number, `"Text"`) checks the value in that unit, in place of
  `kind`'s: Add User Parameter checks a new parameter's expression with it
  before OK. The `evaluate` query's refusal of an expression (a value
  field's check) is in the same form as a command's.

## Printed fit parameters

`{"query":"printed_fit_parameters"}` returns the table as an array of
`name`, `field`, `features`, `value` (millimetres), `unit` and `comment`.
The panel's `evaluate` query can pass `"printed_fits":true` to evaluate
not-yet-created fit names against a temporary parameter copy. Without
that opt-in, unknown names remain errors. Definition-based `gear_values`,
`pulley_values` and `bearing_values` also understand these prospective
defaults; none of these queries changes the document.

## Parameter limits

**Elsewhere.** The `document` query lists the parameters a limit changed in
`limited_parameters` (`name`, `limited`, `text`, `unclamped_text`,
`message`; left out when there are none). The `sketch` query's dimensions
have `limited` and `limit_message` when their parameter's value is
limited. The `evaluate` query with `"parameter": "Width"` evaluates the
expression as that parameter's new expression, in its unit, and adds
`limited`, `limited_value` (mm or rad) and `limited_text`; for a strict
parameter a result outside its limits rejects the query with the reason,
so a client can say at once that a typed value will be clamped or
refused.

Tests: `api::parameter_limits_tests` (clamping at the minimum and the
maximum, step snapping, limits as expressions of other parameters, cycles
through limits refused, strict errors, the `evaluate` query, save, load,
undo and redo, configurations, a feature's own limits, a limited sketch
dimension), `expr::limits::tests` (the clamp and step rule);
`tools/ui-parameter-limits-test.sh` (the mark and the tooltip in Change
Parameters, the warning while typing, the strict refusal, the slider, the
"Only limited" filter).

## Text parameters

- **The `parameters` query** gives a text parameter `"unit": "Text"`,
  `"text"` its text and `"value"` 0. The `evaluate` query takes `"kind":
  "text"` (or a text parameter's name as `parameter`) and answers `text`,
  `references` and `expression`, no `value`.

## Tables

The other queries:

- `evaluate`: `table_references`, the same for the expression, beside
  `references`.
