{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.rectangular_pattern",
  "type": "reference",
  "url": "/mitcad/0.79.0/commands/sketch.rectangular_pattern.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.79.0/commands/sketch.rectangular_pattern.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.79.0/schemas/sketch.rectangular_pattern.json)

## Native command JSON Schema

Copies in rows and columns. Result: constraints (the pattern's id). Its reference: model\_reference \{"command": "sketch.rectangular\_pattern"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.rectangular_pattern" ` | Yes |  |  |
| ` count ` | ` array ` of (` integer `) | Yes | \[n1, n2\] | minItems: ` 2 `; maxItems: ` 2 ` |
| ` entities ` | ` array ` of (` string `) | Yes | The originals (p\<n\>, c\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` spacing ` | ` array ` of (` number \| string `) | Yes | \[s1, s2\]: values, signed, not zero | minItems: ` 2 `; maxItems: ` 2 ` |
| ` direction ` | ` array ` of (` number `) | No | The first direction | default: ` [1, 0] `; minItems: ` 2 `; maxItems: ` 2 ` |
| ` direction2 ` | ` array ` of (` number `) | No | The second direction, not parallel to the first; default a quarter turn from the first | minItems: ` 2 `; maxItems: ` 2 ` |
| ` symmetric ` | ` array ` of (` boolean `) | No | Per direction: the originals in the middle (an odd count) | minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` count `

- ` Array item ` — ` integer `: minimum: ` 1 `

### Structure: ` direction `

- ` Array item ` — ` number `

### Structure: ` direction2 `

- ` Array item ` — ` number `

### Structure: ` entities `

- ` Array item ` — ` string `

### Structure: ` spacing `

- ` Array item ` — ` number \| string `

### Structure: ` symmetric `

- ` Array item ` — ` boolean `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.rectangular_pattern",
    "count": [
      3,
      2
    ],
    "entities": [
      "c5"
    ],
    "sketch": "F1",
    "spacing": [
      10,
      "pitch"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Copies in rows and columns. Result: constraints (the pattern's id). Its reference: model_reference {\"command\": \"sketch.rectangular_pattern\"}.",
  "examples": [
    {
      "cmd": "sketch.rectangular_pattern",
      "count": [
        3,
        2
      ],
      "entities": [
        "c5"
      ],
      "sketch": "F1",
      "spacing": [
        10,
        "pitch"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.rectangular_pattern"
    },
    "count": {
      "description": "[n1, n2]",
      "items": {
        "minimum": 1,
        "type": "integer"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "direction": {
      "default": [
        1,
        0
      ],
      "description": "The first direction",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "direction2": {
      "description": "The second direction, not parallel to the first; default a quarter turn from the first",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "entities": {
      "description": "The originals (p<n>, c<n>)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "spacing": {
      "description": "[s1, s2]: values, signed, not zero",
      "items": {
        "type": [
          "number",
          "string"
        ]
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "symmetric": {
      "description": "Per direction: the originals in the middle (an odd count)",
      "items": {
        "type": "boolean"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "entities",
    "count",
    "spacing"
  ],
  "title": "sketch.rectangular_pattern",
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

Sketch commands

| Command | Fields | Notes |
|---|---|---|
| `sketch.rectangular_pattern` | `entities`, `direction` (default [1, 0]), `direction2` (the second direction, at any angle to the first but parallel, refused then; left out: a quarter turn counter-clockwise from the first, mitcad#1969), `count` [n1, n2], `spacing` [s1, s2] (values, signed: a negative spacing goes against its direction, mitcad#447; not zero), `symmetric` ([bool, bool], default none: per direction the originals are the middle instance, an odd count, and the copies lie on both sides) | as above |
