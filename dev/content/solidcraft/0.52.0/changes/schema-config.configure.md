{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "config.configure — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-config.configure.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/config.configure.md)

[Current command](../commands/config.configure.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/FolderKey ` | **Not present** | ` {"anyOf": [{"minLength": 1, "type": "string"}, {"minimum": 0, "type": "integer"}], "description": "A timeline folder's id or unique name."} ` |
| ` /$defs/JointKey ` | **Not present** | ` {"anyOf": [{"type": "string"}, {"minimum": 0, "type": "integer"}], "description": "A joint's name or id."} ` |
| ` /description ` | See value pair 3 | See value pair 3 |
| ` /properties/folders ` | **Not present** | ` {"description": "Timeline folders whose suppression to configure: each a folder's id or unique name. At most 500.", "items": {"$ref": "#/$defs/FolderKey"}, "maxItems": 500, "type": "array"} ` |
| ` /properties/joints ` | **Not present** | ` {"description": "Joints whose suppression to configure, each by id or name. At most 500.", "items": {"$ref": "#/$defs/JointKey"}, "maxItems": 500, "type": "array"} ` |

#### Value pair 3: ` /description `

**0.50.0**

```json
"Add columns to the configuration table: parameters, feature suppressions, and bodies' and\ncomponents' materials and looks, each filled in every row with the design's current value. A\ncolumn the table has is left as it is. With no rows yet, a \"Default\" row takes the current\nvalues and becomes the active row. One undo step."
```

**0.52.0**

```json
"Add columns to the configuration table: parameters, feature and joint suppressions, and bodies' and\ncomponents' materials and looks, each filled in every row with the design's current value. A\ncolumn the table has is left as it is. With no rows yet, a \"Default\" row takes the current\nvalues and becomes the active row. One undo step."
```

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/columns/description ` | `` "Each column's key: `param:<name>`, `suppress:<feature>`, or a material or appearance\ncolumn's." `` | `` "Each column's key: `param:<name>`, `suppress:<feature>`, `suppress_joint:<joint>`, or a\nmaterial or appearance column's." `` |

Native metadata comparison only; runtime compatibility is not verified.
