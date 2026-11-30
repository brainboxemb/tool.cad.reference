{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "flex.hang_lock",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/flex.hang_lock.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/flex.hang_lock.json)

Hanging cables

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/flex.hang_lock.json)

## Native command JSON Schema

Locks the hanging item where it rests: an ordinary Flex item again, one undo step. Result: flex, nodes, length, warnings and deviation (mm, the farthest the chain is from the route through the nodes). model\_reference \{"section": "Hanging cables (mitcad#1713)"\}. Its reference: model\_reference \{"command": "flex.hang\_lock"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "flex.hang_lock" ` | Yes |  |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "flex.hang_lock"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Locks the hanging item where it rests: an ordinary Flex item again, one undo step. Result: flex, nodes, length, warnings and deviation (mm, the farthest the chain is from the route through the nodes). model_reference {\"section\": \"Hanging cables (mitcad#1713)\"}. Its reference: model_reference {\"command\": \"flex.hang_lock\"}.",
  "examples": [
    {
      "cmd": "flex.hang_lock"
    }
  ],
  "properties": {
    "cmd": {
      "const": "flex.hang_lock"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "flex.hang_lock",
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

Hanging cables

| Command | Fields | Result |
|---|---|---|
| `flex.hang_lock` | | as the `flex.*` commands (`flex`, `nodes`, `length`, `warnings`) and `deviation` (mm: the farthest the chain is from the route through the nodes); one undo step `Edit Flex1`. Refused (the item still hangs) when the kept nodes are not a valid item or the item is not made whole along them (*Lock* below) |
