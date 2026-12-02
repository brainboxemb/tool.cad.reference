{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "formula_help",
  "type": "reference",
  "url": "/mitcad/0.79.0/queries/formula_help.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.79.0/queries/formula_help.json)

Formula assistance

## Native reference text

## Formula assistance

`formula_help` is a read-only query for expression fields and larger editors:

```json
{"query":"formula_help","expression":"FLOOR(length / pitch)","cursor":6,"selection_end":20,"kind":"unitless"}
```

`cursor` and optional `selection_end` are UTF-8 byte positions. `kind` accepts
`length` (default), `angle`, `unitless` and `text` (mitcad#664: `result` is then
`{"text": …}` and no selection is inspected); optional `parameter` evaluates in
that existing parameter's unit. The response always contains `functions`, the
supported function catalog with argument labels, descriptions and examples.
An unfinished call can return `signature` with its current zero-based argument.
A complete formula returns `result`; `selection` describes the smallest AST
node containing the cursor or selection, its byte range and evaluated text.
It retains lexical `LET` bindings and reports actual dimensions rather than
promoting a selected ratio to the field's length unit. Errors include a message
and source range. The query never changes the formula, parameters or limits.

For the formula editor's colors and completion (mitcad#2179) the response
also has `units`, the unit names a value may take (`mm`, `deg`, `in`, …), and
`tokens`, the formula's pieces in order, `{kind, start, end}` with UTF-8 byte
ranges (white space is in none), from the parser's own tokenizer
(`expr::assistance::tokens`): `number`, `unit`, `name` (a parameter of the
design), `unknown` (a name no parameter has, or a table the design has none
of), `local` (a name a `LET` binds), `table` and `column` (`Screws.dk`),
`function`, `keyword` (`LET`, `PI`, `E`), `operator` (also the `.` of a
column), `bracket`, `separator` (`;`, `,`), `text` (quoted, also one not
closed yet) and `error` (a character the tokenizer refuses, a name after a
value that is no unit, an unknown function). An unfinished or wrong formula
keeps its pieces: after a refused character the rest is cut again. With
`"tokens_only": true` the response is only `{"tokens": […]}` (nothing is
evaluated), for coloring the text on each key.

The editor's templates are ordinary expression text. Limits continue to use
`set_parameter` with `min`, `max`, `step` and `strict`; setting a formula and its
limits together remains one undoable parameter command.

An equation curve's formula (mitcad#2237) gives `variable` (`x`, `t`) and
optionally `variable_value` (1 when left out): the variable's tokens are
`local`, and the formula is evaluated as the curve evaluates it (see
[Equation curves in a sketch](commands.md#equation-curves-in-a-sketch-mitcad2237)).
`variable_unit` (`length` or `angle`, mitcad#2264) makes the variable that
quantity, `variable_value` in the design's length or angle unit.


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

## Equation curves in a sketch

- **Edit Formula** (`formula_help`, see [Formula assistance](commands-2.md#formula-assistance)):
  with `variable` (`x`, `t`) the formula is an equation curve's: the
  variable's tokens are `local`, not `unknown`, and `result` is the
  formula's value at `variable_value` (1 when left out) evaluated as the
  curve evaluates it, in mm.

Classes: both commands are the model's own. Tests: `core.sketch`
(`core/sketch/src/equation_tests.rs`: `y = x^2/20` on [-10, 10] within the
tolerance at 401 values, an involute whose parameter `r` changes and is
followed, a full circle closed and smooth, a polar spiral `r = a + b*t`, a
line joined at the curve's end kept joined after an edit of the formula,
each refusal, renames, numbers of the range, the file form),
`core.model.sketch-curves` (`sketch_equation_curve_2237_tests.rs`: through the
JSON api, a set and a renamed parameter, one undo step each),
`core.model.api` (`formula_help`'s variable), `core.import-solidcraft`
(`equation-curves.solidcraft.json`) and the UI test
`tools/ui-scripts/sketch-equation-curve.mitcad-ui` (Linux
`tools/ui-sketch-equation-curve-test.sh`, Windows
`app.ui-windows-sketch-equation-curve`, macOS
`app.ui-macos-sketch-equation-curve`).

### Equation curves in a sketch > Equation curve variables with a unit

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

## Tables

The other queries:

- `formula_help`: `tables`, each table's `name` and `columns` (`name`,
  `unit`), for completion.
