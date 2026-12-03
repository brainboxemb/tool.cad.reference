{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "render.start — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-render.start.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/render.start.md)

[Current command](../commands/render.start.md)

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /properties/replaced ` | **Not present** | ` {"description": "Jobs cancelled by this start's replacement request. Omitted if none were replaced.", "items": {"$ref": "#/$defs/RenderJob"}, "type": "array"} ` |

Native metadata comparison only; runtime compatibility is not verified.
