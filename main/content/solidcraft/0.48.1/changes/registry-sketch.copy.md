{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sketch.copy — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-sketch.copy.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sketch.copy.md)

[Current command](../commands/sketch.copy.md)

## Registry fields

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` params ` | ` "entities?: [curve or point ids] (default: the selected sketch geometry); the constraints and dimensions among them come along" ` | `` "entities?: [curve or point ids] (default: the selected sketch geometry); the constraints and dimensions among them (and `Equal` constraints to other curves in the same sketch) come along" `` |

Native metadata comparison only; runtime compatibility is not verified.
