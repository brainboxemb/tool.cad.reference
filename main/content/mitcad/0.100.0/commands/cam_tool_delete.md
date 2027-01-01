{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_tool_delete",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/cam_tool_delete.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/cam_tool_delete.json)

CAM: posts, machines and tool libraries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/cam_tool_delete.json)

## Native command JSON Schema

Deletes a tool from a machine's tool library. Its reference: model\_reference \{"command": "cam\_tool\_delete"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_tool_delete" ` | Yes |  |  |
| ` machine ` | ` string ` | Yes | The machine's id | minLength: ` 1 ` |
| ` number ` | ` integer ` | Yes | The tool's number | minimum: ` 0 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_tool_delete",
    "machine": "router",
    "number": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a tool from a machine's tool library. Its reference: model_reference {\"command\": \"cam_tool_delete\"}.",
  "examples": [
    {
      "cmd": "cam_tool_delete",
      "machine": "router",
      "number": 1
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_tool_delete"
    },
    "machine": {
      "description": "The machine's id",
      "minLength": 1,
      "type": "string"
    },
    "number": {
      "description": "The tool's number",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "machine",
    "number"
  ],
  "title": "cam_tool_delete",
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
| `cam_tool_delete` | `machine`, `number` | `{}`; undo `Delete CAM Tool` |
