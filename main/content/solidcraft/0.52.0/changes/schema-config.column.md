{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "config.column — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-config.column.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/config.column.md)

[Current command](../commands/config.column.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/FolderKey ` | **Not present** | ` {"anyOf": [{"minLength": 1, "type": "string"}, {"minimum": 0, "type": "integer"}], "description": "A timeline folder's id or unique name."} ` |
| ` /$defs/JointKey ` | **Not present** | ` {"anyOf": [{"type": "string"}, {"minimum": 0, "type": "integer"}], "description": "A joint's name or id."} ` |
| ` /description ` | See value pair 3 | See value pair 3 |
| ` /oneOf ` | ` [{"required": ["param"]}, {"required": ["feature"]}, {"required": ["material"]}, {"required": ["appearance"]}, {"required": ["component_appearance"]}, {"required": ["face_appearance"]}] ` | ` [{"required": ["param"]}, {"required": ["feature"]}, {"required": ["joint"]}, {"required": ["material"]}, {"required": ["appearance"]}, {"required": ["component_appearance"]}, {"required": ["face_appearance"]}, {"required": ["folder"]}] ` |
| ` /properties/folder ` | **Not present** | ` {"$ref": "#/$defs/FolderKey", "description": "A timeline folder, by id or unique name: whether each row suppresses its features and joints."} ` |
| ` /properties/joint ` | **Not present** | ` {"$ref": "#/$defs/JointKey", "description": "A joint, by id or name: whether each row suppresses it."} ` |

#### Value pair 3: ` /description `

**0.50.0**

```json
"Add a column to the configuration table, or delete one: give exactly one of `param`,\n`feature`, `material`, `appearance`, `component_appearance` and `face_appearance`. An added\ncolumn is filled in every row with the design's current value; the rows are checked against\nthe table's rules afterwards. One undo step."
```

**0.52.0**

```json
"Add a column to the configuration table, or delete one: give exactly one of `param`,\n`feature`, `joint`, `material`, `appearance`, `component_appearance`, `face_appearance` and `folder`.\nAn added column is filled in every row with the design's current value; the rows are checked\nagainst the table's rules afterwards. One undo step."
```

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/columns/description ` | `` "Each column's key: `param:<name>`, `suppress:<feature>`, or a material or appearance\ncolumn's." `` | `` "Each column's key: `param:<name>`, `suppress:<feature>`, `suppress_joint:<joint>`, or a\nmaterial or appearance column's." `` |

Native metadata comparison only; runtime compatibility is not verified.
