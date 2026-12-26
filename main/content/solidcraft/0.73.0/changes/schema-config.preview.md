{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "config.preview — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-config.preview.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/config.preview.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/refuse_failures ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /description `

**0.61.0**

```json
"Switch to a configuration row: its parameter values, suppressions, materials and appearances\nare set, and its rules run. Refused, with nothing changed, when a feature that builds now\nwould fail in it."
```

**0.73.0**

```json
"Switch to a configuration row: its parameter values, suppressions, materials and appearances\nare set, and its rules run. Always switched to, so a row can be opened and fixed whatever\nfails in it (#28994): failing features in `errors`, and on the row (`failures`, `warnings`,\n`sketches`) also the joints it breaks, the face colours it can't place, and sketches that\nkeep their last shape. `refuse_failures` refuses such a row instead, changing nothing."
```

#### Value pair 2: ` /properties/refuse_failures `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": false,
  "description": "Refuse the switch, changing nothing, when a feature or sketch that builds now would fail\nin the row, as switching did before #28994. For a caller that must not leave the design\non a row that fails, such as finishing an edit in place.",
  "type": "boolean"
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ConfigTableRow/properties/failures ` | **Not present** | ` {"description": "Features and sketches that failed: nothing built.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/ConfigTableRow/properties/sketches ` | **Not present** | ` {"description": "Sketches that couldn't be solved and kept their last shape, or have a warning.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/ConfigTableRow/properties/warnings ` | **Not present** | ` {"description": "Features that built with a warning, such as a fillet reduced to fit.", "items": {"type": "string"}, "type": "array"} ` |
| ` /properties/columns/description ` | `` "Each column's key: `param:<name>`, `suppress:<feature>`, `suppress_joint:<joint>`, or a\nmaterial or appearance column's." `` | `` "Each column's key: `param:<name>`, `suppress:<feature>`, `suppress_joint:<joint>`, `suppress_occurrence:<id>`, or a\nmaterial or appearance column's." `` |

Native metadata comparison only; runtime compatibility is not verified.
