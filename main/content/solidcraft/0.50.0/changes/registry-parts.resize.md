{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "parts.resize — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/registry-parts.resize.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/parts.resize.md)

[Current command](../commands/parts.resize.md)

## Registry fields

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` params ` | ` "component: id\|name of an inserted part; size?; length? — rebuilds it (joints keep it seated)" ` | ` "component: id\|name of an inserted part; size?; length? — rebuilds it (joints keep it seated); thread?: cosmetic \| modeled, as parts.insert takes it (left out: as the part has it)" ` |

Native metadata comparison only; runtime compatibility is not verified.
