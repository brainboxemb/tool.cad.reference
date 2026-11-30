{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "config.table — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-config.table.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/config.table.md)

[Current command](../commands/config.table.md)

## Registry fields

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` params ` | ` "→ columns (param:<name> or suppress:<feature>), rows (each with its fixed id), the active row's name and whether the design still matches it" ` | ` "→ columns (param:<name>, suppress:<feature>, suppress_joint:<joint>, suppress_folder:<folder>, …), rows (each with its fixed id), the active row's name and whether the design still matches it" ` |

Native metadata comparison only; runtime compatibility is not verified.
