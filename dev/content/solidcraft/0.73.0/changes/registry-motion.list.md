{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "motion.list — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-motion.list.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/motion.list.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
""
```

**0.73.0**

```json
"no parameters → studies: [{id, name, steps, keys: [{joint, joint_name, index, unit, points: [[step, value]], expressions?, easings?, curves?}], configs?, params?, errors?}], key values in the units motion.study takes (deg or mm), so a listed study's keys can go back to motion.study unchanged (to change that study, pass its id as study: motion.study takes no id key); traces: [{sketch, motion, samples, error}], the design's associative traces. Read-only"
```

Native metadata comparison only; runtime compatibility is not verified.
