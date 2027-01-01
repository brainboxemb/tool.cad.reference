{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "show_drawing_center_marks",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/show_drawing_center_marks.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/show_drawing_center_marks.json)

Hidden lines and center marks

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/show_drawing_center_marks.json)

## Native command JSON Schema

Show All Center Marks (mitcad#5933): the automatic center marks and centerlines of a view hidden one by one drawn again, one undo step; none hidden changes nothing. Result: drawing, view, shown (how many). Its reference: model\_reference \{"command": "show\_drawing\_center\_marks"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "show_drawing_center_marks" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` view ` | ` integer ` | Yes | The view by its id in the drawing (the drawing query lists them) | minimum: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "show_drawing_center_marks",
    "drawing": "D1",
    "view": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show All Center Marks (mitcad#5933): the automatic center marks and centerlines of a view hidden one by one drawn again, one undo step; none hidden changes nothing. Result: drawing, view, shown (how many). Its reference: model_reference {\"command\": \"show_drawing_center_marks\"}.",
  "examples": [
    {
      "cmd": "show_drawing_center_marks",
      "drawing": "D1",
      "view": 1
    }
  ],
  "properties": {
    "cmd": {
      "const": "show_drawing_center_marks"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "view": {
      "description": "The view by its id in the drawing (the drawing query lists them)",
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "view"
  ],
  "title": "show_drawing_center_marks",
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

Hidden lines and center marks

| Command | Fields | Result |
|---|---|---|
| `show_drawing_center_marks` | `drawing`, `view` | `drawing`, `view`, `shown` (how many); undo step `Show all center marks in view 1 of Drawing1`; none hidden changes nothing |
