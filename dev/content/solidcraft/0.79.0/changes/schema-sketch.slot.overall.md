{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "sketch.slot.overall — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-sketch.slot.overall.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.slot.overall.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/p0/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/p0/description `

**0.77.0**

```json
"The outer end of one round end, on the slot's axis, as [x, y] or {x, y} in mm. A\ncoordinate typed as an expression over the design's parameters adds a point there, on the\nround end and the slot's centre line, fixed where the parameters put it, so the slot\nfollows them. A point's id or a snap is not taken."
```

**0.79.0**

```json
"The outer end of one round end, on the slot's axis, as [x, y] or {x, y} in mm. A point is\nalways kept there, held at the round end's midpoint (and as an end of the slot's centre\nline). A coordinate typed as an expression over the design's parameters fixes that point\nwhere the parameters put it, so the slot follows them. A point's id or a snap is not taken."
```

Native metadata comparison only; runtime compatibility is not verified.
