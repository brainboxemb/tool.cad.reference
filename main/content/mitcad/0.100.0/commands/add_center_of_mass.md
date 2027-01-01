{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_center_of_mass",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_center_of_mass.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_center_of_mass.json)

Center of Mass

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_center_of_mass.json)

## Native command JSON Schema

Adds the Center of Mass marker under Origin. Its reference: model\_reference \{"command": "add\_center\_of\_mass"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_center_of_mass" ` | Yes |  |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_center_of_mass"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds the Center of Mass marker under Origin. Its reference: model_reference {\"command\": \"add_center_of_mass\"}.",
  "examples": [
    {
      "cmd": "add_center_of_mass"
    }
  ],
  "properties": {
    "cmd": {
      "const": "add_center_of_mass"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "add_center_of_mass",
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
| `add_center_of_mass` | | undo step `Add Center of Mass`; a hidden marker is shown (`Show Center of Mass`), a shown one stays as it is (no undo step) |
