{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_measurement_color",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_measurement_color.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_measurement_color.json)

Measurement objects

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_measurement_color.json)

## Native command JSON Schema

Sets a measurement's color. Its reference: model\_reference \{"command": "set\_measurement\_color"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_measurement_color" ` | Yes |  |  |
| ` color ` | ` string ` | Yes | #rrggbb, or auto (the automatic color) |  |
| ` name ` | ` string ` | Yes | The annotation (measurement) by its name (Distance1) | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_measurement_color",
    "color": "#ff8000",
    "name": "Distance1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets a measurement's color. Its reference: model_reference {\"command\": \"set_measurement_color\"}.",
  "examples": [
    {
      "cmd": "set_measurement_color",
      "color": "#ff8000",
      "name": "Distance1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_measurement_color"
    },
    "color": {
      "description": "#rrggbb, or auto (the automatic color)",
      "type": "string"
    },
    "name": {
      "description": "The annotation (measurement) by its name (Distance1)",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name",
    "color"
  ],
  "title": "set_measurement_color",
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
| `set_measurement_color` | `name`, `color` (`#rrggbb` or `auto`, any case; stored in lower case) | undo step `Colour of Distance1` unless nothing changes |
