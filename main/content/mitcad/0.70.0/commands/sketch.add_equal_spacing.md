{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "sketch.add_equal_spacing",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/sketch.add_equal_spacing.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/sketch.add_equal_spacing.json)

Equal spacing in sketches

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/sketch.add_equal_spacing.json)

## Native command JSON Schema

Holds anchors equally spaced, with a common spacing dimension when asked. Its reference: model\_reference \{"command": "sketch.add\_equal\_spacing"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` anchors ` | ` array ` of (` string `) | Yes | The points and curves (p\<n\>, c\<n\>) |  |
| ` cmd ` | ` "sketch.add_equal_spacing" ` | Yes |  |  |
| ` mode ` | ` string ` | Yes | What the intervals measure | enum: ` ["horizontal", "vertical", "along", "point_to_point"] ` |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` dimension ` | ` boolean ` | No | A common spacing dimension | default: ` false ` |
| ` direction ` | ` string ` | No | along: the line (c\<n\>) |  |
| ` driven ` | ` boolean ` | No | The dimension only measures | default: ` false ` |
| ` keep_order ` | ` boolean ` | No | Keep the anchors' order | default: ` false ` |
| ` spacing ` | ` number \| string ` | No | Its value (driving): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` text ` | ` array ` of (` number `) | No | Where its value is shown: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` anchors `

- ` Array item ` — ` string `

### Structure: ` text `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "anchors": [
      "p1",
      "p2",
      "p3"
    ],
    "cmd": "sketch.add_equal_spacing",
    "mode": "horizontal",
    "sketch": "F1",
    "spacing": 10
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Holds anchors equally spaced, with a common spacing dimension when asked. Its reference: model_reference {\"command\": \"sketch.add_equal_spacing\"}.",
  "examples": [
    {
      "anchors": [
        "p1",
        "p2",
        "p3"
      ],
      "cmd": "sketch.add_equal_spacing",
      "mode": "horizontal",
      "sketch": "F1",
      "spacing": 10
    }
  ],
  "properties": {
    "anchors": {
      "description": "The points and curves (p<n>, c<n>)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "cmd": {
      "const": "sketch.add_equal_spacing"
    },
    "dimension": {
      "default": false,
      "description": "A common spacing dimension",
      "type": "boolean"
    },
    "direction": {
      "description": "along: the line (c<n>)",
      "type": "string"
    },
    "driven": {
      "default": false,
      "description": "The dimension only measures",
      "type": "boolean"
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
    },
    "spacing": {
      "description": "Its value (driving): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "text": {
      "description": "Where its value is shown: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "anchors",
    "mode"
  ],
  "title": "sketch.add_equal_spacing",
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
| `sketch.add_equal_spacing` | `anchors`, `mode`, `direction` (a line, for `along`), `keep_order` (default false), `dimension` (default false), `spacing` (a value), `driven` (default false), `text` [x, y] | the constraint and, with `dimension`, `spacing` or `driven`, its common spacing dimension (driving with `spacing`, else with the mean of the current intervals; driven with `driven`), in one undo step `Equal Spacing in Sketch1`; result as other edits, `made` [the constraint's id] |
