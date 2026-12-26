{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "config.update_from_design — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-config.update_from_design.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/config.update_from_design.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ConfigTableRow/properties/failures ` | **Not present** | ` {"description": "Features and sketches that failed: nothing built.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/ConfigTableRow/properties/sketches ` | **Not present** | ` {"description": "Sketches that couldn't be solved and kept their last shape, or have a warning.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/ConfigTableRow/properties/warnings ` | **Not present** | ` {"description": "Features that built with a warning, such as a fillet reduced to fit.", "items": {"type": "string"}, "type": "array"} ` |
| ` /properties/columns/description ` | `` "Each column's key: `param:<name>`, `suppress:<feature>`, `suppress_joint:<joint>`, or a\nmaterial or appearance column's." `` | `` "Each column's key: `param:<name>`, `suppress:<feature>`, `suppress_joint:<joint>`, `suppress_occurrence:<id>`, or a\nmaterial or appearance column's." `` |

Native metadata comparison only; runtime compatibility is not verified.
