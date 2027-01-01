{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.add_circle",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.add_circle.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.add_circle.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.add_circle.json)

## Native command JSON Schema

A circle with a fixed center and a diameter dimension. Its reference: model\_reference \{"command": "sketch.add\_circle"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` center ` | ` array ` of (` number `) | Yes | The center, a new fixed point: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` cmd ` | ` "sketch.add_circle" ` | Yes |  |  |
| ` diameter ` | ` number \| string ` | Yes | The diameter: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` center `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "center": [
      0,
      0
    ],
    "cmd": "sketch.add_circle",
    "diameter": 10,
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A circle with a fixed center and a diameter dimension. Its reference: model_reference {\"command\": \"sketch.add_circle\"}.",
  "examples": [
    {
      "center": [
        0,
        0
      ],
      "cmd": "sketch.add_circle",
      "diameter": 10,
      "sketch": "F1"
    }
  ],
  "properties": {
    "center": {
      "description": "The center, a new fixed point: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "sketch.add_circle"
    },
    "diameter": {
      "description": "The diameter: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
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
    "center",
    "diameter"
  ],
  "title": "sketch.add_circle",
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

Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `sketch.add_circle` | `center` [x, y] (a position only: the centre is a new fixed point; `sketch.circle` takes a point id), `diameter` (value) | fixed centre and a diameter dimension; result also `curves`, `region` |
