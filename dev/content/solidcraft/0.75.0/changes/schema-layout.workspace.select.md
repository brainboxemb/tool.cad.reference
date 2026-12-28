{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "layout.workspace.select — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-layout.workspace.select.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/layout.workspace.select.md)

## Output: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs/PanelInstance/properties/default_extent ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/PanelInstance/properties/default_extent `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "description": "The side height this panel claimed as its registered default, not one a user set. While its\ngroup's stored `preferred_extent` still equals it, a different registered default may replace\nit; any other stored height is the user's. Absent in older records: their heights are the user's.",
  "format": "float",
  "type": [
    "number",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
