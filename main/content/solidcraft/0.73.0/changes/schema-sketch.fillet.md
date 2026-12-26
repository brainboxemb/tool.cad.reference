{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.fillet — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sketch.fillet.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.fillet.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/Point2 ` | See value pair 1 | See value pair 1 |
| ` /properties/at ` | **Not present** | ` {"$ref": "#/$defs/Point2", "description": "Pick on a circle: the side retained when rounding it with a line."} ` |

#### Value pair 1: ` /$defs/Point2 `

**0.61.0**

Not present.

**0.73.0**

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

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/UsedUpLine ` | See value pair 1 | See value pair 1 |
| ` /properties/released ` | **Not present** | `` {"description": "The constraints the sketch had on those lines that went with them, as `{id, kind}`. Left\nout when none did.", "items": true, "type": "array"} `` |
| ` /properties/used_up_lines ` | **Not present** | ` {"description": "The lines whose whole length the radius needed: they were removed, and a smaller radius\nlater does not bring them back. Left out when every line kept a part.", "items": {"$ref": "#/$defs/UsedUpLine"}, "type": "array"} ` |
| ` /properties/warning ` | **Not present** | ` {"description": "Says which lines were removed and what that means for a later radius. Left out when none was.", "type": ["string", "null"]} ` |

#### Value pair 1: ` /$defs/UsedUpLine `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A line a sketch fillet used up: its radius needed the line's whole length, so no stub was\nleft and the line was removed.",
  "properties": {
    "construction": {
      "description": "The construction line left where it was, which the arc stays tangent to. Constraints that\nset the line's direction or held a point on it are now on this one; those holding points\nare in `released` instead when they would stop the sketch from solving or move its geometry.\nLeft out when the arc runs on into a curve that was already tangent to the line at its far\nend: every constraint left on the line then goes.",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "line": {
      "description": "The line that was removed.",
      "type": "string"
    }
  },
  "required": [
    "line"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
