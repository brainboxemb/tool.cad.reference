{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.circular_pattern",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.circular_pattern.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.circular_pattern.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.circular_pattern.json)

## Native command JSON Schema

Copies turned about a center. Result: constraints (the pattern's id). Its reference: model\_reference \{"command": "sketch.circular\_pattern"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` center ` | ` string ` \| ` array ` of (` number \| string `) | Yes | The center: an existing point, or a new point (fixed when its coordinates are numbers, held by dimensions when one is an expression): an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` cmd ` | ` "sketch.circular_pattern" ` | Yes |  |  |
| ` count ` | ` integer ` | Yes | Instances turned about the center, the originals included; at least 2 without radial rows | minimum: ` 1 `; maximum: ` 1000 ` |
| ` entities ` | ` array ` of (` string `) | Yes | The originals (p\<n\>, c\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` angle ` | ` number \| string ` | No | The angle; default a full turn; negative: clockwise: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` radial_count ` | ` integer ` | No | Rows outward along each turned direction, the first row included | default: ` 1 `; minimum: ` 1 ` |
| ` radial_spacing ` | ` number \| string ` | No | The distance between radial rows (positive), along the line from the center through the middle of the originals; needed for more than one row: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` symmetric ` | ` boolean ` | No | The originals in the middle of an odd count, the others turned to both sides over the angle in all | default: ` false ` |


### Structure: ` center `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number \| string `

### Structure: ` entities `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "center": [
      "w/2",
      0
    ],
    "cmd": "sketch.circular_pattern",
    "count": 6,
    "entities": [
      "c5"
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
  "description": "Copies turned about a center. Result: constraints (the pattern's id). Its reference: model_reference {\"command\": \"sketch.circular_pattern\"}.",
  "examples": [
    {
      "center": [
        "w/2",
        0
      ],
      "cmd": "sketch.circular_pattern",
      "count": 6,
      "entities": [
        "c5"
      ],
      "sketch": "F1"
    }
  ],
  "properties": {
    "angle": {
      "description": "The angle; default a full turn; negative: clockwise: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "center": {
      "description": "The center: an existing point, or a new point (fixed when its coordinates are numbers, held by dimensions when one is an expression): an existing point \"p<n>\", or [x, y] for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
      "oneOf": [
        {
          "pattern": "^p[0-9]+$",
          "type": "string"
        },
        {
          "items": {
            "type": [
              "number",
              "string"
            ]
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      ]
    },
    "cmd": {
      "const": "sketch.circular_pattern"
    },
    "count": {
      "description": "Instances turned about the center, the originals included; at least 2 without radial rows",
      "maximum": 1000,
      "minimum": 1,
      "type": "integer"
    },
    "entities": {
      "description": "The originals (p<n>, c<n>)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "radial_count": {
      "default": 1,
      "description": "Rows outward along each turned direction, the first row included",
      "minimum": 1,
      "type": "integer"
    },
    "radial_spacing": {
      "description": "The distance between radial rows (positive), along the line from the center through the middle of the originals; needed for more than one row: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "symmetric": {
      "default": false,
      "description": "The originals in the middle of an odd count, the others turned to both sides over the angle in all",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "entities",
    "center",
    "count"
  ],
  "title": "sketch.circular_pattern",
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
| `sketch.circular_pattern` | `entities`, `center` (point input; a new point is fixed, or, with a coordinate written as an expression, held by signed dimensions from the origin in both coordinates so that it follows the parameters), `count` (originals included), `angle` (value, default a full turn; negative: clockwise), `symmetric` (bool, default false: the originals are the middle instance of an odd `count`, the others turned to both sides, over `angle` in all), `radial_count` (default 1: rows outward along each turned direction, the first row included) and `radial_spacing` (value, positive, needed for more than one row: the distance between rows along the line from `center` through the middle of the originals' points) | a `patterns` record (see [Sketch patterns](#sketch-patterns)); 2 to 1000 instances in all (`count` times `radial_count`); radial rows need the originals' middle away from the centre; result `constraints` [the pattern's id] |

## 3D sketch coordinates as expressions

**Planar position fields.** A field that is only read once cannot follow
parameters, and a text in it is refused in words: `sketch.move`'s `by`
(`"by" of a move is read once, so it cannot follow parameters: give
numbers`), `from`, `to` and `rotate`'s `center` (`… give numbers or an
existing point`), and `sketch.scale`'s `center`. A circular pattern's
`center` (`sketch.circular_pattern`, `sketch.edit_pattern`) is a point of
the sketch: written with an expression, the new centre point is held by
signed `horizontal_distance` and `vertical_distance` dimensions from the
origin in both coordinates (a number coordinate as a length of its own,
`"0 mm"`) instead of being fixed, so that the pattern follows the
parameters:

```json
{"cmd": "sketch.circular_pattern", "sketch": "F1", "entities": ["c1"], "center": ["w/2", 0], "count": 6}
```

Code: the planar fields in `core/model-api/src/sketch.rs`. Tests:
`core/model-tests/sketch-points/src/sketch_expression_points_1912_tests.rs`.

### Sketch commands > Sketch patterns

`sketch.circular_pattern` and `sketch.rectangular_pattern` add a
`patterns` record (its stored form, the solve's bindings, skipped
instances and freed patterns: [sketch](#sketch), `patterns`), and
`sketch.edit_pattern` changes one; the copies follow the originals and
add no degrees of freedom.

```json
{"cmd": "sketch.circular_pattern", "sketch": "F1", "entities": ["c1"], "center": ["w/2", 0], "count": 6}
```
