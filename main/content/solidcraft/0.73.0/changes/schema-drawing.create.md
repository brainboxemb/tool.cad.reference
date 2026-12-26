{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.create.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.create.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/DrawingReplyKind ` | See value pair 1 | See value pair 1 |
| ` /properties/reply ` | **Not present** | `` {"$ref": "#/$defs/DrawingReplyKind", "description": "What to return: `full`, as `drawing.inspect`, or `short`, the drawing's id and name and\neach sheet's id, name and view count. Default: full."} `` |
| ` /properties/text_height ` | **Not present** | ` {"description": "The height its dimension texts are set at, in millimetres (the template's when not given).", "format": "double", "type": "number"} ` |

#### Value pair 1: ` /$defs/DrawingReplyKind `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "How creating or opening a drawing replies.",
  "oneOf": [
    {
      "const": "full",
      "description": "The whole drawing inspection.",
      "type": "string"
    },
    {
      "const": "short",
      "description": "The drawing and sheet identities, with view counts.",
      "type": "string"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
