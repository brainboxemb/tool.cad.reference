{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "tables",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/tables.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/tables.json)

Tables

## Upstream example (not replay-verified)

```json
{
  "name": "Screws",
  "query": "tables"
}
```

## Native reference text

Tables

| Query | Fields | Result |
|---|---|---|
| `tables` | `name` (optional: only that table) | `tables`: each with `name`, `comment`, `columns`, `rows`, `used_by` (the parameters that use it, also by a column as their allowed values), `problems` (first cells more than one row has: lookups find the first) |

### Parameters > Formula assistance

| Query | Fields | Result |
|---|---|---|
| `formula_help` | `expression`, `cursor` and optional `selection_end` (UTF-8 byte positions), `kind` (`length`, the default, `angle`, `unitless` or `text`), optional `unit` (`"mm"`, `"deg"`, `"mm^2"`, `""` for a number, `"Text"`: checks the value in that unit, in place of `kind`'s), `parameter` (evaluates in that existing parameter's unit), `tokens_only`, and for an equation curve's formula `variable`, `variable_value`, `variable_unit`, `expression_units` (below) | `functions`, and as the formula allows `signature`, `result`, `selection`, `error`, `units`, `tokens`, `tables` (below); with `tokens_only` only `tokens`. Read-only: it never changes the formula, parameters or limits |

- **The answer.** `functions` is always there: the supported function
  catalog with argument labels, descriptions and examples. An unfinished
  call can return `signature` with its current zero-based argument. A
  complete formula returns `result` (`{"text": …}` for `kind` `text`, and
  then no selection is inspected); `selection` describes the smallest
  AST node containing the cursor or selection, its byte range and
  evaluated text. It keeps lexical `LET` bindings and reports actual
  dimensions rather than promoting a selected ratio to the field's length
  unit. A piece that gives a text is told as its text, without `value`
  (`'Black'` and `Color` in `Color == 'Black'`, beside the comparison's
  number in `result`); a formula that as a whole gives a text where a
  number is wanted keeps its error. `tables` gives each table's `name` and `columns` (`name`,
  `unit`), for completion ([Tables](#tables)).

## Tables

The other queries:

- `formula_help`: `tables`, each table's `name` and `columns` (`name`,
  `unit`), for completion.

- `diff`: a `tables` section (the "Tables" lines of the text), by name:
  tables added, deleted, renamed (the same content under another name),
  and changed ones by their comment, columns (`column Pitch added`,
  `column dk mm -> in`) and rows (`table Screws row 3 (M5): dk 8.5 mm ->
  8.7 mm`); rows are matched by their first cell when it tells them apart.

### Configurations: options, rows and rules > Configurations and tables

- A column as allowed values makes its parameter a user of the table
  (`used_by` of the `tables` query): a table or column rename rewrites
  the reference, and `delete_table` is refused while an option's values
  or a rule (`in_table`, a list of its column) uses it (`table Made is
  used by the rule Made sizes`).

## Flow data of components

An entry has:

- **Renames and deletes:** renaming a mount frame, a parameter, a table or
  a column rewrites the blocks. A parameter, a table, a column or a mount
  frame that a block uses cannot be deleted (`… is used by the flow data of
  Pump`), and a feature's parameter that a block uses stays as a user
  parameter when the feature goes. The `tables` query lists no problem for a
  table whose rows a block picks by a key, because each point of a curve
  repeats it.

#### 2D drafting > Plotting > `drafting_plot_style_table`

- `path`: a `.ctb` or `.stb` file, compressed as written by other
  programs or as plain text, loaded into the drawing (a table of its
  file name is replaced); refused in words for a file that cannot be
  read as one. `remove`: a table of the drawing's own taken out, by file
  name. One undo step. Answer: `drawing`, `loaded` (`name`, `kind`:
  `color` or `named`, `description`, `styles`, `builtin`), `removed`,
  `tables` (as `drafting_plot_setup`).

#### 2D drafting > Plotting > `drafting_plot_setup`

- `sheet` (from 0): that sheet, else every sheet. Answer: `drawing`,
  `sheets` (each `sheet`, `settings` as `drafting_page_setup` answers
  them, `page`: the paper's `width` and `height` and the `scale` the
  sheet is plotted at), `page_setups` (the file's: `name`, `source`:
  `named` or `layout`, `device`, `paper`, `margins`, `style_table`,
  `plot_styles`, `lineweights`, `scale_lineweights`, `fit`,
  `quarter_turns`), `tables` (the drawing's own, then MitCad's), and
  `color_dependent` (the drawing's plot style mode).

#### 2D drafting > Plot style tables and named plot styles > `drafting_plot_style_mode`

- Refused, in words, for a drawing in the mode already. One undo step.
  Answer: `drawing`, `color_dependent`, `table` (the named table made),
  `layers`, `entities`, `sheets` (how many changed), `tables`.
