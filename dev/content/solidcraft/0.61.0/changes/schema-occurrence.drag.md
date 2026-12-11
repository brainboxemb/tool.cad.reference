{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "occurrence.drag — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-occurrence.drag.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/occurrence.drag.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/Direction3 ` | See value pair 1 | See value pair 1 |
| ` /$defs/DragRotate ` | See value pair 2 | See value pair 2 |
| ` /allOf ` | **Not present** | ` [{"anyOf": [{"required": ["at", "point"]}, {"required": ["rotate"]}]}, {"not": {"required": ["rotate", "at"]}}, {"not": {"required": ["rotate", "point"]}}] ` |
| ` /properties/rotate ` | **Not present** | `` {"$ref": "#/$defs/DragRotate", "description": "Turn the placement instead of moving it by `point - at` (Assemble mode's Alt + left\ndrag): by `angle` radians about the world line through `origin` along `axis`. Not with\n`at` and `point`."} `` |
| ` /required ` | ` ["at", "point"] ` | **Not present** |

#### Value pair 1: ` /$defs/Direction3 `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "anyOf": [
    {
      "items": {
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": -1000000000.0,
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "properties": {
        "x": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "y": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "z": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        }
      },
      "required": [
        "x",
        "y",
        "z"
      ],
      "type": "object"
    }
  ],
  "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
}
```

#### Value pair 2: ` /$defs/DragRotate `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "additionalProperties": false,
  "description": "`occurrence.drag`'s `rotate`: a turn about a world line.",
  "properties": {
    "angle": {
      "description": "How far to turn, in radians (right-handed about `axis`).",
      "format": "double",
      "type": "number"
    },
    "axis": {
      "$ref": "#/$defs/Direction3",
      "description": "The line's direction, in world coordinates; its largest component above 1e-9 and below 1e150."
    },
    "origin": {
      "$ref": "#/$defs/Point3",
      "description": "A point on the line turned about, in world coordinates (mm)."
    }
  },
  "required": [
    "origin",
    "axis",
    "angle"
  ],
  "type": "object"
}
```

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/rotate ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/DragTurned"}, {"type": "null"}], "description": "The turn given as `rotate`, when the call turned the placement."} `` |
| ` /properties/translate/description ` | `` "How far they moved, `point - at` (mm)." `` | `` "How far they moved, `point - at` (mm); zero for a turn." `` |

#### Value pair 1: ` /$defs `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "DragTurned": {
    "description": "The turn a drag made, as its reply gives it back.",
    "properties": {
      "angle": {
        "description": "How far it turned, in radians (right-handed about `axis`).",
        "format": "double",
        "type": "number"
      },
      "axis": {
        "description": "The line's direction, in world coordinates.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "origin": {
        "description": "A point on the line turned about, in world coordinates (mm).",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      }
    },
    "required": [
      "origin",
      "axis",
      "angle"
    ],
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
