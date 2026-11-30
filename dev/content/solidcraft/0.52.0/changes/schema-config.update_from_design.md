{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "config.update_from_design — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-config.update_from_design.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/config.update_from_design.md)

[Current command](../commands/config.update_from_design.md)

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/columns/description ` | `` "Each column's key: `param:<name>`, `suppress:<feature>`, or a material or appearance\ncolumn's." `` | `` "Each column's key: `param:<name>`, `suppress:<feature>`, `suppress_joint:<joint>`, or a\nmaterial or appearance column's." `` |
| ` /properties/not_captured/description ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/not_captured/description `

**0.50.0**

```json
"Changes the table has no column for, since a row was last activated or updated in this\nsession (or else since the design was opened or saved), as the column key that would hold each (`suppress:<feature>`,\n`param:<name>`). Every configuration shares them."
```

**0.52.0**

```json
"Changes the table has no column for, since a row was last activated or updated in this\nsession (or else since the design was opened or saved), as the column key that would hold each (`suppress:<feature>`,\n`suppress_joint:<joint>`, `param:<name>`). Every configuration shares them."
```

Native metadata comparison only; runtime compatibility is not verified.
