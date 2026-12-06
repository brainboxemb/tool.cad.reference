{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "cam_operation_move",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/cam_operation_move.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/cam_operation_move.json)

CAM: setups, operations and machines

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/cam_operation_move.json)

## Native command JSON Schema

Moves a CAM operation in its setup's order, or into another setup. Its reference: model\_reference \{"command": "cam\_operation\_move"\}.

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
  "description": "Moves a CAM operation in its setup's order, or into another setup. Its reference: model_reference {\"command\": \"cam_operation_move\"}.",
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

CAM: setups, operations and machines

| Command | Fields | Result |
|---|---|---|
| `cam_operation_move` | `operation`, `index`, `setup` (another setup to move it into) | `{}`; undo `Move CAM Operation` |

## CAM: manual G-code in a lathe setup

- **In the setup:** `lathe.manual_code`, a list (at most 64) of `{"name"
  ("Manual G-code"), "after" (an operation's id; left out: the program's
  start), "text" (its lines, at most 500 besides blank ones)}`, set with
  `cam_setup_add` and `cam_setup_edit` (`changes.lathe`, which replaces the
  lathe values as a whole) and kept in the design file. Refused: a block
  without code ("The manual G-code Bar pull has no code."), one after an
  operation the setup does not have ("The manual G-code Bar pull follows
  an operation the setup does not have."). `cam_operation_delete`, and
  `cam_operation_move` into another setup, leave the operation's blocks
  after the operation before it (left out when it was the first); a move
  within the setup takes them along. A suppressed operation's blocks stay
  where it would be.
