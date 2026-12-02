{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "render.preflight — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-render.preflight.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/render.preflight.md)

[Current command](../commands/render.preflight.md)

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/RuntimeChecked/properties/warnings ` | **Not present** | ` {"description": "Advisory messages about the captured scene and lighting.", "items": {"type": "string"}, "type": "array"} ` |

Native metadata comparison only; runtime compatibility is not verified.
