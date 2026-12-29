{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "sketch.pattern.rectangular — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-sketch.pattern.rectangular.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.pattern.rectangular.md)

## Input: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /properties/entities/description ` | `` "The curves and points to copy, by id (one id is taken as a list of one). Left out only\nwith `pattern`." `` | `` "The curves, points or closed sketch groups to copy, by id (one id is taken as a list of\none). Left out only with `pattern`." `` |

## Output: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /properties/groups ` | **Not present** | ` {"description": "The copy sketch groups created when patterning closed sketch groups. Left out when none.", "items": {"type": "string"}, "type": "array"} ` |

Native metadata comparison only; runtime compatibility is not verified.
