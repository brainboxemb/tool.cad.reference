{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "sketch.insert_svg — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-sketch.insert_svg.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.insert_svg.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/flip_x ` | See value pair 1 | See value pair 1 |
| ` /properties/flip_y ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /properties/flip_x `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "default": null,
  "description": "SVG only. `true` mirrors the drawing left to right about the anchor (the file's origin\nwith `align` \"origin\", or the drawing's or sheet's middle with `align` \"center\"), before\n`angle` turns it. Text keeps readable letters at its mirrored position, with a warning.\nDefault: false.",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 2: ` /properties/flip_y `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "default": null,
  "description": "SVG only. `true` mirrors the drawing top to bottom about the anchor (the file's origin\nwith `align` \"origin\", or the drawing's or sheet's middle with `align` \"center\"), before\n`angle` turns it. Text keeps readable letters at its mirrored position, with a warning.\nWith `flip_x` too, the drawing turns 180 degrees (including its text). Default: false.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/text_sketch ` | **Not present** | `` {"description": "With `text_sketch`: the sketch the drawing's text went into. Left out otherwise.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
