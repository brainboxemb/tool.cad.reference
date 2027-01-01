{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_configurations",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_configurations.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_configurations.json)

Configurations: options, rows and rules \> Commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_configurations.json)

## Native command JSON Schema

Sets the design's configuration table. Result: rows (count), options, added, warnings. Its reference: model\_reference \{"command": "set\_configurations"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_configurations" ` | Yes |  |  |
| ` configurations ` | ` object \| null ` | No | The table; null or an empty table removes it (model\_reference \{"section": "Configurations: options, rows and rules"\}) |  |


### Structure: ` configurations `

- ` closed ` — ` boolean `: Only the rows' combinations are valid; default: ` false `
- ` default ` — ` string `: The row a design is inserted in; the first when left out
- ` open ` — ` array ` of (` string `): A closed table's open options (mitcad#1950): options its rows leave out, chosen within their limits and the rules beside the rows (a length beside the sizes); listed in options too
    - ` Array item ` — ` string `
- ` options ` — ` array ` of (` string `): The options: user parameters' names in choice order
    - ` Array item ` — ` string `
- ` parameters ` — ` array ` of (` string `): The other parameters a closed table's rows set
    - ` Array item ` — ` string `
- ` rows ` — ` array ` of (` object `)
    - ` Array item ` — ` object `
        - ` designation ` — ` string `: How a bill of materials names a part made in this row
        - ` name ` — ` string ` (required in this object): Unique in the table (M5x16)
        - ` part_number ` — ` string `: The supplier's article number
        - ` select ` — ` object `: An old table's selector values; migrated into values
        - ` supplier_url ` — ` string `: The supplier's product page (https)
        - ` values ` — ` object `: Expressions by parameter: the options' constants ('M5', "16 mm") and a closed table's other parameters
- ` rules ` — ` array ` of (` object `)
    - ` Array item ` — ` object `
        - ` comment ` — ` string `
        - ` else ` — ` array ` of (` object `): Actions when the condition does not hold
            - ` Array item ` — ` object `
        - ` enabled ` — ` boolean `: default: ` true `
        - ` name ` — ` string ` (required in this object)
        - ` then ` — ` array ` of (` object `): Actions: an option's restriction (option with values, exclude, min, max, step), require (with message), forbid, in\_table with columns, or warn (a message: the combination is allowed, and configure and the form report the warning)
            - ` Array item ` — ` object `
        - ` when ` — ` string `: A condition (Color = 'Black'); true when left out
- ` selectors ` — ` array ` of (` string `): An old table's cascaded choices; migrated to options
    - ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_configurations",
    "configurations": {
      "options": [
        "Size"
      ],
      "rows": [
        {
          "name": "M5",
          "values": {
            "Size": "'M5'"
          }
        },
        {
          "name": "M6",
          "values": {
            "Size": "'M6'"
          }
        }
      ]
    }
  },
  {
    "cmd": "set_configurations",
    "configurations": null
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets the design's configuration table. Result: rows (count), options, added, warnings. Its reference: model_reference {\"command\": \"set_configurations\"}.",
  "examples": [
    {
      "cmd": "set_configurations",
      "configurations": {
        "options": [
          "Size"
        ],
        "rows": [
          {
            "name": "M5",
            "values": {
              "Size": "'M5'"
            }
          },
          {
            "name": "M6",
            "values": {
              "Size": "'M6'"
            }
          }
        ]
      }
    },
    {
      "cmd": "set_configurations",
      "configurations": null
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_configurations"
    },
    "configurations": {
      "additionalProperties": false,
      "description": "The table; null or an empty table removes it (model_reference {\"section\": \"Configurations: options, rows and rules\"})",
      "properties": {
        "closed": {
          "default": false,
          "description": "Only the rows' combinations are valid",
          "type": "boolean"
        },
        "default": {
          "description": "The row a design is inserted in; the first when left out",
          "type": "string"
        },
        "open": {
          "description": "A closed table's open options (mitcad#1950): options its rows leave out, chosen within their limits and the rules beside the rows (a length beside the sizes); listed in options too",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "options": {
          "description": "The options: user parameters' names in choice order",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "parameters": {
          "description": "The other parameters a closed table's rows set",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "rows": {
          "items": {
            "additionalProperties": false,
            "properties": {
              "designation": {
                "description": "How a bill of materials names a part made in this row",
                "type": "string"
              },
              "name": {
                "description": "Unique in the table (M5x16)",
                "type": "string"
              },
              "part_number": {
                "description": "The supplier's article number",
                "type": "string"
              },
              "select": {
                "description": "An old table's selector values; migrated into values",
                "type": "object"
              },
              "supplier_url": {
                "description": "The supplier's product page (https)",
                "type": "string"
              },
              "values": {
                "additionalProperties": {
                  "type": "string"
                },
                "description": "Expressions by parameter: the options' constants ('M5', \"16 mm\") and a closed table's other parameters",
                "type": "object"
              }
            },
            "required": [
              "name"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "rules": {
          "items": {
            "additionalProperties": false,
            "properties": {
              "comment": {
                "type": "string"
              },
              "else": {
                "description": "Actions when the condition does not hold",
                "items": {
                  "type": "object"
                },
                "type": "array"
              },
              "enabled": {
                "default": true,
                "type": "boolean"
              },
              "name": {
                "type": "string"
              },
              "then": {
                "description": "Actions: an option's restriction (option with values, exclude, min, max, step), require (with message), forbid, in_table with columns, or warn (a message: the combination is allowed, and configure and the form report the warning)",
                "items": {
                  "type": "object"
                },
                "type": "array"
              },
              "when": {
                "description": "A condition (Color = 'Black'); true when left out",
                "type": "string"
              }
            },
            "required": [
              "name"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "selectors": {
          "description": "An old table's cascaded choices; migrated to options",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "type": [
        "object",
        "null"
      ]
    }
  },
  "required": [
    "cmd"
  ],
  "title": "set_configurations",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Configurations: options, rows and rules > Commands and queries

| Command | Fields | Result |
|---|---|---|
| `set_configurations` | `configurations` (the table, new or old form; null or an empty table removes it) | `rows` (count), `options` (names, after any migration), `added` (parameters the migration made), `warnings`; refused with the first problem; undo step `Edit Configurations` |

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

### Configurations: options, rows and rules > The cascade

After every change of parameters (`set_parameter`, `apply_configuration`,
`configure`, the parameters CSV import, `set_configurations`, a table
edit, and so MCP and the CLI, which send those commands), the model goes
through the options in order:

1. An option keeps its value when it is allowed.

2. Otherwise it **moves**: a number with a range to the nearest allowed
   value by the step rule of [Parameter limits](#parameter-limits); a list
   to the nearest listed value (a number), else to the default row's value
   when it is allowed, else to the first allowed value; a single allowed
   value is chosen by itself.

3. An option the change itself set, an option before the first of those
   (only the later options move; all may when the change set no option),
   and a driven option, is never moved.

### Configurations: options, rows and rules > Commands and queries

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

### Configurations: options, rows and rules > Filling a closed table

**Add Option on a closed table with rows** is `set_configurations` with
the option in `options` and every row's value of it (the application gives
each row the parameter's current value, a parameter column keeps its
rows' values): a closed table refuses an option that a row has no value of
(`M3: no value for Color`).
