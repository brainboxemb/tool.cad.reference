{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "cam_operation_duplicate",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/cam_operation_duplicate.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/cam_operation_duplicate.json)

CAM: setups, operations and machines

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/cam_operation_duplicate.json)

## Native command JSON Schema

Copies a CAM operation with its values and references right after it in its setup, named with the next free number (" (2)", " (3)"…) and not generated yet. Result: operation (the copy's id). Its reference: model\_reference \{"command": "cam\_operation\_duplicate"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_operation_duplicate" ` | Yes |  |  |
| ` operation ` | ` integer ` | Yes | The operation's id | minimum: ` 0 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_operation_duplicate",
    "operation": 4
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Copies a CAM operation with its values and references right after it in its setup, named with the next free number (\" (2)\", \" (3)\"…) and not generated yet. Result: operation (the copy's id). Its reference: model_reference {\"command\": \"cam_operation_duplicate\"}.",
  "examples": [
    {
      "cmd": "cam_operation_duplicate",
      "operation": 4
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_operation_duplicate"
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
  "title": "cam_operation_duplicate",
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
| `cam_operation_duplicate` | `operation` | `{"operation": id}`: a copy right after it, named with the next free number, not generated yet; undo `Duplicate CAM Operation` ([its section](commands.md#cam-duplicate-an-operation-mitcad3019)) |

## CAM: Duplicate an operation

`cam_operation_duplicate` `{operation}` → `{"operation": id}` puts a copy
of an operation right after it in its setup, to change and use again:

- The copy keeps every saved value and reference of the operation (kind,
  tool, inputs, depths, heights, speeds and feeds, stepover, stock to
  leave, direction, entry, tabs, lead, suppressed, a rest machining's
  source) and gets a new id. Editing either leaves the other as it is.

- Its name is the operation's with the next number no operation of the
  design has: " (2)", " (3)" when " (2)" is taken (compared without
  case). A copy of a copy numbers from the same name: duplicating
  `Contour 1 (2)` gives `Contour 1 (3)`. Duplicating `Contour 1` twice
  gives the order `Contour 1`, `Contour 1 (3)`, `Contour 1 (2)`,
  `Contour 2`.

- It is not generated yet (`not_generated`) until the next
  `cam_generate`, which computes it from its own values.

- One undo step, `Duplicate CAM Operation`, takes the copy away.

- A manual G-code block placed after the operation stays after it, so it
  comes before the copy.

- Refused, the setup unchanged: an operation the design does not have
  ("There is no such CAM operation."), and a setup that already has its
  most operations ("A setup has at most 256 operations.").
