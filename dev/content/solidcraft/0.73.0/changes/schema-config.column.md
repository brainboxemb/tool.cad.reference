{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "config.column — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-config.column.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/config.column.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /oneOf ` | See value pair 2 | See value pair 2 |
| ` /properties/occurrence ` | **Not present** | ` {"description": "An occurrence's placement id, to suppress just that copy in a row.", "format": "uint64", "minimum": 0, "type": "integer"} ` |
| ` /properties/weld ` | **Not present** | ` {"description": "A weld, by the id weld.create returned: whether each row suppresses it (#24180 W36).", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} ` |

#### Value pair 1: ` /description `

**0.61.0**

```json
"Add a column to the configuration table, or delete one: give exactly one of `param`,\n`feature`, `joint`, `material`, `appearance`, `component_appearance`, `face_appearance` and `folder`.\nAn added column is filled in every row with the design's current value; the rows are checked\nagainst the table's rules afterwards. One undo step."
```

**0.73.0**

```json
"Add a column to the configuration table, or delete one: give exactly one of `param`,\n`feature`, `joint`, `occurrence`, `material`, `appearance`, `component_appearance`, `face_appearance` and `folder`.\nAn added column is filled in every row with the design's current value; the rows are checked\nagainst the table's rules afterwards. One undo step."
```

#### Value pair 2: ` /oneOf `

**0.61.0**

```json
[
  {
    "required": [
      "param"
    ]
  },
  {
    "required": [
      "feature"
    ]
  },
  {
    "required": [
      "joint"
    ]
  },
  {
    "required": [
      "material"
    ]
  },
  {
    "required": [
      "appearance"
    ]
  },
  {
    "required": [
      "component_appearance"
    ]
  },
  {
    "required": [
      "face_appearance"
    ]
  },
  {
    "required": [
      "folder"
    ]
  }
]
```

**0.73.0**

```json
[
  {
    "required": [
      "param"
    ]
  },
  {
    "required": [
      "feature"
    ]
  },
  {
    "required": [
      "joint"
    ]
  },
  {
    "required": [
      "occurrence"
    ]
  },
  {
    "required": [
      "material"
    ]
  },
  {
    "required": [
      "appearance"
    ]
  },
  {
    "required": [
      "component_appearance"
    ]
  },
  {
    "required": [
      "face_appearance"
    ]
  },
  {
    "required": [
      "folder"
    ]
  },
  {
    "required": [
      "weld"
    ]
  }
]
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ConfigTableRow/properties/failures ` | **Not present** | ` {"description": "Features and sketches that failed: nothing built.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/ConfigTableRow/properties/sketches ` | **Not present** | ` {"description": "Sketches that couldn't be solved and kept their last shape, or have a warning.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/ConfigTableRow/properties/warnings ` | **Not present** | ` {"description": "Features that built with a warning, such as a fillet reduced to fit.", "items": {"type": "string"}, "type": "array"} ` |
| ` /properties/columns/description ` | `` "Each column's key: `param:<name>`, `suppress:<feature>`, `suppress_joint:<joint>`, or a\nmaterial or appearance column's." `` | `` "Each column's key: `param:<name>`, `suppress:<feature>`, `suppress_joint:<joint>`, `suppress_occurrence:<id>`, or a\nmaterial or appearance column's." `` |

Native metadata comparison only; runtime compatibility is not verified.
