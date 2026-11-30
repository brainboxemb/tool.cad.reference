{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "drawing.balloon.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-drawing.balloon.add.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/drawing.balloon.add.md)

[Current command](../commands/drawing.balloon.add.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/AtEdge ` | See value pair 1 | See value pair 1 |
| ` /properties/at_edge ` | **Not present** | `` {"$ref": "#/$defs/AtEdge", "description": "Where its arrow ends on the edge: `middle` (the default) or `picked`, the edge's `point`."} `` |

#### Value pair 1: ` /$defs/AtEdge `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "Where on its edge a balloon's arrow or a note's leader ends (#22195).",
  "oneOf": [
    {
      "const": "middle",
      "description": "The edge's middle.",
      "type": "string"
    },
    {
      "const": "picked",
      "description": "Where the edge was picked: its `point`, kept as a part of the edge's length from its start,\nso it follows the edge as the model changes.",
      "type": "string"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
