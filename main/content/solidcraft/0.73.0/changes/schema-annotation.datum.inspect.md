{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "annotation.datum.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-annotation.datum.inspect.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/annotation.datum.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/text/description ` | `` "A frame's text (`⌖ ⌀0.1 Ⓜ \| A \| B \| C`), a datum's letters, a dimension's tolerance." `` | `` "A frame's text (`⌖ ⌀0.1 Ⓜ \| A \| B \| C`, its tolerance in mm), a datum's letters, a dimension's\nvalue and tolerance (`Ø12 ±0.05`, in the design's length unit)." `` |

Native metadata comparison only; runtime compatibility is not verified.
