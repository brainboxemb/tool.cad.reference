{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "config.table — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/registry-config.table.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/config.table.md)

## Registry fields

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` params ` | ` "reply?: full (default, the whole table) or short (column keys, row ids and names, row_count and active row)" ` | ` "reply?: full (default, the whole table) or short (column keys, row ids and names, row_count and active row); in the full table a row not built since the design or its cells last changed has unchecked: true" ` |

Native metadata comparison only; runtime compatibility is not verified.
