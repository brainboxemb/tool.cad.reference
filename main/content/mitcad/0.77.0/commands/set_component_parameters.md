{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "set_component_parameters",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/set_component_parameters.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/set_component_parameters.json)

Options of inserted components

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/set_component_parameters.json)

## Native command JSON Schema

Sets an inserted (library or linked) component's options. Result: component, name, part, moves, refused and its options as the library\_parts query gives them. Its reference: model\_reference \{"command": "set\_component\_parameters"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_component_parameters" ` | Yes |  |  |
| ` component ` | ` string ` | Yes | The component: its uid (C2; C0 the root) or name |  |
| ` config ` | ` string ` | No | Another configuration row to start from (not for a BUILD part: build\_edit sets its row) |  |
| ` parameters ` | ` object ` | No | \{option: an expression of this design's parameters or a number\}; null removes the component's own value, so the configuration row's holds | default: ` {} ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_component_parameters",
    "component": "Shelf board",
    "parameters": {
      "holes": null,
      "length": "600 mm"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets an inserted (library or linked) component's options. Result: component, name, part, moves, refused and its options as the library_parts query gives them. Its reference: model_reference {\"command\": \"set_component_parameters\"}.",
  "examples": [
    {
      "cmd": "set_component_parameters",
      "component": "Shelf board",
      "parameters": {
        "holes": null,
        "length": "600 mm"
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_component_parameters"
    },
    "component": {
      "description": "The component: its uid (C2; C0 the root) or name",
      "type": "string"
    },
    "config": {
      "description": "Another configuration row to start from (not for a BUILD part: build_edit sets its row)",
      "type": "string"
    },
    "parameters": {
      "additionalProperties": {
        "type": [
          "number",
          "string",
          "null"
        ]
      },
      "default": {},
      "description": "{option: an expression of this design's parameters or a number}; null removes the component's own value, so the configuration row's holds",
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "component"
  ],
  "title": "set_component_parameters",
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

Options of inserted components

| Command | Fields | Result |
|---|---|---|
| `set_component_parameters` | `component`, `parameters` ({option: expression or number; null removes the component's own value, so the row's holds}), `config` (another row to start from; not for a BUILD part, whose row is `build_edit`'s) | `component`, `name`, `part`, `moves`, `refused` and the component's options as `library_parts` gives them; undo step `Change Options of Shelf board` |

## BUILD: a part's automatic name

A placed BUILD part is named after its designation (`Profile 30x30 B8
L=1000`, the library's pattern with the part's values; a second part of
the same designation `… L=1000 (1)`, as a free component name). The name
follows the designation while it is automatic:

- A library part (not BUILD) keeps its own rule (its options, row or
  version changed, `set_component_parameters`, `update_links`), with the
  same comparison: its old designation, or that with ` (k)`.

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

### Component libraries > Materials of inserted components

A component inserted with `insert_component`, from a library (`library`)
or a file (`path`), linked or as a copy, has the materials and
appearances its source design gives its bodies, so that its masses,
parts list and looks are those of the source:

- **Linked with options** (`parameters`, [Options of inserted
  components](#options-of-inserted-components), mitcad#1923): the derived
  part's bodies take what the source design, in the part's row and
  values, gives them, by the same rules: when it is inserted, when its
  source is read again (`update_library_parts` with another version or
  row, `update_links` and `update_link` for a linked file that changed)
  and when `set_component_parameters` changes its row. To know which
  bodies the source shows, its design is evaluated once more then, unless
  it gives no body a material or an appearance. What it gave each body is
  recorded on the component's link (`given`); a body whose material or
  appearance was set by hand, or by a binding, keeps it. Changed values
  of its options alone do not read the materials again. A copy has the
  design's own parameters and takes no options (`"link": false` with
  `parameters` is refused); it brings its materials as every copy does.

## Options of inserted components

- **The source's rules hold.** A **bound** value (its expression names
  this design's parameters, or it is one) is never moved; a **constant**
  is. The cascade runs when the options are set (insert,
  `set_component_parameters`, `update_library_parts`, `update_links`):
  the constants it moves are written into the part and listed in `moves`
  (`option`, `from`, `to`, `from_expression`, `to_expression`, `rule`,
  `text`: `Length 1500 mm → 1000 mm: Black is short`). When a bound value
  breaks a rule, the part fails with the rule (`the rule Black is short:
  …`): the component has the error status of a failed feature, the answers
  give it as `refused` (`rule`, `message`, `text`), and the design's own
  change (`set_parameter` of the bound parameter) goes through. A constant
  that a later change of a bound value no longer allows is moved in the
  evaluation, with a warning on the part.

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
