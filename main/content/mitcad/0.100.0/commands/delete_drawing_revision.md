{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_drawing_revision",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_drawing_revision.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_drawing_revision.json)

Drawing templates and revisions \> The component a sheet shows

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_drawing_revision.json)

## Native command JSON Schema

Deletes a revision. Its reference: model\_reference \{"command": "delete\_drawing\_revision"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_drawing_revision" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` revision ` | ` string ` | Yes | The revision by its letter |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_drawing_revision",
    "drawing": "D1",
    "revision": "A"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a revision. Its reference: model_reference {\"command\": \"delete_drawing_revision\"}.",
  "examples": [
    {
      "cmd": "delete_drawing_revision",
      "drawing": "D1",
      "revision": "A"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_drawing_revision"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "revision": {
      "description": "The revision by its letter",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "revision"
  ],
  "title": "delete_drawing_revision",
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

Drawing templates and revisions > The component a sheet shows

| Command | Fields | Result |
|---|---|---|
| `delete_drawing_revision` | `drawing`, `revision` | undo step `Delete revision A of Drawing1` |
