{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sketch.move — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sketch.move.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sketch.move.md)

[Current command](../commands/sketch.move.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/z ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/z `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "default": null,
  "description": "How far along the sketch's normal, in mm, within 1 km: in a 3D sketch the moved lines\nand fit-point splines (or their copies) become drawn 3D curves that far off the plane.\nDefault: 0.",
  "format": "double",
  "type": [
    "number",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/Created/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
