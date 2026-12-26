{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "config.configure — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-config.configure.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/config.configure.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/occurrences ` | **Not present** | ` {"description": "Occurrences whose suppression to configure, by placement id. At most 500.", "items": {"format": "uint64", "minimum": 0, "type": "integer"}, "maxItems": 500, "type": "array"} ` |
| ` /properties/welds ` | **Not present** | ` {"default": null, "description": "Welds whose suppression to configure, each by the id weld.create returned. At most 500.", "items": {"format": "uint64", "minimum": 0, "type": "integer"}, "type": ["array", "null"]} ` |

#### Value pair 1: ` /description `

**0.61.0**

```json
"Add columns to the configuration table: parameters, feature and joint suppressions, and bodies' and\ncomponents' materials and looks, each filled in every row with the design's current value. A\ncolumn the table has is left as it is. With no rows yet, a \"Default\" row takes the current\nvalues and becomes the active row. One undo step."
```

**0.73.0**

```json
"Add columns to the configuration table: parameters, feature, occurrence and joint suppressions, and bodies' and\ncomponents' materials and looks, each filled in every row with the design's current value. A\ncolumn the table has is left as it is. With no rows yet, a \"Default\" row takes the current\nvalues and becomes the active row. One undo step."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ConfigTableRow/properties/failures ` | **Not present** | ` {"description": "Features and sketches that failed: nothing built.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/ConfigTableRow/properties/sketches ` | **Not present** | ` {"description": "Sketches that couldn't be solved and kept their last shape, or have a warning.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/ConfigTableRow/properties/warnings ` | **Not present** | ` {"description": "Features that built with a warning, such as a fillet reduced to fit.", "items": {"type": "string"}, "type": "array"} ` |
| ` /properties/columns/description ` | `` "Each column's key: `param:<name>`, `suppress:<feature>`, `suppress_joint:<joint>`, or a\nmaterial or appearance column's." `` | `` "Each column's key: `param:<name>`, `suppress:<feature>`, `suppress_joint:<joint>`, `suppress_occurrence:<id>`, or a\nmaterial or appearance column's." `` |

Native metadata comparison only; runtime compatibility is not verified.
