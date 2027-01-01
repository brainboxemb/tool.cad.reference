{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_body_folder",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_body_folder.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_body_folder.json)

Visibility and display \> Folders of the Bodies folder

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_body_folder.json)

## Native command JSON Schema

Puts a body in a folder of its component's Bodies folder, or back in the Bodies folder itself. Its reference: model\_reference \{"command": "set\_body\_folder"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_body_folder" ` | Yes |  |  |
| ` uid ` | ` string ` | Yes | The body (its uid, F2.b0) | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |
| ` folder ` | ` string \| null ` | No | The folder's name; null or left out: the Bodies folder itself |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_body_folder",
    "folder": "Fasteners",
    "uid": "F2.b0"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Puts a body in a folder of its component's Bodies folder, or back in the Bodies folder itself. Its reference: model_reference {\"command\": \"set_body_folder\"}.",
  "examples": [
    {
      "cmd": "set_body_folder",
      "folder": "Fasteners",
      "uid": "F2.b0"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_body_folder"
    },
    "folder": {
      "description": "The folder's name; null or left out: the Bodies folder itself",
      "type": [
        "string",
        "null"
      ]
    },
    "uid": {
      "description": "The body (its uid, F2.b0)",
      "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid"
  ],
  "title": "set_body_folder",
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

Visibility and display > Folders of the Bodies folder

| Command | Fields | Result |
|---|---|---|
| `set_body_folder` | `uid` (body), `folder` (a name; null or left out: the Bodies folder itself) | undo step `Move Body1 to Glass` / `Take Body1 out of its Folder`; the body must exist at the marker; an empty name is refused |
