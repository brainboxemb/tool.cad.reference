{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_my_post_delete",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/cam_my_post_delete.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/cam_my_post_delete.json)

CAM: posts, machines and tool libraries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/cam_my_post_delete.json)

## Native command JSON Schema

Deletes one of the design's posts of your own; refused while a machine or a setup writes with it. Its reference: model\_reference \{"command": "cam\_my\_post\_delete"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_my_post_delete" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The post's id | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_my_post_delete",
    "id": "shop-grbl"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes one of the design's posts of your own; refused while a machine or a setup writes with it. Its reference: model_reference {\"command\": \"cam_my_post_delete\"}.",
  "examples": [
    {
      "cmd": "cam_my_post_delete",
      "id": "shop-grbl"
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_my_post_delete"
    },
    "id": {
      "description": "The post's id",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "id"
  ],
  "title": "cam_my_post_delete",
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

CAM: posts, machines and tool libraries

| Command | Fields | Result |
|---|---|---|
| `cam_my_post_delete` | `id` | `{}`; undo `Delete CAM Post`. Refused while a machine or a setup writes with it |

## Optimize Design: unused resources

- The single-item deletes (`delete_appearance`, `delete_material`,
  `delete_print_profile`, `remove_sketch_block`, `remove_property_type`,
  `cam_machine_delete`, `cam_my_post_delete`, `delete_parameter`,
  `delete_table`) keep their own refusals.
