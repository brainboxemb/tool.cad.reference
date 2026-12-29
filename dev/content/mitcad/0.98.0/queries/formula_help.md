{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "formula_help",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/formula_help.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/formula_help.json)

Parameters \> Formula assistance

## Native reference text

Parameters > Formula assistance

| Query | Fields | Result |
|---|---|---|
| `formula_help` | `expression`, `cursor` and optional `selection_end` (UTF-8 byte positions), `kind` (`length`, the default, `angle`, `unitless` or `text`), optional `unit` (`"mm"`, `"deg"`, `"mm^2"`, `""` for a number, `"Text"`: checks the value in that unit, in place of `kind`'s), `parameter` (evaluates in that existing parameter's unit), `tokens_only`, and for an equation curve's formula `variable`, `variable_value`, `variable_unit`, `expression_units` (below) | `functions`, and as the formula allows `signature`, `result`, `selection`, `error`, `units`, `tokens`, `tables` (below); with `tokens_only` only `tokens`. Read-only: it never changes the formula, parameters or limits |

### Values > Refused expressions in words

- **While it is typed.** `formula_help`'s `error` is in the same words
  ([Formula assistance](parameters.md#formula-assistance)). The `evaluate`
  query's refusal of an expression (a value field's check) is in the same
  form as a command's.

### Parameters > Formula assistance

```json
{"query":"formula_help","expression":"FLOOR(length / pitch)","cursor":6,"selection_end":20,"kind":"unitless"}
```

## Tables

The other queries:

- `formula_help`: `tables`, each table's `name` and `columns` (`name`,
  `unit`), for completion.

## Ratios in percent

`evaluate` and `formula_help` read and show a value as such a slot does
with `"kind": "ratio"`: `value` is the fraction, `text` the percentage, and
`evaluate`'s `expression` a plain number in percent (`0.12` comes back as
`12 %`), a formula as it was given.

### Sketch commands > Equation curves in a sketch

- **Edit Formula** (`formula_help`, see [Formula assistance](parameters.md#formula-assistance)):
  with `variable` (`x`, `t`) the formula is an equation curve's: the
  variable's tokens are `local`, not `unknown`, and `result` is the
  formula's value at `variable_value` (1 when left out) evaluated as the
  curve evaluates it, in mm; with the record's `expression_units` in those
  units.

Tests: `core.sketch` (`core/sketch/src/equation_tests.rs`: `y = x^2/20`
on [-10, 10] within the tolerance at 401 values, an involute whose
parameter `r` changes and is followed, a full circle closed and smooth, a
polar spiral `r = a + b*t`, a line joined at the curve's end kept joined
after an edit of the formula, each refusal, renames, numbers of the
range, the file form), `core.model.sketch-curves`
(`sketch_equation_curve_2237_tests.rs`: through the JSON api, a set and a
renamed parameter, one undo step each), `core.model.assembly`
(`copied_curve_units_6908_tests.rs`: both kinds of equation curves copied
from a millimetre design into an inch design), `core.model.api`
(`formula_help`'s variable), `core.import-solidcraft`
(`equation-curves.solidcraft.json`) and the UI test
`tools/ui-scripts/sketch-equation-curve.mitcad-ui` (Linux
`tools/ui-sketch-equation-curve-test.sh`, Windows
`app.ui-windows-sketch-equation-curve`, macOS
`app.ui-macos-sketch-equation-curve`).

#### Sketch commands > Equation curves in a sketch > Equation curve variables with a unit

- **Edit Formula** (`formula_help`): `variable_unit` (`length`, `angle`)
  makes `variable_value` a value in the design's length or angle unit
  and the variable that quantity.

Tests: `core.sketch` (`equation_tests.rs`, `a_variable_with_a_unit`: a
length `t` with `a + t^2 / (10 mm)` following `a`, the record's form, the
range's numbers in mm, an explicit length `x`, parametric and polar angle
`t`, the refusals), `core.model.api` (`formula_help` with a length
variable) and `core.import-solidcraft` (the length curve of
`equation-curves.solidcraft.json` with the file's formulas, its points
where the file's spline has them).

## The linked parameter beside a driven dimension

- **While a formula is built.** The
  formula fields read the same two fields: an expression field's
  suggestions and fx list, Edit Formula's completions and the view's
  dimension labels show `from <name>` after the local name, and the help of
  a reference already in a formula (the field's tooltip, Edit Formula's
  inspected part) adds the sentence. A reference is the `formula_help`
  answer's `selection` when that is exactly one of its `tokens` of kind
  `name` (a `LET`'s own name is `local`), looked up by that name in the
  `parameters` answer, never by value. Only the local name is put into the
  formula ([app/COMMANDS.md](../../../../app/COMMANDS.md#linked-parameters-while-a-formula-is-typed-mitcad5898)).
