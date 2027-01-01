{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_set_variables",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_set_variables.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_set_variables.json)

2D drafting: defaults of new entities \> \`drafting\_set\_variables\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_set_variables.json)

## Native command JSON Schema

Sets variables of a drawing's 2D drafting by name (mitcad#5543), each value typed and checked as the command line's Variable (setvar) takes it, in one undo step; one refused sets none. What new entities take: CLAYER, CECOLOR, CELTYPE, CELTSCALE, CELWEIGHT, CETRANSPARENCY, TEXTSTYLE, TEXTSIZE, DIMSTYLE, CPLOTSTYLE; drafting\_layers' variables gives them. Result: drawing, variables (each set, its value as shown). Its reference: model\_reference \{"command": "drafting\_set\_variables"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_set_variables" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` variables ` | ` object ` | Yes | Each variable by its name without $ (any case), with its value as typed: CECOLOR ByLayer, ByBlock, a color's name, Color 30 or #rrggbb; CELWEIGHT ByLayer, ByBlock, Default or 0.35 mm; CETRANSPARENCY ByLayer, ByBlock or a percent 0 to 90; CPLOTSTYLE a named plot style in a drawing of named plot styles |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_set_variables",
    "drawing": "D1",
    "variables": {
      "CECOLOR": "Red",
      "CELWEIGHT": "0.35 mm"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets variables of a drawing's 2D drafting by name (mitcad#5543), each value typed and checked as the command line's Variable (setvar) takes it, in one undo step; one refused sets none. What new entities take: CLAYER, CECOLOR, CELTYPE, CELTSCALE, CELWEIGHT, CETRANSPARENCY, TEXTSTYLE, TEXTSIZE, DIMSTYLE, CPLOTSTYLE; drafting_layers' variables gives them. Result: drawing, variables (each set, its value as shown). Its reference: model_reference {\"command\": \"drafting_set_variables\"}.",
  "examples": [
    {
      "cmd": "drafting_set_variables",
      "drawing": "D1",
      "variables": {
        "CECOLOR": "Red",
        "CELWEIGHT": "0.35 mm"
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_set_variables"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "variables": {
      "additionalProperties": {
        "type": "string"
      },
      "description": "Each variable by its name without $ (any case), with its value as typed: CECOLOR ByLayer, ByBlock, a color's name, Color 30 or #rrggbb; CELWEIGHT ByLayer, ByBlock, Default or 0.35 mm; CETRANSPARENCY ByLayer, ByBlock or a percent 0 to 90; CPLOTSTYLE a named plot style in a drawing of named plot styles",
      "minProperties": 1,
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "variables"
  ],
  "title": "drafting_set_variables",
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

### `drafting_set_variables`

```json
{"cmd": "drafting_set_variables", "drawing": "D1",
 "variables": {"CECOLOR": "Red", "CELWEIGHT": "0.35 mm", "CETRANSPARENCY": "40"}}
```

- `variables`: each variable by its name without `$`, in any case, with
  its value typed as the Variable command takes it (any variable it sets,
  not only those above); at least one. Each is checked as Variable
  checks it, in the order of their names; one refused (in Variable's
  words) sets none.
- One undo step, `Set CECOLOR of Drawing1` for one variable, `Set the
  variables of Drawing1` for more. Answer: `drawing`, `variables` (each
  set, its value now as shown).

Code: `core/drafting/src/variables.rs` (`current_color`,
`current_lineweight`), `core/drafting/src/space.rs` (`new_common`),
`core/drafting/src/command/select_cmds.rs` (`SelectCommand`),
`core/drafting/src/header.rs` (`cetransparency`),
`core/model-api/src/drafting_layers.rs` (`SetVariables`,
`new_entity_variables`), `core/mcp/src/schemas/drafting_layers.rs`; the
panel: `app/drawings/DrawingWorkspaceDefaults.cpp`. Tests:
`core/drafting/src/variables_tests.rs`
(`the_current_color_weight_and_transparency_are_taken_by_new_entities`),
`core/drafting/src/command/select_cmds_tests.rs`
(`select_makes_what_is_picked_the_selection`),
`core/model-tests/api/src/drafting_panel_defaults_5543_tests.rs`, the UI
test `tools/ui-scripts/drafting-panel-5543.mitcad-ui`.
