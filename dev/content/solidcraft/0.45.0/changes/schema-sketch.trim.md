{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.trim — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sketch.trim.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sketch.trim.md)

[Current command](../commands/sketch.trim.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /description `

**0.43.0**

```json
"Remove the piece of a curve between the nearest crossings around a point (a curve nothing\ncrosses goes whole). The cut ends are joined to the curve that cut them. Trimming a line that\nhas single-line offsets, or one that is such an offset, releases their linked extents into\nthe dimensions that held them. One undo step."
```

**0.45.0**

```json
"Remove the piece between the nearest boundaries around the pick. Crossings with other curves\nand points constrained onto the curve are boundaries. With no boundaries the whole curve goes.\nTrimming a curve that has offsets, or a piece of an offset's copy, releases the offset into\nthe dimensions that held it (#8074). One undo step."
```

Native metadata comparison only; runtime compatibility is not verified.
