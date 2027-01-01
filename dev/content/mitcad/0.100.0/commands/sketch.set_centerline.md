{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.set_centerline",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.set_centerline.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.set_centerline.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.set_centerline.json)

## Native command JSON Schema

Makes lines center lines or not. Its reference: model\_reference \{"command": "sketch.set\_centerline"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.set_centerline" ` | Yes |  |  |
| ` lines ` | ` array ` of (` string `) | Yes | The lines (c\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` centerline ` | ` boolean ` | No | Center lines | default: ` true ` |


### Structure: ` lines `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.set_centerline",
    "lines": [
      "c3"
    ],
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes lines center lines or not. Its reference: model_reference {\"command\": \"sketch.set_centerline\"}.",
  "examples": [
    {
      "cmd": "sketch.set_centerline",
      "lines": [
        "c3"
      ],
      "sketch": "F1"
    }
  ],
  "properties": {
    "centerline": {
      "default": true,
      "description": "Center lines",
      "type": "boolean"
    },
    "cmd": {
      "const": "sketch.set_centerline"
    },
    "lines": {
      "description": "The lines (c<n>)",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    "lines"
  ],
  "title": "sketch.set_centerline",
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
| `sketch.set_centerline` | `lines`, `centerline` (default true) | makes the lines centre lines or not |
