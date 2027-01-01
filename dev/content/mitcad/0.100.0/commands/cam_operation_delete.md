{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_operation_delete",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/cam_operation_delete.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/cam_operation_delete.json)

CAM: setups, operations and machines \> CAM setup and operation commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/cam_operation_delete.json)

## Native command JSON Schema

Deletes a CAM operation. Its reference: model\_reference \{"command": "cam\_operation\_delete"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_operation_delete" ` | Yes |  |  |
| ` operation ` | ` integer ` | Yes | The operation's id | minimum: ` 0 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_operation_delete",
    "operation": 4
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a CAM operation. Its reference: model_reference {\"command\": \"cam_operation_delete\"}.",
  "examples": [
    {
      "cmd": "cam_operation_delete",
      "operation": 4
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_operation_delete"
    },
    "operation": {
      "description": "The operation's id",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "operation"
  ],
  "title": "cam_operation_delete",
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

CAM: setups, operations and machines > CAM setup and operation commands

| Command | Fields | Result |
|---|---|---|
| `cam_operation_delete` | `operation` | `{}`; undo `Delete CAM Operation` |

### CAM: manual G-code > Manual G-code in a lathe setup

- **Places:** `cam_operation_delete`, and `cam_operation_move` into
  another setup, leave the operation's blocks after the operation before
  it (left out when it was the first); a move within the setup takes them
  along. A suppressed operation's blocks stay where it would be.
