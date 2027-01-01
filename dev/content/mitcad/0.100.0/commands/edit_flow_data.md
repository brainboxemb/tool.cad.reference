{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_flow_data",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_flow_data.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_flow_data.json)

Flow data of components

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_flow_data.json)

## Native command JSON Schema

Changes keys of a component's flow data: each key of changes (ends, nodes, closed, positions, paths, junctions, stores) takes the place of the block's own whole, a null takes it out, and what is left out stays. Refused as set\_flow\_data is, and for a component without flow data. One undo step that recomputes nothing. Result: the flow\_data query's answer for the component. Its reference: model\_reference \{"command": "edit\_flow\_data"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_flow_data" ` | Yes |  |  |
| ` changes ` | ` object ` | No | The block's keys with their new values |  |
| ` component ` | ` string ` | No | The component, by uid or name; the design's root when left out |  |
| ` sources ` | ` object ` | No | Where values come from, by an id the block's laws name as source: each an object with text, and url, file, page, date when known. Merged into the design's sources; a null takes one out |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "changes": {
      "ends": {
        "end_a": {
          "bore": 20
        },
        "end_b": {
          "bore": 25
        }
      }
    },
    "cmd": "edit_flow_data",
    "component": "C2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes keys of a component's flow data: each key of changes (ends, nodes, closed, positions, paths, junctions, stores) takes the place of the block's own whole, a null takes it out, and what is left out stays. Refused as set_flow_data is, and for a component without flow data. One undo step that recomputes nothing. Result: the flow_data query's answer for the component. Its reference: model_reference {\"command\": \"edit_flow_data\"}.",
  "examples": [
    {
      "changes": {
        "ends": {
          "end_a": {
            "bore": 20
          },
          "end_b": {
            "bore": 25
          }
        }
      },
      "cmd": "edit_flow_data",
      "component": "C2"
    }
  ],
  "properties": {
    "changes": {
      "description": "The block's keys with their new values",
      "type": "object"
    },
    "cmd": {
      "const": "edit_flow_data"
    },
    "component": {
      "description": "The component, by uid or name; the design's root when left out",
      "type": "string"
    },
    "sources": {
      "additionalProperties": {
        "type": [
          "object",
          "null"
        ]
      },
      "description": "Where values come from, by an id the block's laws name as source: each an object with text, and url, file, page, date when known. Merged into the design's sources; a null takes one out",
      "type": "object"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "edit_flow_data",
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
| `edit_flow_data` | `component`, `changes` (keys of the block with their new values, a null takes a key out), `sources` | changes these keys whole, what is left out stays; undo step `Edit Flow Data of Pump` (none when nothing changes); refused as `set_flow_data` is, and for a component without flow data (`… has no flow data`); result the entry |
