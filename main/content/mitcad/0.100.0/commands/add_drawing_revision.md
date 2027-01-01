{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_drawing_revision",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_drawing_revision.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_drawing_revision.json)

Drawing templates and revisions \> The component a sheet shows

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_drawing_revision.json)

## Native command JSON Schema

Adds a revision to a drawing's revision table. Its reference: model\_reference \{"command": "add\_drawing\_revision"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_drawing_revision" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` author ` | ` string ` | No | Who made it |  |
| ` date ` | ` string ` | No | YYYY-MM-DD; today when left out |  |
| ` description ` | ` string ` | No | What changed |  |
| ` letter ` | ` string ` | No | Its letter; the next one when left out |  |
| ` revision ` | ` string ` | No | Not given for a new revision (refused) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "author": "MK",
    "cmd": "add_drawing_revision",
    "description": "Hole moved",
    "drawing": "D1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a revision to a drawing's revision table. Its reference: model_reference {\"command\": \"add_drawing_revision\"}.",
  "examples": [
    {
      "author": "MK",
      "cmd": "add_drawing_revision",
      "description": "Hole moved",
      "drawing": "D1"
    }
  ],
  "properties": {
    "author": {
      "description": "Who made it",
      "type": "string"
    },
    "cmd": {
      "const": "add_drawing_revision"
    },
    "date": {
      "description": "YYYY-MM-DD; today when left out",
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
      "description": "Its letter; the next one when left out",
      "type": "string"
    },
    "revision": {
      "description": "Not given for a new revision (refused)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "add_drawing_revision",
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
| `add_drawing_revision` | `drawing`, `description` (needed), `letter` (the one after the latest: A, B, … without I, O, Q, then AA), `date` (`YYYY-MM-DD`; today's), `author`; `revision` is refused | `revision`; undo step `Add revision A to Drawing1` |
