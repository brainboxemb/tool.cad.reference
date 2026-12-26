{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "motion.export — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-motion.export.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/motion.export.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | ` "study; samples? (default steps + 1); path? (.json or .csv) → occurrence positions per step (the design is not changed)" ` | `` "study; samples? (default steps + 1); path? (.json or .csv) → occurrence positions per step, a part placed again with its sub-assembly named by its path, as `Sub:2/Part:1` (the design is not changed)" `` |
| ` ribbon ` | **Not present** | ` [] ` |

Native metadata comparison only; runtime compatibility is not verified.
