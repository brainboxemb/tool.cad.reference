{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_operation_move",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/cam_operation_move.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/cam_operation_move.json)

CAM: setups, operations and machines \> CAM setup and operation commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/cam_operation_move.json)

## Native command JSON Schema

Moves a CAM operation in its setup's order, or into another setup. Into another setup a turning operation that follows a points profile leaves it behind and follows none. Result: needs\_picks (its name then, to choose its geometry; else empty). Its reference: model\_reference \{"command": "cam\_operation\_move"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_operation_move" ` | Yes |  |  |
| ` index ` | ` integer ` | Yes | Its place in the setup's order, from 0 | minimum: ` 0 ` |
| ` operation ` | ` integer ` | Yes | The operation's id | minimum: ` 0 ` |
| ` setup ` | ` integer \| string ` | No | Another setup to move it into; its own when left out: its id (a number) or its name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_operation_move",
    "index": 0,
    "operation": 4
  },
  {
    "cmd": "cam_operation_move",
    "index": 1,
    "operation": 4,
    "setup": 2
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves a CAM operation in its setup's order, or into another setup. Into another setup a turning operation that follows a points profile leaves it behind and follows none. Result: needs_picks (its name then, to choose its geometry; else empty). Its reference: model_reference {\"command\": \"cam_operation_move\"}.",
  "examples": [
    {
      "cmd": "cam_operation_move",
      "index": 0,
      "operation": 4
    },
    {
      "cmd": "cam_operation_move",
      "index": 1,
      "operation": 4,
      "setup": 2
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_operation_move"
    },
    "index": {
      "description": "Its place in the setup's order, from 0",
      "minimum": 0,
      "type": "integer"
    },
    "operation": {
      "description": "The operation's id",
      "minimum": 0,
      "type": "integer"
    },
    "setup": {
      "description": "Another setup to move it into; its own when left out: its id (a number) or its name",
      "type": [
        "integer",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "operation",
    "index"
  ],
  "title": "cam_operation_move",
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
| `cam_operation_move` | `operation`, `index`, `setup` (another setup to move it into) | `{"needs_picks": [name]}`: the operation when it left its [points profile](#operations-that-follow-a-points-profile) behind in the other setup, else empty; undo `Move CAM Operation`. Refused: a move that splits a toolpath pattern's run |

### CAM: points profiles for turning > Operations that follow a points profile

Turn Roughing and Turn Finishing take `turning.profile` (a profile's id;
the model's section when left out). The operation follows the profile on
its side (`outside` or `inside`) with the setup's stock and its own
limits, allowances and plunge, as it follows the model:

- **In another setup** the operation follows no profile: the ids are each
  setup's own, and another profile may have the same one there.
  `cam_operation_move`, `cam_operations_paste` and
  `cam_operation_duplicate` into another setup leave `turning.profile`
  out, and the first two name the operation in `needs_picks`, to choose
  its geometry; until then it follows the model. Its other values stay. A
  setup pasted whole (`cam_setup_paste`) brings its profiles, and its
  operations keep following them.

### CAM: manual G-code > Manual G-code in a lathe setup

- **Places:** `cam_operation_delete`, and `cam_operation_move` into
  another setup, leave the operation's blocks after the operation before
  it (left out when it was the first); a move within the setup takes them
  along. A suppressed operation's blocks stay where it would be.
