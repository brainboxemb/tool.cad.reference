{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.open — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.open.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.open.md)

## Input: introduced

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.61.0**

```json
null
```

**0.73.0**

```json
{
  "$defs": {
    "DrawingReplyKind": {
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
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Open one of the design's drawings.",
  "properties": {
    "drawing": {
      "description": "Its id (`drawing.list`), or a name only one drawing has.",
      "type": "string"
    },
    "reply": {
      "$ref": "#/$defs/DrawingReplyKind",
      "description": "What to return: `full`, as `drawing.inspect`, or `short`, the drawing's id and name and\neach sheet's id, name and view count. Default: full."
    }
  },
  "required": [
    "drawing"
  ],
  "title": "DrawingOpenParams",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
