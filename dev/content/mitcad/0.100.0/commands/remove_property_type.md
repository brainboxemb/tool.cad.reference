{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "remove_property_type",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/remove_property_type.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/remove_property_type.json)

Properties

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/remove_property_type.json)

## Native command JSON Schema

Removes an own property type. Result: converted (how many properties keep their values under its base type). Its reference: model\_reference \{"command": "remove\_property\_type"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "remove_property_type" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The type |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "remove_property_type",
    "name": "Finish"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Removes an own property type. Result: converted (how many properties keep their values under its base type). Its reference: model_reference {\"command\": \"remove_property_type\"}.",
  "examples": [
    {
      "cmd": "remove_property_type",
      "name": "Finish"
    }
  ],
  "properties": {
    "cmd": {
      "const": "remove_property_type"
    },
    "name": {
      "description": "The type",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "remove_property_type",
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

Properties

| Command | Fields | Result |
|---|---|---|
| `remove_property_type` | `name` | `converted`: how many properties keep their values under its base type |

## Optimize Design: unused resources

- The single-item deletes (`delete_appearance`, `delete_material`,
  `delete_print_profile`, `remove_sketch_block`, `remove_property_type`,
  `cam_machine_delete`, `cam_my_post_delete`, `delete_parameter`,
  `delete_table`) keep their own refusals.
