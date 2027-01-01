{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "configurations",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/configurations.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/configurations.json)

Configurations: options, rows and rules \> Commands and queries

## Upstream example (not replay-verified)

```json
{
  "query": "configurations"
}
```

## Native reference text

Configurations: options, rows and rules > Commands and queries

| Query | Fields | Result |
|---|---|---|
| `configurations` | `rules` (optional: rules to check in place of the table's; the answer is the table's with them, and nothing changes) | `configurations` (the table or null), `selector_values` ({option: the rows' values as texts in natural order: `M2.5`, `M3`, `M10`}), `current` (the row the parameters have, or null), `problems`, `rule_problems` (each rule problem with its place, [Rules](#rules)) |

### Configurations: options, rows and rules > The table

`configurations` in the design file (left out when empty) and in
`set_configurations`:

| Field | |
|---|---|
| `options` | names of user parameters, in choice order: the order in which the cascade repairs them and the choosers show them |
| `closed` | default false. An **open** table allows every combination the rules allow; a **closed** table allows only its rows' combinations |
| `open` | a closed table's open options ([Open options of a closed table](#open-options-of-a-closed-table)); default empty |
| `parameters` | other parameters the rows set (a closed table only) |
| `default` | a row's name; the first row when left out |
| `rows` | presets: `name` (unique; what `apply_configuration`, `library.config`, BUILD's `build.rows` and `derived_part.config` name), `values` ({parameter: expression}: the options' constants and a closed table's `parameters`), and optional `designation`, `part_number`, `supplier_url` |
| `rules` | see [Rules](#rules) |

- **The UI's words** (docs/ui-conventions.md "Configurations"): the JSON
  keeps its names, and the window, the Configuration bar and the user
  guide say **Possible values** for a domain, **Allowed values** for
  `allowed`, **By formula** for a driven option, **row** (configuration
  row) for a row and **Only these rows** for `closed`; a closed table's
  restriction is named `Only these rows` in `moves`, `refused` and
  `restricted_by`.

- **Options.** An option is a user parameter. Its expression is a
  constant (`'Black'`, `1200 mm`, `1`); choosing a value writes that
  constant. An option whose expression is a formula is **driven**: it is
  shown as driven (By formula), it is never moved, and a rule it breaks
  refuses the change that made it so.

- **Domain.** What an option can be before rules: a **list** (its
  parameter's `values` limit, [Allowed values](#allowed-values), or a
  table column, [Configurations and tables](#configurations-and-tables)),
  else a **range** (its `min`, `max` and `step`, [Parameter
  limits](#parameter-limits)), else **free**.

- **Rows.** In an open table a row sets options only; an option a row
  leaves out keeps its value. In a closed table each row gives every
  option a value (but its open options), and no two rows the same
  combination. A row's option values are constants.

- **The row of a combination.** The row whose option values the
  parameters have (all its values in a table without options) is the
  combination's row; it gives the designation, the part number and the
  supplier URL. Where no row sets an option (a board's rows C16 and C24
  beside its length, the option a part cut to length has or is read with),
  the row is the one chosen by its name, while the parameters have the
  values it sets, if any. Any other combination of an open
  table takes the library's designation pattern with the option values in
  braces (`ISO 4762 M{Size}x{Length}`: a text option's text, a number
  option's number in its unit without the unit, `16`), as BUILD writes `{L}`. A closed
  table refuses a combination that is no row, and a command that chooses
  its options (`configure`, `set_parameter` of an option, the cascade)
  also sets the row's other `parameters`, except those the command sets
  itself.

- **Problems** (`problems` of the queries; `set_configurations` and
  opening a file refuse the table with the first): an option or parameter
  that does not exist, is not a user parameter, or is listed twice; a
  parameter that is both; an option of an open table among `parameters`
  of rows (an open table's rows set options only); a row without a name,
  two rows with the same name, a value for a parameter not in the table, a
  row option value that is not a constant, a closed table's row without a
  value for an option (`A: no value for Size`), two rows of a closed table
  with the same combination (`B: another row has the same Size and
  Length`), a value its parameter refuses (unit, cycle, syntax, a strict
  limit: `A: d = 1 deg: …`), a default that is no row, the open options'
  problems ([Open options of a closed
  table](#open-options-of-a-closed-table)) and the rules' problems
  ([Rules](#rules)).

- **The old form.** A table with `selectors` opens as a closed table:
  each selector becomes a text parameter of its name (the next free name,
  `Size2`, when a parameter already has it, with a warning), each row's
  `select` becomes its values of those options (as texts: `"Size":
  "'M5'"`), and the new options take the values of the row the
  parameters have (else of the default row). Row names, the default,
  `parameters` and their values stay. A table without selectors whose
  rows are chosen by name (`parameters` and no `options`) is always read
  as closed. The file is written in the new form from then on;
  `set_configurations` reads the old form the same way (the new
  parameters and the table are one undo step).

### Configurations: options, rows and rules > Rules

**Where a rule problem is.** The `configurations` query's `rule_problems`
gives each rule problem as `index` (the rule's index in `rules`), `rule`
(its name), `place`, `level` and `message` (the words of `problems`).
`place` is `when`; an action of the then or else as `then.0` or `else.1`
(an action of two kinds or of none, an action that names no option, an
`in_table` problem); or the part of an action: `then.0.option` (no option
of the table), `then.0.values.2` and `then.0.exclude.0` (a listed value,
by its index), `then.0.min`, `then.0.max`, `then.0.step`,
`then.0.require`. It is null for the rule itself (no name, a name another
rule has). `level` is `error` for the problems above, and `warning` for a
value outside its option's domain, which is no problem of the table and
refuses nothing: a value of `values` or `exclude` that is no value of the
option (`the rule Colors: values: Green is not one of the values of
Color`), a `min` above all of its values or a `max` below all of them. The
rule editor marks the block at the place. With `rules`, the query checks
rules that are not set yet, as `set_configurations` would (the editor asks
it where a refused rule is wrong).

### Configurations: options, rows and rules > Commands and queries

| Command | Fields | Result |
|---|---|---|
| `set_configurations` | `configurations` (the table, new or old form; null or an empty table removes it) | `rows` (count), `options` (names, after any migration), `added` (parameters the migration made), `warnings`; refused with the first problem; undo step `Edit Configurations` |
| `apply_configuration` | `name` (a row) | `changed` (parameters whose values changed), `moves`; undo step `Apply M5x16` |
| `configure` | `values` ({option: value}, any of the options and published parameters; a value is a text option's text, a number in mm or rad, a constant expression, `true`/`false` for 1/0, or `null`: the parameter's formula back, [Typed parameters and parameter forms](#typed-parameters-and-parameter-forms)) | `changed`, `moves`, `row` (the combination's row or null), `refused` (null, or `{"rule", "message", "text"}` when the cascade cannot repair the change: then nothing changed), `warnings` (the `warn` actions that hold); undo step `Configure Color = Black` (`Configure Color = Black, Length = 800 mm` for more). Refused without values |

### Component libraries > Configuration tables

A design's table of sizes and options (`configurations` in the design
file, left out when empty) is described in
[Configurations](parameters.md#configurations-options-rows-and-rules):
its options, open and closed tables, rows, rules, the cascade, the
`configure` command and query and `check_rules`. A library's design is
inserted in one of its rows (`config` below). A design file whose table
has `selectors` opens as a closed table whose options are text parameters
made from the selectors.

### Component libraries > Parts cut to length

A library component cut to length (its manifest's `build.length`,
`docs/libraries.md`) has its length as an option of its design's
configuration table (the parts library writes it so from 2.12.0 on). A
version without it (2.11.0 and older: a rod or profile with no table, a
timber board or steel tube with a closed table of sizes without the
length) is read with the length an option all the same, as the later
versions write it:

- `library_show` (the component's `configurations` and `options`),
  `library_configure` (its options, the `designation` with the length:
  `Spindle TR8x1.5 L=360`), the `installed_libraries` resolver, the
  model's `library_part_configure`, and an inserted component's source
  (`LibrarySourceDef::state`: its derived part, the `configure` query of
  Edit Options, `component_has_options`, the parts list's designation)
  read it this way. A design with the option, a part not cut to length
  and the design file itself are unchanged.

### Import and export > .sldprt and .sldasm import

- **Report** (`report`): a part: `container` (compound file or record
  container), `version`, `configurations` (`name`, `id`, `active`),
  `configuration`, `source` (`partition`, `imported features`, `none`),
  `transmits` (each XT transmit read: `stream`, `modeller_version`,
  `schema`, `nodes`, `bodies`), `bodies` (`name`, `kind`, `built`,
  `solid`, `valid`, `volume`, `faces`, `stored_faces`, `skipped_faces`,
  `unknown_edges`, `issues`, `bounds`, `geometry_bounds`,
  `box_holds_geometry`, `error`), `bounds`, `history`. An assembly:
  `container`, `version`, `occurrences` (`placed`, `hidden`, `suppressed`,
  `virtual`, `not_placed`, `not_rigid`), `files` (as `list_files`, with
  `outcome`: `bodies`, `assembly`, `missing`, `failed`; `error`; each
  configuration's part report with `built_bounds`, `stored_bounds`,
  `within_stored_bounds`), `parts` (`files`, `imported`, `missing`,
  `failed`), `assemblies`, `boxes`, `mates`. Both: `warnings`, `notices`,
  `seconds`. The command's result: `file`, `format`, `notices`, `report`.
