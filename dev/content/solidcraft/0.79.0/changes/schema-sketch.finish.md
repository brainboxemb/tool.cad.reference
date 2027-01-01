{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "sketch.finish — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-sketch.finish.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.finish.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/Reading/properties/weights ` | **Not present** | `` {"description": "What its lines are drawn with, as saved: `line` (the whole sketch's: a layer's name or a\nwidth in millimetres) and `curves` (each curve's own, by id); empty when each line is on the\ndrawing's `sketch` layer."} `` |
| ` /$defs/Reading/required ` | ` ["drawing", "sheet", "sketch", "name", "editing", "solved", "dof", "points", "curves", "constraints"] ` | ` ["drawing", "sheet", "sketch", "name", "editing", "solved", "dof", "points", "curves", "constraints", "weights"] ` |

Native metadata comparison only; runtime compatibility is not verified.
