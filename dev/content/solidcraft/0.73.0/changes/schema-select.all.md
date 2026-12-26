{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "select.all — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-select.all.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/select.all.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /description `

**0.61.0**

```json
"`select.all`: in an open sketch it selects every curve of that sketch, construction curves\ntoo, and every point of it that is on no curve; projected geometry and the sketch's origin are\nleft out. With a drawing open and the model not focused it selects the views, dimensions,\nballoons and notes on one of its sheets. Otherwise it selects every shown body. It replaces the selection; refused when that\nwould be more than 10,000 items. Not an undo step. Ctrl+A (Cmd+A)."
```

**0.73.0**

```json
"`select.all`: in an open sketch it selects every curve of that sketch, construction curves\ntoo, and every point of it that is on no curve; projected geometry and the sketch's origin are\nleft out. With a drawing open and the model not focused it selects the views, dimensions,\nballoons, notes and tables on one of its sheets; placed images require explicit selection.\nOtherwise it selects every shown body. It replaces the selection; refused when that\nwould be more than 10,000 items. Not an undo step. Ctrl+A (Cmd+A)."
```

Native metadata comparison only; runtime compatibility is not verified.
