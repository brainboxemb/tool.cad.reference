{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "sketch.snap.previous — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-sketch.snap.previous.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.snap.previous.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /description ` | `` "`sketch.snap.next` and `sketch.snap.previous` take no parameters." `` | `` "`sketch.snap.next`, `sketch.snap.previous` and `sketch.snap.hold` take no parameters." `` |

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /description ` | `` "What `sketch.snap.next` and `sketch.snap.previous` return. The window moves the snap of the\npoint being placed `step` places along what lies near the cursor; the design is not changed\nand nothing is added to undo." `` | `` "What `sketch.snap.next`, `sketch.snap.previous` and `sketch.snap.hold` return. The window moves the snap of the\npoint being placed `step` places along what lies near the cursor; the design is not changed\nand nothing is added to undo." `` |
| ` /properties/step/description ` | ` "1: the next element, further from the cursor; -1: the one before." ` | ` "1: the next element, further from the cursor; -1: the one before; 0: the one it is on." ` |

Native metadata comparison only; runtime compatibility is not verified.
