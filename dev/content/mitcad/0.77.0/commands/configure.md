{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "configure",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/configure.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/configure.json)

Configurations: options, rows and rules \> Commands and queries

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/configure.json)

## Native command JSON Schema

Chooses option values, with the rules' cascade. Result: changed, moves, row (or null), refused (null, or the rule that refused the change: nothing changed). Its reference: model\_reference \{"command": "configure"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "configure" ` | Yes |  |  |
| ` values ` | ` object ` | Yes | Values by option: a number (mm or radians), an expression, or a text parameter's text |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "configure",
    "values": {
      "Length": "800 mm"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Chooses option values, with the rules' cascade. Result: changed, moves, row (or null), refused (null, or the rule that refused the change: nothing changed). Its reference: model_reference {\"command\": \"configure\"}.",
  "examples": [
    {
      "cmd": "configure",
      "values": {
        "Length": "800 mm"
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "configure"
    },
    "values": {
      "additionalProperties": {
        "type": [
          "number",
          "string"
        ]
      },
      "description": "Values by option: a number (mm or radians), an expression, or a text parameter's text",
      "minProperties": 1,
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "values"
  ],
  "title": "configure",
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

Configurations: options, rows and rules > Commands and queries

| Command | Fields | Result |
|---|---|---|
| `configure` | `values` ({option: value}, any of the options) | `changed`, `moves`, `row` (the combination's row or null), `refused` (null, or `{"rule", "message", "text"}` when the cascade cannot repair the change: then nothing changed); undo step `Configure Color = Black` (`Configure Color = Black, Length = 800 mm` for more) |

## A whole design linked with its components

`insert_component` linked (the default) of a whole design that has
components (no `parts`, not a library part; with `parameters` or
`config` too, see Options below) keeps the design's structure, read only, so that its occurrence can be made
Flexible ([Flexible subassemblies](#flexible-subassemblies-mitcad1793))
and moves as a flexible copy does:

- **Options (mitcad#2695).** With `parameters` (values of the design's
  user parameters, expressions of **this** design's parameters or
  constants) or `config` (a row; alone it is `parameters: {}`) the design
  is kept as a source in `library_sources` (as a design linked with
  options without components is) and read configured: its row, the
  values, the cascade of its rules (constants move, `moves`), a closed
  table's row setting its other parameters, its bindings settled; then
  read as above. The link's `tree.options` records `source`, `config`
  (null: the default row), `parameters` (option → expression text, after
  the cascade's moves; a number given is written in the parameter's unit,
  `450 mm`), `values` (the values they had, numbers as mm or rad, texts as
  they are) and `error` (null, or why the design is not read in the
  values now). The first component of a file is named after it (`slide`);
  an insert of the same file (the same link path) in the same `config`
  and `parameters` texts places another occurrence of that component;
  other options make a new component named after the row (`slide (L450)`,
  made unique). A copy with options is refused as before; chosen parts
  with options are refused, and `set_link_parts` of a design linked with
  options too.
  - `set_component_parameters` (`component`, `parameters` with null
    dropping a value, so that the row's holds, no error when there is
    none; `config`) configures the kept source again (a design linked
    without options yet reads its file and keeps it) and updates the tree
    in place as Update Link does: uids stay, so a flexible occurrence's
    own values stay within the new limits and joints of this design on
    its parts hold. One undo step, `Change Options of slide`; the answer
    as for a derived part, `part` being the linked component's base
    feature.
  - **Bound values.** An edit of this design's parameters that changes
    the values of a design linked with options reads it again in its
    options in that undo step. A value its rules or closed table do not
    allow (or one that cannot be evaluated) leaves the tree as it was and
    sets `error` (the rule in words, `refused`'s `text`); the edit itself
    goes through (decision 11). A later value that is allowed reads it
    again and clears the error.
  - **Read again** (Update Link, Update All Links, opening): a changed
    file becomes the kept source and is read in the options; when a
    bound value breaks its rules now the tree stays, the options take the
    new source with the `error`, and `messages` says so.
  - **Queries.** The `components` query gives the linked component of a
    tree `link_options`: `config`, `parameters`, `row` (the row its values
    match, null when none) and `error`; null for a tree without options.
    `configure` with `component` (and an optional `config` to try),
    `library_parts`' and `parts_list`'s `options` give its options as a
    derived part's (`part` its base feature). `link_parts` gives a file's
    `rows` and `default_row`. `links` gives it `options` true.

### Component libraries > Configuration tables

A design's table of sizes and options (`configurations` in the design
file, left out when empty) is described in
[Configurations](#configurations-options-rows-and-rules) (mitcad#797):
its options, open and closed tables, rows, rules, the cascade, the
`configure` command and query and `check_rules`. A library's design is
inserted in one of its rows (`config` below). A design written before
mitcad#798, whose table has `selectors`, opens as a closed table whose
options are text parameters made from the selectors.

### Configurations: options, rows and rules > The table

`configurations` in the design file and in `set_configurations`:

- **The row of a combination.** The row whose option values the
  parameters have (all its values in a table without options) is the
  combination's row; it gives the designation, the part
  number and the supplier URL. Any other combination of an open table
  takes the library's designation pattern with the option values in
  braces (`ISO 4762 M{Size}x{Length}`: a text option's text, a number
  option's number in its unit without the unit, `16`), as BUILD writes
  `{L}`. A closed table refuses a combination that is no row, and a
  command that chooses its options (`configure`, `set_parameter` of an
  option, the cascade) also sets the row's other `parameters`, except
  those the command sets itself.

### Configurations: options, rows and rules > Open options of a closed table

- `library_show` gives `open`, and its `selectors` and `selector_values`
  (for the pickers that choose by rows) leave the open options out; the
  pickers offer them beside the rows (app/COMMANDS.md, "Options of
  library components"). The component `configure` query gives `open`.

### Configurations: options, rows and rules > Rules

**Rule problems:** a rule without a name, two rules of one name, an
action of no kind or of two (`values` with `require`), an option that is
not an option of the table, a range action on a text option, a step
that is not positive, an expression that does not parse or evaluate. An
empty intersection depends on the values: it is a broken rule (the
`configure` query's `problems`, a refusal), not a problem of the table.

### Configurations: options, rows and rules > The cascade

After every change of parameters (`set_parameter`, `apply_configuration`,
`configure`, the parameters CSV import, `set_configurations`, and so MCP
and the CLI, which send those commands), the model goes through the
options in order:

1. An option keeps its value when it is allowed.

2. Otherwise it **moves**: a number with a range to the nearest allowed
   value by the step rule of [Parameter limits](#parameter-limits); a list
   to the nearest listed value (a number), else to the default row's value
   when it is allowed, else to the first allowed value; a single allowed
   value is chosen by itself.

3. An option the change itself set, an option before the first of those
   (only the later options move; all may when the change set no option),
   and a driven option, is never moved.

When every rule then holds, the change and the moves are **one undo
step**, and the answer lists the moves: `moves`, a list of `option`,
`from` and `to` (the values as text, `1500 mm`, `Black`),
`from_expression`, `to_expression` and `rule` (the rule that moved it),
and `text` (`Length 1500 mm → 1000 mm: Black is short`). When a rule that
held before the change is broken after it (a `require`, a `forbid`, a
restriction of an option the change set or of a driven one, a closed
table's combination that is no row), the change is **refused** with the
rule's name and message (`the rule Black is short: does not allow Length
= 1500 mm`, `the rule No red XL: Red is not made in XL`, `Only these
rows: Size M6 and Length 99 is no row`), and
nothing changes. A rule already broken before the change (a file opened
so, a table just edited) does not refuse it: the `configure` query
reports it.

### Configurations: options, rows and rules > Commands and queries

A **value** in `configure` and in the `configure` query is a text
option's text (`"Black"`), or for a number option a number in mm or rad
(as `set_parameter`'s `value`) or a constant expression (`"800 mm"`);
`configure` writes the constant (`'Black'`, `800 mm`). An expression with
parameter references, a driven option and a parameter that is no option
are refused.

| Query | Fields | Result |
|---|---|---|
| `configurations` | `rules` (optional: rules to check in place of the table's; the answer is the table's with them, and nothing changes) | `configurations` (the table or null), `selector_values` ({option: the rows' values as texts in natural order: `M2.5`, `M3`, `M10`}), `current` (the row the parameters have, or null), `problems`, `rule_problems` (each rule problem with its place, below) |
| `configure` | `values` (optional: values to try, as `configure`'s; nothing changes) | `options` (each option in order, after the cascade of `values`: `name`, `kind` (`number` or `text`), `unit`, `value` (mm or rad, or the text), `text`, `expression`, `driven`, `domain`, `allowed`, `restricted_by` (the rules that narrow it now)), `row` (the combination's row, or null), `designation_values` ({option: text} as a designation pattern takes them), `moves`, `refused` (as `configure`'s), `problems` |
| `check_rules` | `limit` (optional, default 100000) | the report below |

Tests: `core/model-tests/api/src/configurations_tests.rs` (`values` on
numbers and texts with save, load, undo, renames and the CSV; the
`configure` query on list, range and driven options; `configure`; open
and closed tables; an old table opened and written new; the design
note's rules and moves, opposite rules, an empty intersection, refusals
of `set_parameter`, driven options and the CSV, renames and deletes,
Check Rules), `expr::limits::tests` (snapping to the allowed values),
`library::tests` (the designation of a combination that is no row),
`core/model-tests/links/src/library_tests.rs` (old tables through
`set_configurations` and library parts).

## Options of inserted components

| Query | Fields | Result |
|---|---|---|
| `configure` | `component` (an inserted component, a BUILD part or a design linked with its components and options) and optional `parameters` (values to try, by option, as `set_component_parameters` takes them) and `config` (a row to try instead of its own, mitcad#2695; an unknown row is refused with the rows) | the `configure` answer (`options`, `row`, `designation_values`, `moves`, `refused`, `problems`) for that component's source with its values, `designation`, `parameters` (its values as written) and `error` (as `library_parts` gives them); its bound options are `driven` and have `bound` true and `parameter` (the expression). The tried constants may move; nothing changes |
| `library_parts`, `parts_list` | | a component with options has `options`: `part`, `source`, `config`, `parameters` (its values as written: the part's own expression, or the name of the design's parameter), `row`, `designation`, `error` (the rule a bound value breaks, or why the source cannot be made; null) and `options` (as the `configure` query's) |

**A part's rows (mitcad#1812).** The `configure` query with `component`
also gives the rows a derived part may take, for its edit panel:
`rows` (the source's configuration rows' names, in the table's order;
empty for a source without rows), `config` (the part's own row, null
when it takes the source's default) and `default_row` (that default,
null without rows). A BUILD part changes its row with `build_edit`'s
`config`, another component with `set_component_parameters`' `config`.
It also gives `closed` (mitcad#1950): whether the source's table is
closed, so that the edit panel offers an open table's options beside its
rows (a part cut to length's L beside its stock rows) and a closed
table's by its rows only, but for its `open` options (mitcad#1950), which
the answer lists and the panel offers beside the rows.

Library commands (`core/vcs/src/library/api.rs`, [Library
commands](#library-commands)):

| Command | Fields | Result |
|---|---|---|
| `library_show`, `library_build_candidates` | | a component whose design has options also has `options` (as the `configure` query's, in its default row): a chooser per option for the pickers |
| `library_configure` | `url` or `id`, `rev` (default the newest version), `component`, `config` (default the default row), `values` ({option: a text option's text, a number in mm or rad, or a constant expression}) | the `configure` answer on the component's design with the values tried, and `designation`, `component`, `library`, `rev`: what Insert from Library and the BUILD pickers show before inserting. A value tried is not moved; one that breaks a rule is `refused`, and the later options move |

Tests: `core/model-tests/links/src/component_options_tests.rs` (library
parts bound and constant, the cascade's moves, a bound value that breaks
a rule, two components of one source, the parts list's designation, the
`configure` query, a linked design with options) and
`core/model-tests/build-frames/src/options_tests.rs` (a BUILD part's cut
length through `parameters`).

## Configurations and tables

- The domain is the column's distinct non-empty cells, in the table's
  order (`values_value`, `values_text` and the `configure` query's
  `domain` list them). A text option takes a text column; a number option
  a number column of its dimension (an `in` column gives `0.25 in`, the
  cell kept exact) or a unitless one, whose numbers are in the option's
  unit (`16` in an option in mm is `16 mm`). Another kind is a problem
  (`Screws.Size is a text column, and option Length is a number`).
