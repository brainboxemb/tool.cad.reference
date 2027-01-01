{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "rename_page_folder",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/rename_page_folder.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/rename_page_folder.json)

Notebook

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/rename_page_folder.json)

## Native command JSON Schema

Renames or moves a folder with its pages. Result: changed. Its reference: model\_reference \{"command": "rename\_page\_folder"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "rename_page_folder" ` | Yes |  |  |
| ` path ` | ` string ` | Yes | The folder's path (Tests/Loads) |  |
| ` to ` | ` string ` | Yes | Its new path |  |
| ` component ` | ` string ` | No | The component whose Notebook it is (C2); left out: the root's |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "rename_page_folder",
    "path": "Tests",
    "to": "Load tests"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames or moves a folder with its pages. Result: changed. Its reference: model_reference {\"command\": \"rename_page_folder\"}.",
  "examples": [
    {
      "cmd": "rename_page_folder",
      "path": "Tests",
      "to": "Load tests"
    }
  ],
  "properties": {
    "cmd": {
      "const": "rename_page_folder"
    },
    "component": {
      "description": "The component whose Notebook it is (C2); left out: the root's",
      "type": "string"
    },
    "path": {
      "description": "The folder's path (Tests/Loads)",
      "type": "string"
    },
    "to": {
      "description": "Its new path",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "path",
    "to"
  ],
  "title": "rename_page_folder",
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

Notebook

| Command | Fields | Result |
|---|---|---|
| `add_page_folder`, `rename_page_folder`, `delete_page_folder` | `path`, `component`; `to` when renamed | `changed` |
