{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "apply_configuration",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/apply_configuration.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/apply_configuration.json)

Configurations: options, rows and rules \> Commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/apply_configuration.json)

## Native command JSON Schema

Applies a configuration row. Result: changed (parameters whose values changed), moves. Its reference: model\_reference \{"command": "apply\_configuration"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "apply_configuration" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The row |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "apply_configuration",
    "name": "M5"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Applies a configuration row. Result: changed (parameters whose values changed), moves. Its reference: model_reference {\"command\": \"apply_configuration\"}.",
  "examples": [
    {
      "cmd": "apply_configuration",
      "name": "M5"
    }
  ],
  "properties": {
    "cmd": {
      "const": "apply_configuration"
    },
    "name": {
      "description": "The row",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "apply_configuration",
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
| `apply_configuration` | `name` (a row) | `changed` (parameters whose values changed), `moves`; undo step `Apply M5x16` |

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

`set_parameter`, `apply_configuration` and `import_parameters_csv` add
`moves` to their answers (left out when empty for the first and the
last). Rust: `Document::configuration_moves()` gives the moves of the
last command.

### Configurations: options, rows and rules > Commands and queries

The `configure` query takes one of its three forms: `library` with
`component` or `parameters` is refused, `component` with `values` too
(its values to try are `parameters`), and `config` without `component`
(the design's own rows are applied with `apply_configuration`).

### Profiles > A whole sketch text as one profile

Tests: `core/model-tests/sketch-text/src/whole_text_profile_4339_tests.rs`
(an Extrude and an Emboss of `r{t}` with the text parameter `Label` set to
`'IO'`, `'IOX'`, `'lO'` and `'B'`, by `set_parameter` and by
`apply_configuration`, every letter with its counters open and no warning;
the other features of whole profiles against the letters listed one by one;
the `profiles` query's `text_ink` and `text_openings`;
a letter and a counter picked alone; an empty text told in words; the
design file read again; Explode Text), with the real kernel and the
letters' exact areas `cli.whole_text_profiles` (Extrude, Emboss, a Sheet
Cut, a joined Face and a Perforate) and `cli.whole_text_profiles_reopened`;
Living Hinge (`living_hinge_tests.rs`), Support Regions
(`support_regions_4406_tests.rs`) and the terrain boundary
(`survey_point_cloud_tests.rs`) each follow a text to more letters with
their openings left out; the key's form in
`core/model-base/src/topo.rs` and the explode rewrite in
`sketch_explode_text.rs`.
