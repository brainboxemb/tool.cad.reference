{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "sketch.constraint.equal — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-sketch.constraint.equal.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/sketch.constraint.equal.md)

[Current command](../commands/sketch.constraint.equal.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /description ` | ` "Make two curves equal (two lines the same length, two circles or arcs the same radius), or\neach of a list of curves equal to the first, in one undo step." ` | ` "Make two curves equal (two lines the same length, two circles or arcs the same radius, two\nellipses the same size), or each of a list of curves equal to the first, in one undo step." ` |
| ` /properties/a/description ` | `` "A line, circle or arc, or a model edge. Read when `curves` is not given." `` | `` "A line, circle, arc or ellipse, or a model edge. Read when `curves` is not given." `` |
| ` /properties/b/description ` | `` "The other line, circle or arc, as `a`. Read when `curves` is not given." `` | `` "The other line, circle, arc or ellipse, of the same kind as `a` (a circle and an arc go\ntogether). Read when `curves` is not given." `` |
| ` /properties/curves/description ` | `` "2 to 200 lines, circles or arcs (ids), each made equal to the first. When the key is given\n(`null` too), `a` and `b` are ignored, and so is `if_redundant`." `` | `` "2 to 200 lines, circles or arcs, or ellipses (ids), each made equal to the first. When the key is given\n(`null` too), `a` and `b` are ignored, and so is `if_redundant`." `` |

Native metadata comparison only; runtime compatibility is not verified.
