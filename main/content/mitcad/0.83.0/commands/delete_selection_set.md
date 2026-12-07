{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "delete_selection_set",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/delete_selection_set.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/delete_selection_set.json)

Selection sets

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/delete_selection_set.json)

## Native command JSON Schema

Deletes a selection set; its items stay. Its reference: model\_reference \{"command": "delete\_selection\_set"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_selection_set" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The set |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_selection_set",
    "name": "Favourites"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a selection set; its items stay. Its reference: model_reference {\"command\": \"delete_selection_set\"}.",
  "examples": [
    {
      "cmd": "delete_selection_set",
      "name": "Favourites"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_selection_set"
    },
    "name": {
      "description": "The set",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "delete_selection_set",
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

Selection sets

| Command | Fields | Effect |
|---|---|---|
| `delete_selection_set` | `name` | the set alone, never its items; undo step `Delete Selection Set Favourites` |

## Selection sets

In the application: the Browser's Selection Sets folder, Create Selection
Set in the row and view menus (app/COMMANDS.md "Selection Sets"). Code:
`core/model/src/document/selection_sets.rs` (`SelectionSet`,
`SetMember`, `Document::add_selection_set`, `set_selection_set_members`,
`rename_selection_set`, `delete_selection_set`,
`DocState::prune_selection_sets`, called after every edit;
`follow_set_members` and `follow_set_paths`, called by the moves),
`core/model-api/src/selection_sets.rs`. Tests: `core.model.assembly`
(`core/model-tests/assembly/src/selection_set_tests.rs`), `app.unit`
(`browser_selection_sets.cpp`), the UI tests
`tools/ui-selection-sets-test.sh`, `app.ui-windows-selection-sets` and
`app.ui-macos-selection-sets`.
