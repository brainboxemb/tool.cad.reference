{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.compare — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-inspect.compare.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.compare.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/warnings/description ` | ` "What makes the comparison less certain: a body whose surface doesn't enclose what it\nmeasures, a cut that couldn't be made or was stopped (after 30 s or at its work budget), a\nbody that encloses no volume." ` | ` "What makes the comparison less certain: a body with faces that don't mesh (the comparison\nreads its surface without them), a cut that couldn't be made or was stopped (after 30 s or\nat its work budget), a body that encloses no volume." ` |

Native metadata comparison only; runtime compatibility is not verified.
