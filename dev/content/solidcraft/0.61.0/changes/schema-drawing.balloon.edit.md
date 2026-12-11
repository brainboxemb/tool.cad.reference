{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.balloon.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-drawing.balloon.edit.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.balloon.edit.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/BalloonSet/description ` | `` "What `drawing.balloon.edit` changes, each only when given. What a balloon points at isn't one\nof them: to number another part, add a new one." `` | `` "What `drawing.balloon.edit` changes, each only when given. The part a balloon numbers stays: to\nnumber another part, add a new one." `` |
| ` /$defs/BalloonSet/properties/along ` | **Not present** | `` {"description": "Where its arrow ends along its edge (0 to 1), or `null` for the edge's middle.", "format": "double", "type": ["number", "null"]} `` |
| ` /$defs/BalloonSet/properties/tip ` | See value pair 3 | See value pair 3 |

#### Value pair 3: ` /$defs/BalloonSet/properties/tip `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "Manual arrow tip position on paper, in millimetres from its view's centre, or `null` to\nreturn the arrow tip to its edge.",
  "items": {
    "format": "double",
    "type": "number"
  },
  "maxItems": 2,
  "minItems": 2,
  "type": [
    "array",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
