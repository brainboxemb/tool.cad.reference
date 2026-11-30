{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "config.activate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-config.activate.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/config.activate.md)

[Current command](../commands/config.activate.md)

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/columns/description ` | `` "Each column's key: `param:<name>`, `suppress:<feature>`, or a material or appearance\ncolumn's." `` | `` "Each column's key: `param:<name>`, `suppress:<feature>`, `suppress_joint:<joint>`, or a\nmaterial or appearance column's." `` |

Native metadata comparison only; runtime compatibility is not verified.
