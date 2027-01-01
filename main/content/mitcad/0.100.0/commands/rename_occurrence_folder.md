{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "rename_occurrence_folder",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/rename_occurrence_folder.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/rename_occurrence_folder.json)

Folders and order of occurrences \> Folders of a component's occurrences

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/rename_occurrence_folder.json)

## Native command JSON Schema

Renames a folder of a component's occurrences in the browser: every occurrence in it takes the new name. Refused when another of the component's folders has the name. Result: folder. Its reference: model\_reference \{"command": "rename\_occurrence\_folder"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "rename_occurrence_folder" ` | Yes |  |  |
| ` component ` | ` string ` | Yes | The component: its uid (C2; C0 the root) or name |  |
| ` folder ` | ` string ` | Yes | The folder's name |  |
| ` name ` | ` string ` | Yes | Its new name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "rename_occurrence_folder",
    "component": "C0",
    "folder": "Frame",
    "name": "Profiles"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a folder of a component's occurrences in the browser: every occurrence in it takes the new name. Refused when another of the component's folders has the name. Result: folder. Its reference: model_reference {\"command\": \"rename_occurrence_folder\"}.",
  "examples": [
    {
      "cmd": "rename_occurrence_folder",
      "component": "C0",
      "folder": "Frame",
      "name": "Profiles"
    }
  ],
  "properties": {
    "cmd": {
      "const": "rename_occurrence_folder"
    },
    "component": {
      "description": "The component: its uid (C2; C0 the root) or name",
      "type": "string"
    },
    "folder": {
      "description": "The folder's name",
      "type": "string"
    },
    "name": {
      "description": "Its new name",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "component",
    "folder",
    "name"
  ],
  "title": "rename_occurrence_folder",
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

Folders and order of occurrences > Folders of a component's occurrences

| Command | Fields | Result |
|---|---|---|
| `rename_occurrence_folder` | `component` (uid or name), `folder`, `name` | `folder` (the new name, trimmed); every occurrence of the component in the folder takes the name; undo step `Rename Frame to Profiles`, none for the same name; nothing recomputed |

### Folders and order of occurrences > Folders of a component's occurrences

Code: `core/model-commands/src/document/occurrence_folders.rs`
(`Document::set_occurrence_folder`, `rename_occurrence_folder`,
`rename_body_folder`), `core/model-commands/src/document/folder_order.rs`
(`Document::reorder_folders`), `core/model/src/document/folder_order.rs`
(`DocState::folder_order`), `core/model/src/document/reparent.rs` (`take`), the
browser's rows in `app/browser/BrowserPanel.cpp` and
`app/browser/BrowserOrder.cpp`. Tests: `core.model`
(`core/model-tests/assembly/src/occurrence_folder_tests.rs`,
`folder_order_tests.rs`), `app.unit`
(`browser_roles.cpp`, `browser_order.cpp`), the UI tests
`tools/ui-browser-folders-test.sh` and
`tools/ui-browser-folder-order-test.sh`.
