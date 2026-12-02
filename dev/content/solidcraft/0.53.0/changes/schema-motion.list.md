{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "motion.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-motion.list.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/motion.list.md)

[Current command](../commands/motion.list.md)

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/MotionStudyInfo/description ` | `` "A motion study, in the form `motion.study` takes it back unchanged." `` | `` "A motion study, in the form `motion.study` takes its keys back unchanged." `` |
| ` /$defs/MotionStudyInfo/properties/errors ` | **Not present** | ` {"description": "Expressions in this study that could not currently be evaluated. Left out when every\nexpression evaluates cleanly.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/MotionStudyKeyInfo/properties/expressions ` | **Not present** | `` {"description": "Expressions each point's value follows, parallel to `points` (`null` for a plain number).\nLeft out when no point of this key follows an expression.", "items": {"type": ["string", "null"]}, "type": "array"} `` |
| ` /$defs/MotionStudyKeyInfo/properties/points/description ` | ` "[step, value] pairs." ` | ` "[step, value] pairs, evaluated against the current parameters." ` |

Native metadata comparison only; runtime compatibility is not verified.
