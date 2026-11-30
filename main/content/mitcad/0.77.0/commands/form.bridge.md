{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "form.bridge",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/form.bridge.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/form.bridge.json)

Form: subdivision surfaces from a control cage: \`form\` and \`form.\*\`

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/form.bridge.json)

## Native command JSON Schema

Joins two openings, or two runs of open edges of as many edges each, with a strip of quads. On a symmetric cage the mirror image is bridged too. Result: faces, vertices (the new ones), closed; undo step Bridge in \<Form\>. Its reference: model\_reference \{"command": "form.bridge"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "form.bridge" ` | Yes |  |  |
| ` edges ` | ` array ` of (` array ` of (` integer `)) | Yes | The boundary edges of both sides; the runs they make along the boundary are the two sides |  |
| ` form ` | ` string ` | Yes | The Form (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` loops ` | ` boolean ` | No | Each edge stands for the whole opening it lies on: one edge a side is enough | default: ` false ` |
| ` preview ` | ` boolean ` | No | Nothing changes: the answer has the edited cage and its limit mesh (3 steps), for an editor's drag | default: ` false ` |
| ` segments ` | ` integer ` | No | Rows of quads across the strip | default: ` 1 `; minimum: ` 1 `; maximum: ` 100 ` |


### Structure: ` edges `

- ` Array item ` — ` array ` of (` integer `): An edge: \[a, b\], its two vertices' ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form\_cage lists them); minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` integer `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "form.bridge",
    "edges": [
      [
        9,
        10
      ],
      [
        101,
        102
      ]
    ],
    "form": "F1",
    "loops": true,
    "segments": 2
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Joins two openings, or two runs of open edges of as many edges each, with a strip of quads. On a symmetric cage the mirror image is bridged too. Result: faces, vertices (the new ones), closed; undo step Bridge in <Form>. Its reference: model_reference {\"command\": \"form.bridge\"}.",
  "examples": [
    {
      "cmd": "form.bridge",
      "edges": [
        [
          9,
          10
        ],
        [
          101,
          102
        ]
      ],
      "form": "F1",
      "loops": true,
      "segments": 2
    }
  ],
  "properties": {
    "cmd": {
      "const": "form.bridge"
    },
    "edges": {
      "description": "The boundary edges of both sides; the runs they make along the boundary are the two sides",
      "items": {
        "description": "An edge: [a, b], its two vertices' ids in the whole cage (a negative id is the mirror image of a stored one on a symmetric cage; form_cage lists them)",
        "items": {
          "type": "integer"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "form": {
      "description": "The Form (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "loops": {
      "default": false,
      "description": "Each edge stands for the whole opening it lies on: one edge a side is enough",
      "type": "boolean"
    },
    "preview": {
      "default": false,
      "description": "Nothing changes: the answer has the edited cage and its limit mesh (3 steps), for an editor's drag",
      "type": "boolean"
    },
    "segments": {
      "default": 1,
      "description": "Rows of quads across the strip",
      "maximum": 100,
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "form",
    "edges"
  ],
  "title": "form.bridge",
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

Form: subdivision surfaces from a control cage: `form` and `form.*`

| Command | Fields | Result |
|---|---|---|
| `form.bridge` (mitcad#1941) | `form`, `edges` ([a, b]: boundary edges of both sides), `loops` (default false: each edge stands for the whole opening it lies on, one edge a side is enough), `segments` (rows of quads across, 1 to 100, default 1), `preview` | `faces`, `vertices` (the new ones), `closed`; undo step `Bridge in Form1`. The picked edges make two runs along the boundary (two openings, or two runs of open edges, of as many edges each), joined with a strip of quads: the second side runs the other way along the strip, so that its faces run as the faces beside both sides; two openings are turned to where the joins are shortest; the rows between are straight between the joined vertices. On a symmetric cage the mirror image is bridged too, unless the bridge joins a side with its own mirror image. Refused in words: an edge not on an opening, more or fewer than two runs (`a bridge joins two openings or two runs of open edges: the picked edges make 3 apart`), sides of different lengths or an opening with a run |
