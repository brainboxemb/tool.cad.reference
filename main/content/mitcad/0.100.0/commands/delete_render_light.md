{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_render_light",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_render_light.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_render_light.json)

Render settings \> Render lights

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_render_light.json)

## Native command JSON Schema

Deletes a light of the render settings. Its reference: model\_reference \{"command": "delete\_render\_light"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_render_light" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The light (light1) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_render_light",
    "id": "light1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a light of the render settings. Its reference: model_reference {\"command\": \"delete_render_light\"}.",
  "examples": [
    {
      "cmd": "delete_render_light",
      "id": "light1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_render_light"
    },
    "id": {
      "description": "The light (light1)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "id"
  ],
  "title": "delete_render_light",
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

Render settings > Render lights

| Command | Fields | Result |
|---|---|---|
| `delete_render_light` | `id` | undo step `Delete Light <name>` |
