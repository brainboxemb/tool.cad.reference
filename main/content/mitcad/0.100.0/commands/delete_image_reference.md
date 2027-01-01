{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_image_reference",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_image_reference.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_image_reference.json)

Image references

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_image_reference.json)

## Native command JSON Schema

Deletes an image reference. Its reference: model\_reference \{"command": "delete\_image\_reference"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_image_reference" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The image reference by its name (Image1) | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_image_reference",
    "name": "Image1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes an image reference. Its reference: model_reference {\"command\": \"delete_image_reference\"}.",
  "examples": [
    {
      "cmd": "delete_image_reference",
      "name": "Image1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_image_reference"
    },
    "name": {
      "description": "The image reference by its name (Image1)",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "delete_image_reference",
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
| `delete_image_reference` | `name` | undo step `Delete Image1` |
