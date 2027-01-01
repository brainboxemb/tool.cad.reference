{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_notebook_file",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_notebook_file.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_notebook_file.json)

Notebook

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_notebook_file.json)

## Native command JSON Schema

Keeps a picture or another file with the pages, which show or link it by its name; edit\_page's files does both in one step. Result: name. Its reference: model\_reference \{"command": "add\_notebook\_file"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_notebook_file" ` | Yes |  |  |
| ` data ` | ` string ` | Yes | The file's bytes in base64: a PNG or JPEG of at most 4 MB, another file of at most 32 MB |  |
| ` name ` | ` string ` | Yes | The file's name (datasheet.pdf) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_notebook_file",
    "data": "SGVsbG8=",
    "name": "note.txt"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Keeps a picture or another file with the pages, which show or link it by its name; edit_page's files does both in one step. Result: name. Its reference: model_reference {\"command\": \"add_notebook_file\"}.",
  "examples": [
    {
      "cmd": "add_notebook_file",
      "data": "SGVsbG8=",
      "name": "note.txt"
    }
  ],
  "properties": {
    "cmd": {
      "const": "add_notebook_file"
    },
    "data": {
      "description": "The file's bytes in base64: a PNG or JPEG of at most 4 MB, another file of at most 32 MB",
      "type": "string"
    },
    "name": {
      "description": "The file's name (datasheet.pdf)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name",
    "data"
  ],
  "title": "add_notebook_file",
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
