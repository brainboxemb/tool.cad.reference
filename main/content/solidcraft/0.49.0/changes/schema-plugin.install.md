{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "plugin.install — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-plugin.install.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/plugin.install.md)

[Current command](../commands/plugin.install.md)

## Output: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /properties/shaders ` | **Not present** | `` {"description": "Its view backgrounds (`shaders@0.1`), as `id/shader`, each checked and compiled at install.", "items": {"type": "string"}, "type": "array"} `` |

Native metadata comparison only; runtime compatibility is not verified.
