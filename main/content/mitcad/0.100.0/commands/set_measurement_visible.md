{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_measurement_visible",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_measurement_visible.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_measurement_visible.json)

Measurement objects

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_measurement_visible.json)

## Native command JSON Schema

Shows or hides a measurement (its light bulb). Its reference: model\_reference \{"command": "set\_measurement\_visible"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_measurement_visible" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The annotation (measurement) by its name (Distance1) | minLength: ` 1 ` |
| ` visible ` | ` boolean ` | Yes |  |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_measurement_visible",
    "name": "Distance1",
    "visible": false
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Shows or hides a measurement (its light bulb). Its reference: model_reference {\"command\": \"set_measurement_visible\"}.",
  "examples": [
    {
      "cmd": "set_measurement_visible",
      "name": "Distance1",
      "visible": false
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_measurement_visible"
    },
    "name": {
      "description": "The annotation (measurement) by its name (Distance1)",
      "minLength": 1,
      "type": "string"
    },
    "visible": {
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "name",
    "visible"
  ],
  "title": "set_measurement_visible",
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

Measurement objects

| Command | Fields | Result |
|---|---|---|
| `set_measurement_visible` | `name`, `visible` | undo step `Show Distance1` / `Hide Distance1` unless nothing changes |

### Visibility and display > The eyes of a component's folders

- `annotations`: the root's Annotations folder in the Browser, which holds
  all the design's annotations (the `annotations` query's). Hidden, the
  application draws none of them in the view and none can be picked
  there; each one's own light bulb (`set_measurement_visible`,
  `edit_annotation`'s `visible`) stays as it is and can still be changed,
  and the `annotations` query lists them with their own `visible`. A
  drawing brings in the annotations by their own light bulbs
  (`drawing_model_items`), as a hidden Bodies folder leaves a drawing's
  bodies as they are. Kept in the file as `"display": {"folders": {"C0":
  {"annotations": true}}}`.
