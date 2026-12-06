{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "surface.thicken — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-surface.thicken.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/surface.thicken.md)

[Current command](../commands/surface.thicken.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/all_bodies_touched ` | **Not present** | `` {"description": "True with no `targets`: a Join, Cut or Intersect takes every body it touches each time\nthe model rebuilds, hidden or not, without a default of its own: the window's All.", "type": "boolean"} `` |

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/note ` | **Not present** | ` {"description": "An informational message when a hole's start moved to the first face.", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
