{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "sketch.edit_equal_spacing",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/sketch.edit_equal_spacing.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/sketch.edit_equal_spacing.json)

Equal spacing in sketches

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/sketch.edit_equal_spacing.json)

## Native command JSON Schema

Changes an equal spacing. Its reference: model\_reference \{"command": "sketch.edit\_equal\_spacing"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.edit_equal_spacing" ` | Yes |  |  |
| ` constraint ` | ` string ` | Yes | The equal spacing (k\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` anchors ` | ` array ` of (` string `) | No | Its anchors |  |
| ` direction ` | ` string ` | No | along: the line (c\<n\>) |  |
| ` keep_order ` | ` boolean ` | No | Keep the anchors' order | default: ` false ` |
| ` mode ` | ` string ` | No | What the intervals measure | enum: ` ["horizontal", "vertical", "along", "point_to_point"] ` |


### Structure: ` anchors `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.edit_equal_spacing",
    "constraint": "k7",
    "mode": "vertical",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes an equal spacing. Its reference: model_reference {\"command\": \"sketch.edit_equal_spacing\"}.",
  "examples": [
    {
      "cmd": "sketch.edit_equal_spacing",
      "constraint": "k7",
      "mode": "vertical",
      "sketch": "F1"
    }
  ],
  "properties": {
    "anchors": {
      "description": "Its anchors",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "cmd": {
      "const": "sketch.edit_equal_spacing"
    },
    "constraint": {
      "description": "The equal spacing (k<n>)",
      "type": "string"
    },
    "direction": {
      "description": "along: the line (c<n>)",
      "type": "string"
    },
    "keep_order": {
      "default": false,
      "description": "Keep the anchors' order",
      "type": "boolean"
    },
    "mode": {
      "description": "What the intervals measure",
      "enum": [
        "horizontal",
        "vertical",
        "along",
        "point_to_point"
      ],
      "type": "string"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "constraint"
  ],
  "title": "sketch.edit_equal_spacing",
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

Equal spacing in sketches

| Command | Fields | Notes |
|---|---|---|
| `sketch.edit_equal_spacing` | `constraint` (`k4`), and any of `anchors`, `mode`, `direction`, `keep_order` | the members, their order, the mode or the direction; what is not given stays, a directional spacing is sorted again unless `keep_order`; its dimension stays and keeps driving; undo step `Edit Equal Spacing in Sketch1` |
