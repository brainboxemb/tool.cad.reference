{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "sketch.pattern.rectangular — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-sketch.pattern.rectangular.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/sketch.pattern.rectangular.md)

[Current command](../commands/sketch.pattern.rectangular.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/Direction2 ` | See value pair 1 | See value pair 1 |
| ` /$defs/Point2 ` | See value pair 2 | See value pair 2 |
| ` /properties/dir/$ref ` | ` "#/$defs/Point2" ` | ` "#/$defs/Direction2" ` |
| ` /properties/dir2/anyOf ` | ` [{"$ref": "#/$defs/Point2"}, {"type": "null"}] ` | ` [{"$ref": "#/$defs/Direction2"}, {"type": "null"}] ` |

#### Value pair 1: ` /$defs/Direction2 `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "anyOf": [
    {
      "items": {
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": -1000000000.0,
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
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
        }
      },
      "required": [
        "x",
        "y"
      ],
      "type": "object"
    }
  ],
  "description": "A direction in the sketch: [x, y] or {\"x\", \"y\"}. Only which way it points counts, so it has no unit."
}
```

#### Value pair 2: ` /$defs/Point2 `

**0.52.0**

```json
{
  "anyOf": [
    {
      "items": {
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": -1000000000.0,
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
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
        }
      },
      "required": [
        "x",
        "y"
      ],
      "type": "object"
    }
  ],
  "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
}
```

**0.53.0**

Not present.

Native metadata comparison only; runtime compatibility is not verified.
