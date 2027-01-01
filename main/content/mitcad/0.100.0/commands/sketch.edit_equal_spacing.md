{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.edit_equal_spacing",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.edit_equal_spacing.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.edit_equal_spacing.json)

Equal spacing in sketches

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.edit_equal_spacing.json)

## Native command JSON Schema

Changes an equal spacing. Its reference: model\_reference \{"command": "sketch.edit\_equal\_spacing"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.edit_equal_spacing" ` | Yes |  |  |
| ` constraint ` | ` string ` | Yes | The equal spacing (k\<n\>) |  |
| ` anchors ` | ` array ` of (` string `) | No | Its anchors |  |
| ` direction ` | ` string ` | No | along: the line (c\<n\>) |  |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` keep_order ` | ` boolean ` | No | Keep the anchors' order | default: ` false ` |
| ` mode ` | ` string ` | No | What the intervals measure | enum: ` ["horizontal", "vertical", "along", "point_to_point"] ` |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` anchors `

- ` Array item ` — ` string `

### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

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
    }
  },
  "required": [
    "cmd",
    "constraint"
  ],
  "title": "sketch.edit_equal_spacing",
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
| `sketch.edit_equal_spacing` | `sketch`, `constraint` (`k4`), and any of `anchors`, `mode`, `direction`, `keep_order` | the members, their order, the mode or the direction; what is not given stays (a mode other than `along` drops the direction), a directional spacing is sorted again unless `keep_order`; its dimension stays and keeps driving; undo step `Edit Equal Spacing in Sketch1`; `made` [the constraint's id]. Refused as `sketch.add_equal_spacing` is, and for a constraint that is no equal spacing (`k3 is not an equal spacing`) |

## Equal spacing in sketches

```json
{"cmd": "sketch.add_equal_spacing", "sketch": "F1", "anchors": ["p1", "p2", "p3"], "mode": "horizontal", "spacing": 10}
{"cmd": "sketch.edit_equal_spacing", "sketch": "F1", "constraint": "k7", "mode": "vertical"}
```

In the definition:
