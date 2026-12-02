{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "set_view_show",
  "type": "reference",
  "url": "/mitcad/0.79.0/commands/set_view_show.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.79.0/commands/set_view_show.json)

View › Show of the whole design

[Schema-only JSON](../../../../mitcad/0.79.0/schemas/set_view_show.json)

## Native command JSON Schema

View \> Show of the whole design: shows or hides every origin, construction feature or sketch whatever their own light bulbs say; a kind left out stays as it is. Its reference: model\_reference \{"command": "set\_view\_show"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_view_show" ` | Yes |  |  |
| ` construction ` | ` boolean ` | No | Construction planes, axes and points |  |
| ` origins ` | ` boolean ` | No | The design's origin and the joint origins |  |
| ` sketches ` | ` boolean ` | No | Sketches |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_view_show",
    "sketches": false
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "View > Show of the whole design: shows or hides every origin, construction feature or sketch whatever their own light bulbs say; a kind left out stays as it is. Its reference: model_reference {\"command\": \"set_view_show\"}.",
  "examples": [
    {
      "cmd": "set_view_show",
      "sketches": false
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_view_show"
    },
    "construction": {
      "description": "Construction planes, axes and points",
      "type": "boolean"
    },
    "origins": {
      "description": "The design's origin and the joint origins",
      "type": "boolean"
    },
    "sketches": {
      "description": "Sketches",
      "type": "boolean"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "set_view_show",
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

View › Show of the whole design

| Command | Fields | Result |
|---|---|---|
| `set_view_show` | `origins`, `construction`, `sketches` (each optional: true shows that kind, false hides it, left out keeps it; at least one) | undo step `Hide All Construction` / `Show All Sketches` (several joined by `, `) unless nothing changes; nothing recomputed |
