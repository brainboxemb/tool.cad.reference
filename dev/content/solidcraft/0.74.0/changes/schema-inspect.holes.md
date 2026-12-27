{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "inspect.holes — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-inspect.holes.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.holes.md)

## Output: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/Hole/properties/thread_depth ` | **Not present** | `` {"description": "How much of `depth` the thread covers, in mm: a counterbore above it and an unthreaded\nlength are not counted. Absent without a thread.", "format": "double", "type": ["number", "null"]} `` |
| ` /$defs/HoleGroup/properties/thread_depth ` | **Not present** | ` {"description": "How much of the depth the thread covers, in mm, when tapped.", "format": "double", "type": ["number", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
