{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "set_component_parameters",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/set_component_parameters.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/set_component_parameters.json)

Options of inserted components

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/set_component_parameters.json)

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
| `configure` | `component` (an inserted component or a BUILD part) and optional `parameters` (values to try, by option, as `set_component_parameters` takes them) | the `configure` answer (`options`, `row`, `designation_values`, `moves`, `refused`, `problems`) for that component's source with its values, and `designation`; its bound options are `driven` and have `bound` true and `parameter` (the expression). The tried constants may move; nothing changes |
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

## BUILD: a part's automatic name

A placed BUILD part is named after its designation (`Profile 30x30 B8
L=1000`, the library's pattern with the part's values; a second part of
the same designation `… L=1000 (1)`, as a free component name). The name
follows the designation while it is automatic:

- A library part (not BUILD) keeps its own rule (its options, row or
  version changed, `set_component_parameters`, `update_links`), with the
  same comparison: its old designation, or that with ` (k)`.
