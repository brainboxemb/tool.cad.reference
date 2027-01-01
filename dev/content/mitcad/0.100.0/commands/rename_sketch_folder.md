{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "rename_sketch_folder",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/rename_sketch_folder.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/rename_sketch_folder.json)

Folders of sketches and construction

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/rename_sketch_folder.json)

## Native command JSON Schema

Renames a folder of a component's Sketches folder in the browser: every sketch in it takes the new name. Refused when another of its folders has the name. Result: folder. Its reference: model\_reference \{"command": "rename\_sketch\_folder"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "rename_sketch_folder" ` | Yes |  |  |
| ` component ` | ` string ` | Yes | The component: its uid (C2; C0 the root) or name |  |
| ` folder ` | ` string ` | Yes | The folder's name |  |
| ` name ` | ` string ` | Yes | Its new name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "rename_sketch_folder",
    "component": "C0",
    "folder": "Wing",
    "name": "Left Wing"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a folder of a component's Sketches folder in the browser: every sketch in it takes the new name. Refused when another of its folders has the name. Result: folder. Its reference: model_reference {\"command\": \"rename_sketch_folder\"}.",
  "examples": [
    {
      "cmd": "rename_sketch_folder",
      "component": "C0",
      "folder": "Wing",
      "name": "Left Wing"
    }
  ],
  "properties": {
    "cmd": {
      "const": "rename_sketch_folder"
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
  "title": "rename_sketch_folder",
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

Folders of sketches and construction

| Command | Fields | Result |
|---|---|---|
| `rename_sketch_folder` | `component` (uid or name), `folder`, `name` | `folder` (the new name, trimmed); every sketch of the component in the folder takes the name; undo step `Rename Wing to Left Wing`, none for the same name |

## Folders of sketches and construction

```json
{"cmd": "set_sketch_folder", "uid": "F1", "folder": "Wing"}
{"cmd": "rename_sketch_folder", "component": "C0", "folder": "Wing", "name": "Left Wing"}
{"cmd": "set_construction_folder", "uid": "F4", "folder": "Ribs"}
```
