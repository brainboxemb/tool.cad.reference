{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.transform — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sketch.transform.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sketch.transform.md)

[Current command](../commands/sketch.transform.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/released ` | **Not present** | `` {"description": "The constraints tying the transformed geometry to what stays that the transform let go,\nas `{id, kind}`.", "items": true, "type": "array"} `` |
| ` /required ` | ` ["curves", "sketch"] ` | ` ["curves", "released", "sketch"] ` |

Native metadata comparison only; runtime compatibility is not verified.
