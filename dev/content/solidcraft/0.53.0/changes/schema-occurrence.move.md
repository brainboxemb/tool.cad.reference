{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "occurrence.move — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-occurrence.move.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/occurrence.move.md)

[Current command](../commands/occurrence.move.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/Direction3 ` | See value pair 1 | See value pair 1 |
| ` /$defs/MoveTo/properties/axis/anyOf ` | ` [{"$ref": "#/$defs/Point3"}, {"type": "null"}] ` | ` [{"$ref": "#/$defs/Direction3"}, {"type": "null"}] ` |
| ` /properties/axis/$ref ` | ` "#/$defs/Point3" ` | ` "#/$defs/Direction3" ` |
| ` /properties/keep_joints ` | See value pair 4 | See value pair 4 |

#### Value pair 1: ` /$defs/Direction3 `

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

#### Value pair 4: ` /properties/keep_joints `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "default": null,
  "description": "`true` keeps the joints that hold the occurrence (#24112): its rigid joints are changed in\nplace (same names, same partners) to hold it where the move puts it, as `joint.edit`'s\n`translate_world` would. A move by translation only; a joint that is not a plain rigid one\ntoward the fixed parts refuses the move (what the part carries follows it). One undo step.\nDefault: `false` (the joints put it back, `reverted`).",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
