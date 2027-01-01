{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_drawing_revision",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_drawing_revision.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_drawing_revision.json)

Drawing templates and revisions \> The component a sheet shows

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_drawing_revision.json)

## Native command JSON Schema

Changes a revision; what is given changes. Its reference: model\_reference \{"command": "edit\_drawing\_revision"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_drawing_revision" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` author ` | ` string ` | No | Who made it |  |
| ` date ` | ` string ` | No | YYYY-MM-DD; today when cleared |  |
| ` description ` | ` string ` | No | What changed |  |
| ` letter ` | ` string ` | No | Its new letter |  |
| ` revision ` | ` string ` | No | The revision edited, by its letter |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_drawing_revision",
    "description": "Hole moved 5 mm",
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
  "description": "Changes a revision; what is given changes. Its reference: model_reference {\"command\": \"edit_drawing_revision\"}.",
  "examples": [
    {
      "cmd": "edit_drawing_revision",
      "description": "Hole moved 5 mm",
      "drawing": "D1",
      "revision": "A"
    }
  ],
  "properties": {
    "author": {
      "description": "Who made it",
      "type": "string"
    },
    "cmd": {
      "const": "edit_drawing_revision"
    },
    "date": {
      "description": "YYYY-MM-DD; today when cleared",
      "type": "string"
    },
    "description": {
      "description": "What changed",
      "type": "string"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "letter": {
      "description": "Its new letter",
      "type": "string"
    },
    "revision": {
      "description": "The revision edited, by its letter",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "edit_drawing_revision",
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
| `edit_drawing_revision` | `drawing`, `revision` (its letter), and what changes: `letter`, `description`, `date` (`""`: today's, as for a new one), `author` (`""` clears) | undo step `Edit revision A of Drawing1` |
