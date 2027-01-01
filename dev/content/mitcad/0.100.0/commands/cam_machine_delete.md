{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_machine_delete",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/cam_machine_delete.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/cam_machine_delete.json)

CAM: posts, machines and tool libraries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/cam_machine_delete.json)

## Native command JSON Schema

Deletes one of the design's machines; refused while a setup uses it. Its reference: model\_reference \{"command": "cam\_machine\_delete"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_machine_delete" ` | Yes |  |  |
| ` machine ` | ` string ` | Yes | The machine's id | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_machine_delete",
    "machine": "router"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes one of the design's machines; refused while a setup uses it. Its reference: model_reference {\"command\": \"cam_machine_delete\"}.",
  "examples": [
    {
      "cmd": "cam_machine_delete",
      "machine": "router"
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_machine_delete"
    },
    "machine": {
      "description": "The machine's id",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "machine"
  ],
  "title": "cam_machine_delete",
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
| `cam_machine_delete` | `machine` | `{}`; undo `Delete CAM Machine`. Refused while a setup uses it |

## Optimize Design: unused resources

- The single-item deletes (`delete_appearance`, `delete_material`,
  `delete_print_profile`, `remove_sketch_block`, `remove_property_type`,
  `cam_machine_delete`, `cam_my_post_delete`, `delete_parameter`,
  `delete_table`) keep their own refusals.
