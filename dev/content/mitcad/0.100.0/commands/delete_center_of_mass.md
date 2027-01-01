{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_center_of_mass",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_center_of_mass.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_center_of_mass.json)

Center of Mass

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_center_of_mass.json)

## Native command JSON Schema

Deletes the Center of Mass marker. Its reference: model\_reference \{"command": "delete\_center\_of\_mass"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_center_of_mass" ` | Yes |  |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_center_of_mass"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes the Center of Mass marker. Its reference: model_reference {\"command\": \"delete_center_of_mass\"}.",
  "examples": [
    {
      "cmd": "delete_center_of_mass"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_center_of_mass"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "delete_center_of_mass",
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
| `delete_center_of_mass` | | undo step `Delete Center of Mass`; refused without a marker |
