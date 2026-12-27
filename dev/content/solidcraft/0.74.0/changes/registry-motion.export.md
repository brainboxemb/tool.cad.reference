{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "motion.export — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/registry-motion.export.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/motion.export.md)

## Registry fields

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.73.0**

```json
"study; samples? (default steps + 1); path? (.json or .csv) → occurrence positions per step, a part placed again with its sub-assembly named by its path, as `Sub:2/Part:1` (the design is not changed)"
```

**0.74.0**

```json
"study; samples? (default steps + 1); path? (.json or .csv) → occurrence positions per step, a part placed again with its sub-assembly named by its path, as `Sub:2/Part:1` (the design is not changed), warnings?: [string] (samples a contact or a closed loop holds short of the keys, and samples that ask for a value beyond a joint's limits: a CSV file does not say)"
```

Native metadata comparison only; runtime compatibility is not verified.
