{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_image_reference_visible",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_image_reference_visible.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_image_reference_visible.json)

Image references

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_image_reference_visible.json)

## Native command JSON Schema

Shows or hides an image reference. Its reference: model\_reference \{"command": "set\_image\_reference\_visible"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_image_reference_visible" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The image reference by its name (Image1) | minLength: ` 1 ` |
| ` visible ` | ` boolean ` | Yes |  |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_image_reference_visible",
    "name": "Image1",
    "visible": false
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Shows or hides an image reference. Its reference: model_reference {\"command\": \"set_image_reference_visible\"}.",
  "examples": [
    {
      "cmd": "set_image_reference_visible",
      "name": "Image1",
      "visible": false
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_image_reference_visible"
    },
    "name": {
      "description": "The image reference by its name (Image1)",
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
  "title": "set_image_reference_visible",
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

Image references

| Command | Fields | Result |
|---|---|---|
| `set_image_reference_visible` | `name`, `visible` | undo step `Show Image1` / `Hide Image1` unless nothing changes |
