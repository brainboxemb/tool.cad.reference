{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "file.revert_saved — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/schema-file.revert_saved.html"
}

**Changed** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

Previous command: 0.76.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.revert_saved.md)

## Output: modified

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` /$defs/PmiRead/properties/plane/description ` | ` "The annotation plane they were put on; none when nothing came in." ` | `` "The annotation plane they were put on, on the component of the bodies they are on (the first\nof `planes` when several components have some); none when nothing came in." `` |
| ` /$defs/PmiRead/properties/planes ` | **Not present** | ` {"description": "Every annotation plane made, one on each component that has some. Only when there are several.", "items": {"format": "uint64", "minimum": 0, "type": "integer"}, "type": "array"} ` |

Native metadata comparison only; runtime compatibility is not verified.
