{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.set_construction",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.set_construction.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.set_construction.json)

3D sketch commands \> Relations and dimensions of 3D sketches

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.set_construction.json)

## Native command JSON Schema

Makes curves construction curves or ordinary ones. Its reference: model\_reference \{"command": "sketch3d.set\_construction"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.set_construction" ` | Yes |  |  |
| ` curves ` | ` array ` of (` string `) | Yes | The curves (c\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` construction ` | ` boolean ` | No | Construction | default: ` true ` |


### Structure: ` curves `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.set_construction",
    "curves": [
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
  "description": "Makes curves construction curves or ordinary ones. Its reference: model_reference {\"command\": \"sketch3d.set_construction\"}.",
  "examples": [
    {
      "cmd": "sketch3d.set_construction",
      "curves": [
        "c3"
      ],
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch3d.set_construction"
    },
    "construction": {
      "default": true,
      "description": "Construction",
      "type": "boolean"
    },
    "curves": {
      "description": "The curves (c<n>)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "curves"
  ],
  "title": "sketch3d.set_construction",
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

3D sketch commands > Relations and dimensions of 3D sketches

| Command | Fields | Result |
|---|---|---|
| `sketch3d.set_construction` | `curves`, `construction` (default true) | `Construction` |
