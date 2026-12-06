{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "joint.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-joint.edit.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/joint.edit.md)

[Current command](../commands/joint.edit.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/keep_in_place ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/keep_in_place `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "Keep both occurrences at their current world placements when changing `a`, `b`,\nalignment or `type` (default false): derives `flip`, `offset`, `offset_x`, `offset_y`,\n`angle` and relation values from the current poses instead of moving the ungrounded\noccurrence. Refuses if combined with explicit placement overrides (`offset`, `offset_x`,\n`offset_y`, `angle`, `flip`, `translate_world`), expression-driven offsets/angle, or\norigins/constraints that cannot hold the current poses.",
  "type": "boolean"
}
```

Native metadata comparison only; runtime compatibility is not verified.
