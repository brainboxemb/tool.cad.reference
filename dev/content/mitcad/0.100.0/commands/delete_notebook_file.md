{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_notebook_file",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_notebook_file.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_notebook_file.json)

Notebook

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_notebook_file.json)

## Native command JSON Schema

Takes a picture or a file out of the design; links to it are broken. Its reference: model\_reference \{"command": "delete\_notebook\_file"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_notebook_file" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The file's name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_notebook_file",
    "name": "note.txt"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Takes a picture or a file out of the design; links to it are broken. Its reference: model_reference {\"command\": \"delete_notebook_file\"}.",
  "examples": [
    {
      "cmd": "delete_notebook_file",
      "name": "note.txt"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_notebook_file"
    },
    "name": {
      "description": "The file's name",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "delete_notebook_file",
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
| `add_notebook_file`, `delete_notebook_file` | `name`; `data` when added | `name` |
