{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "config.row — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-config.row.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/config.row.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/RowReplyKind/description ` | `` "How `config.row` replies." `` | ` "How configuration commands reply." ` |
| ` /$defs/RowReplyKind/oneOf ` | `` [{"const": "full", "description": "The whole table, as `config.table` gives it.", "type": "string"}, {"const": "short", "description": "An acknowledgment of the row edited.", "type": "string"}] `` | ` [{"const": "full", "description": "The command's complete result.", "type": "string"}, {"const": "short", "description": "A compact summary of the result.", "type": "string"}] ` |
| ` /properties/values/description ` | See value pair 3 | See value pair 3 |

#### Value pair 3: ` /properties/values/description `

**0.61.0**

```json
"Cells to set, by column key as `config.table` lists it (`param:W`, `suppress:Block`, `suppress_joint:Angle1`, `material:Body1`…), or by a parameter's, suppressed feature's, or suppressed joint's name. A cell is an expression for a parameter, true or false (suppressed) for a feature or joint, a material's name for a material column, and a look's name or a look object for a look column; at most 4096 bytes. Each key must be a column the table has."
```

**0.73.0**

```json
"Cells to set, by column key as `config.table` lists it (`param:W`, `suppress:Block`, `suppress_joint:Angle1`, `suppress_occurrence:42`, `material:Body1`…), or by a parameter's, suppressed feature's, or suppressed joint's name. A cell is an expression for a parameter, true or false (suppressed) for a feature, occurrence or joint, a material's name for a material column, and a look's name or a look object for a look column; at most 4096 bytes. Each key must be a column the table has."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ConfigTableReply/properties/columns/description ` | `` "Each column's key: `param:<name>`, `suppress:<feature>`, `suppress_joint:<joint>`, or a\nmaterial or appearance column's." `` | `` "Each column's key: `param:<name>`, `suppress:<feature>`, `suppress_joint:<joint>`, `suppress_occurrence:<id>`, or a\nmaterial or appearance column's." `` |
| ` /$defs/ConfigTableRow/properties/failures ` | **Not present** | ` {"description": "Features and sketches that failed: nothing built.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/ConfigTableRow/properties/sketches ` | **Not present** | ` {"description": "Sketches that couldn't be solved and kept their last shape, or have a warning.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/ConfigTableRow/properties/warnings ` | **Not present** | ` {"description": "Features that built with a warning, such as a fillet reduced to fit.", "items": {"type": "string"}, "type": "array"} ` |

Native metadata comparison only; runtime compatibility is not verified.
