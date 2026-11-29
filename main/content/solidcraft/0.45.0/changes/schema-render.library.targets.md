{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "render.library.targets — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-render.library.targets.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/render.library.targets.md)

[Current command](../commands/render.library.targets.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/query/description ` | ` "Text to look for in a body's name, ignoring case: at most 256 bytes, without control\ncharacters. Default: every body." ` | `` "Text to look for in a body's name, ignoring case: at most 512 bytes (`MAX_BODY_NAME_BYTES`,\nso a whole body name fits), without control characters. Default: every body." `` |

Native metadata comparison only; runtime compatibility is not verified.
