{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "remove_flow_data",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/remove_flow_data.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/remove_flow_data.json)

Flow data of components

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/remove_flow_data.json)

## Native command JSON Schema

Removes the flow data of a component, with the sources no other block names. One undo step that recomputes nothing. Result: component. Its reference: model\_reference \{"command": "remove\_flow\_data"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "remove_flow_data" ` | Yes |  |  |
| ` component ` | ` string ` | No | The component, by uid or name; the design's root when left out |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "remove_flow_data",
    "component": "C2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Removes the flow data of a component, with the sources no other block names. One undo step that recomputes nothing. Result: component. Its reference: model_reference {\"command\": \"remove_flow_data\"}.",
  "examples": [
    {
      "cmd": "remove_flow_data",
      "component": "C2"
    }
  ],
  "properties": {
    "cmd": {
      "const": "remove_flow_data"
    },
    "component": {
      "description": "The component, by uid or name; the design's root when left out",
      "type": "string"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "remove_flow_data",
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

Flow data of components

| Command | Fields | Effect |
|---|---|---|
| `remove_flow_data` | `component` | removes the block with the sources that no other block names; undo step `Remove Flow Data of Pump`; result `component` |
