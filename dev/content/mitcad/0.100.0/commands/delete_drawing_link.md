{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_drawing_link",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_drawing_link.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_drawing_link.json)

Leaders and offsets between a sheet's views \> \`delete\_drawing\_link\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_drawing_link.json)

## Native command JSON Schema

Removes a leader or an offset between a sheet's views (mitcad#5816), one undo step (Delete Linked Leader, Delete Offset); the views stay where they are. Result: drawing, sheet, deleted (its id). Its reference: model\_reference \{"command": "delete\_drawing\_link"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_drawing_link" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` link ` | ` integer ` | Yes | The leader or offset, by its id | minimum: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_drawing_link",
    "drawing": "D1",
    "link": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Removes a leader or an offset between a sheet's views (mitcad#5816), one undo step (Delete Linked Leader, Delete Offset); the views stay where they are. Result: drawing, sheet, deleted (its id). Its reference: model_reference {\"command\": \"delete_drawing_link\"}.",
  "examples": [
    {
      "cmd": "delete_drawing_link",
      "drawing": "D1",
      "link": 1
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_drawing_link"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "link": {
      "description": "The leader or offset, by its id",
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "link"
  ],
  "title": "delete_drawing_link",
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

### `delete_drawing_link`

```json
{"cmd": "delete_drawing_link", "drawing": "D1", "link": 1}
```

Removes it; the views stay where they are. One undo step, `Delete
Linked Leader` or `Delete Offset`. Answer: `drawing`, `sheet`,
`deleted`.
