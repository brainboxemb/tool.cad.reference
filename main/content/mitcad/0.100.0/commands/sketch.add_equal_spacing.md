{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.add_equal_spacing",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.add_equal_spacing.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.add_equal_spacing.json)

Equal spacing in sketches

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.add_equal_spacing.json)

## Native command JSON Schema

Holds anchors equally spaced, with a common spacing dimension when asked. Its reference: model\_reference \{"command": "sketch.add\_equal\_spacing"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` anchors ` | ` array ` of (` string `) | Yes | The points and curves (p\<n\>, c\<n\>) |  |
| ` cmd ` | ` "sketch.add_equal_spacing" ` | Yes |  |  |
| ` mode ` | ` string ` | Yes | What the intervals measure | enum: ` ["horizontal", "vertical", "along", "point_to_point"] ` |
| ` dimension ` | ` boolean ` | No | A common spacing dimension | default: ` false ` |
| ` direction ` | ` string ` | No | along: the line (c\<n\>) |  |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` driven ` | ` boolean ` | No | The dimension only measures | default: ` false ` |
| ` keep_order ` | ` boolean ` | No | Keep the anchors' order | default: ` false ` |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` spacing ` | ` number \| string ` | No | Its value (driving): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` text ` | ` array ` of (` number `) | No | Where its value is shown: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` anchors `

- ` Array item ` — ` string `

### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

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
      "description": "The sketch (a planar sketch's uid); give either sketch or drawing_sketch, not both",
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
    "anchors",
    "mode"
  ],
  "title": "sketch.add_equal_spacing",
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

Equal spacing in sketches

| Command | Fields | Notes |
|---|---|---|
| `sketch.add_equal_spacing` | `sketch`, `anchors`, `mode`, `direction` (a line, for `along` only), `keep_order` (default false), `dimension` (default false), `spacing` (a value), `driven` (default false), `text` [x, y] (where the dimension's value is shown) | the constraint and, with `dimension`, `spacing` or `driven`, its common spacing dimension (driven with `driven`; else driving, with `spacing` or the mean of the current intervals), in one undo step `Equal Spacing in Sketch1`; result as other edits, `made` [the constraint's id]. Refused with nothing changed when it or its dimension is implied by the others, even in part, or contradicts them |

## Equal spacing in sketches

```json
{"cmd": "sketch.add_equal_spacing", "sketch": "F1", "anchors": ["p1", "p2", "p3"], "mode": "horizontal", "spacing": 10}
{"cmd": "sketch.edit_equal_spacing", "sketch": "F1", "constraint": "k7", "mode": "vertical"}
```

In the definition:
