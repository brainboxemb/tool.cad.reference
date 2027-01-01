{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "sketch.finish_auto_constrain — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-sketch.finish_auto_constrain.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.finish_auto_constrain.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/stopped ` | **Not present** | ` {"description": "True when it stopped at its limit of solves, with freedom left and some constraints or\ndimensions still untried: run it again to go on.", "type": "boolean"} ` |

Native metadata comparison only; runtime compatibility is not verified.
