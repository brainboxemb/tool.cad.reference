{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "surface.extrude — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-surface.extrude.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.extrude.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /properties/omit_construction ` | **Not present** | ` {"default": null, "description": "Default true: a construction curve is not swept into a wall. False sweeps one, as surface\nextrudes saved before it keep.", "type": ["boolean", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
