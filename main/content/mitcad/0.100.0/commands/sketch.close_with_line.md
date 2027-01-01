{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.close_with_line",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.close_with_line.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.close_with_line.json)

Sketch repair for imported outlines

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.close_with_line.json)

## Native command JSON Schema

Close with a Line: the two loose ends of the open outline a curve is in joined by a new line (ends that meet are only joined). Refused in words: a closed outline, one with more than two loose ends, a single line. Result: repair \{line, gap, before, after\}. Its reference: model\_reference \{"command": "sketch.close\_with\_line"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.close_with_line" ` | Yes |  |  |
| ` curve ` | ` string ` | Yes | A curve of the open outline (c\<n\>) |  |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.close_with_line",
    "curve": "c4",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Close with a Line: the two loose ends of the open outline a curve is in joined by a new line (ends that meet are only joined). Refused in words: a closed outline, one with more than two loose ends, a single line. Result: repair {line, gap, before, after}. Its reference: model_reference {\"command\": \"sketch.close_with_line\"}.",
  "examples": [
    {
      "cmd": "sketch.close_with_line",
      "curve": "c4",
      "sketch": "F1"
    }
  ],
  "oneOf": [
    {
      "required": [
        "sketch"
      ]
    },
    {
      "required": [
        "drawing_sketch"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.close_with_line"
    },
    "curve": {
      "description": "A curve of the open outline (c<n>)",
      "type": "string"
    },
    "drawing_sketch": {
      "additionalProperties": false,
      "description": "In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing_sketch, not both",
      "properties": {
        "drawing": {
          "description": "The drawing by uid or name",
          "type": "string"
        },
        "sketch": {
          "description": "The sketch's number in the view (the add_drawing_sketch result's sketch)",
          "minimum": 1,
          "type": "integer"
        },
        "view": {
          "description": "The view's number on the drawing",
          "minimum": 1,
          "type": "integer"
        }
      },
      "required": [
        "drawing",
        "view",
        "sketch"
      ],
      "type": "object"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid); give either sketch or drawing_sketch, not both",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "curve"
  ],
  "title": "sketch.close_with_line",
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

Sketch repair for imported outlines

| Command | Fields | What it does |
|---|---|---|
| `sketch.close_with_line` | `curve` | the two loose ends of the open outline `curve` is in joined by a new line; ends that meet already are only joined. Refused in words: a closed outline, an outline with more than two loose ends, a single line |

## Sketch repair for imported outlines

**Answers.** Every repair is worked out on a copy first: when it would
change nothing the design stays as it is, with no undo step, and the
answer has `changed` false and `made` `[]`. Otherwise it is one undo step
(`Join Open Ends in Sketch1`, `Close with a Line in …`, `Remove
Duplicates in …`, `Merge Regions in …`, `Fit to Lines and Arcs in …`,
`Check Sketch in …`, `Clean Up in …`) with the editing commands' fields
and `changed` true. `repair` holds what it did:

- `sketch.close_with_line`: `line`, `gap`;
