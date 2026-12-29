{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "surface.midsurface — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-surface.midsurface.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.midsurface.md)

## Input: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /properties/faces_one_way ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/faces_one_way `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "default": null,
  "description": "Default true: two sheets that run on into each other across a seam a third ends on are joined\nthere, so they face the same way whatever the order they come in. False: sewn in that order,\nas features saved before it keep.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
