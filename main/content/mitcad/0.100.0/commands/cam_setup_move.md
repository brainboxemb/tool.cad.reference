{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_setup_move",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/cam_setup_move.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/cam_setup_move.json)

CAM: setups, operations and machines \> CAM setup and operation commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/cam_setup_move.json)

## Native command JSON Schema

Moves a CAM setup in the order. Its reference: model\_reference \{"command": "cam\_setup\_move"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_setup_move" ` | Yes |  |  |
| ` index ` | ` integer ` | Yes | Its place in the order, from 0 | minimum: ` 0 ` |
| ` setup ` | ` integer \| string ` | Yes | The setup: its id (a number) or its name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_setup_move",
    "index": 0,
    "setup": 2
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves a CAM setup in the order. Its reference: model_reference {\"command\": \"cam_setup_move\"}.",
  "examples": [
    {
      "cmd": "cam_setup_move",
      "index": 0,
      "setup": 2
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_setup_move"
    },
    "index": {
      "description": "Its place in the order, from 0",
      "minimum": 0,
      "type": "integer"
    },
    "setup": {
      "description": "The setup: its id (a number) or its name",
      "type": [
        "integer",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "setup",
    "index"
  ],
  "title": "cam_setup_move",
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
| `cam_setup_move` | `setup`, `index` | `{}`; undo `Move CAM Setup` |
