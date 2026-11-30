{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "config.row — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-config.row.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/config.row.md)

[Current command](../commands/config.row.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/values/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/values/description `

**0.50.0**

```json
"Cells to set, by column key as `config.table` lists it (`param:W`, `suppress:Block`, `material:Body1`…), or by a parameter's or a suppressed feature's name. A cell is an expression for a parameter, true or false (suppressed) for a feature, a material's name for a material column, and a look's name or a look object for a look column; at most 4096 bytes. Each key must be a column the table has."
```

**0.52.0**

```json
"Cells to set, by column key as `config.table` lists it (`param:W`, `suppress:Block`, `suppress_joint:Angle1`, `material:Body1`…), or by a parameter's, suppressed feature's, or suppressed joint's name. A cell is an expression for a parameter, true or false (suppressed) for a feature or joint, a material's name for a material column, and a look's name or a look object for a look column; at most 4096 bytes. Each key must be a column the table has."
```

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/columns/description ` | `` "Each column's key: `param:<name>`, `suppress:<feature>`, or a material or appearance\ncolumn's." `` | `` "Each column's key: `param:<name>`, `suppress:<feature>`, `suppress_joint:<joint>`, or a\nmaterial or appearance column's." `` |

Native metadata comparison only; runtime compatibility is not verified.
