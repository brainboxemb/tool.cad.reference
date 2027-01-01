{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_center_of_mass_visible",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_center_of_mass_visible.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_center_of_mass_visible.json)

Center of Mass

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_center_of_mass_visible.json)

## Native command JSON Schema

Shows or hides the Center of Mass marker. Its reference: model\_reference \{"command": "set\_center\_of\_mass\_visible"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_center_of_mass_visible" ` | Yes |  |  |
| ` visible ` | ` boolean ` | Yes | Shown or hidden |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_center_of_mass_visible",
    "visible": false
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Shows or hides the Center of Mass marker. Its reference: model_reference {\"command\": \"set_center_of_mass_visible\"}.",
  "examples": [
    {
      "cmd": "set_center_of_mass_visible",
      "visible": false
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_center_of_mass_visible"
    },
    "visible": {
      "description": "Shown or hidden",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "visible"
  ],
  "title": "set_center_of_mass_visible",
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

Center of Mass

| Command | Fields | Result |
|---|---|---|
| `set_center_of_mass_visible` | `visible` | undo step `Show Center of Mass` / `Hide Center of Mass` unless nothing changes; refused without a marker (`the design has no Center of Mass marker`) |
