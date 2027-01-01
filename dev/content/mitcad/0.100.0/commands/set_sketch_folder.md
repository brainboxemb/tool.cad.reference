{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_sketch_folder",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_sketch_folder.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_sketch_folder.json)

Folders of sketches and construction

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_sketch_folder.json)

## Native command JSON Schema

Lists a sketch or 3D sketch in a folder of its component's Sketches folder in the browser (organization only; a folder is a name the sketches in it share, gone when none has it), or in the Sketches folder itself. Result: folder. Its reference: model\_reference \{"command": "set\_sketch\_folder"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_sketch_folder" ` | Yes |  |  |
| ` uid ` | ` string ` | Yes | The sketch or 3D sketch | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` folder ` | ` string \| null ` | No | The folder's name; null or left out: the Sketches folder itself |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_sketch_folder",
    "folder": "Wing",
    "uid": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Lists a sketch or 3D sketch in a folder of its component's Sketches folder in the browser (organization only; a folder is a name the sketches in it share, gone when none has it), or in the Sketches folder itself. Result: folder. Its reference: model_reference {\"command\": \"set_sketch_folder\"}.",
  "examples": [
    {
      "cmd": "set_sketch_folder",
      "folder": "Wing",
      "uid": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_sketch_folder"
    },
    "folder": {
      "description": "The folder's name; null or left out: the Sketches folder itself",
      "type": [
        "string",
        "null"
      ]
    },
    "uid": {
      "description": "The sketch or 3D sketch",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid"
  ],
  "title": "set_sketch_folder",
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
| `set_sketch_folder` | `uid` (a sketch or 3D sketch), `folder` (a name; null or left out: the Sketches folder itself) | `folder` (its folder after it, or null); undo step `Move Sketch1 to Wing` / `Take Sketch1 out of its Folder` unless nothing changes |

## Folders of sketches and construction

```json
{"cmd": "set_sketch_folder", "uid": "F1", "folder": "Wing"}
{"cmd": "rename_sketch_folder", "component": "C0", "folder": "Wing", "name": "Left Wing"}
{"cmd": "set_construction_folder", "uid": "F4", "folder": "Ribs"}
```
