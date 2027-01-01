{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "freeze_datum",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/freeze_datum.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/freeze_datum.json)

Assembly datums and patterns \> Freeze a datum in place

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/freeze_datum.json)

## Native command JSON Schema

Freeze in Place: a construction plane, axis or point that references other components' geometry is fixed where it is now and keeps no reference to them, so it stays when they are deleted. One undo step. Result: feature. Its reference: model\_reference \{"command": "freeze\_datum"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "freeze_datum" ` | Yes |  |  |
| ` feature ` | ` string ` | Yes | The construction plane, axis or point (F4) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "freeze_datum",
    "feature": "F4"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Freeze in Place: a construction plane, axis or point that references other components' geometry is fixed where it is now and keeps no reference to them, so it stays when they are deleted. One undo step. Result: feature. Its reference: model_reference {\"command\": \"freeze_datum\"}.",
  "examples": [
    {
      "cmd": "freeze_datum",
      "feature": "F4"
    }
  ],
  "properties": {
    "cmd": {
      "const": "freeze_datum"
    },
    "feature": {
      "description": "The construction plane, axis or point (F4)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "feature"
  ],
  "title": "freeze_datum",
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

Assembly datums and patterns > Freeze a datum in place

| Command | Fields | Result |
|---|---|---|
| `freeze_datum` | `feature`: a construction plane, axis or point that references other components' geometry | `feature` |

### Assembly datums and patterns > Freeze a datum in place

```json
{"cmd": "freeze_datum", "feature": "F4"}
```
