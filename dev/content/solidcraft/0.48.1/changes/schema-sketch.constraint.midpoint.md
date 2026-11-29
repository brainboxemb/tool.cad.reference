{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sketch.constraint.midpoint — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sketch.constraint.midpoint.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sketch.constraint.midpoint.md)

[Current command](../commands/sketch.constraint.midpoint.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /description ` | `` "Tie a point to the middle of a line, or make two lines' middles meet (the first stays, the\nsecond moves), by `point` and `line` or by `a` and `b`." `` | `` "Tie a point to the middle of a line or of an arc (halfway along the arc, not the middle of its\nchord), or make two lines' middles meet (the first stays, the second moves), by `point` and\n`line` or by `a` and `b`." `` |
| ` /properties/a/description ` | `` "A point or a line, in pick order (a point and a line either way round, or two lines). When\n`a` or `b` is given (`null` too), `point` and `line` are ignored." `` | `` "A point or a line or arc, in pick order (a point and a line or arc either way round, or two lines). When\n`a` or `b` is given (`null` too), `point` and `line` are ignored." `` |
| ` /properties/line/description ` | `` "The line it goes to the middle of. Read when neither `a` nor `b` is given." `` | `` "The line or arc it goes to the middle of. Read when neither `a` nor `b` is given." `` |

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
