{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "config.table — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-config.table.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/config.table.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | ` "→ columns (param:<name>, suppress:<feature>, suppress_joint:<joint>, suppress_folder:<folder>, …), rows (each with its fixed id), the active row's name and whether the design still matches it" ` | ` "reply?: full (default, the whole table) or short (column keys, row ids and names, row_count and active row)" ` |
| ` ribbon ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` ribbon `

**0.61.0**

Not present.

**0.73.0**

```json
[
  {
    "group": "Configure",
    "in_menu": false,
    "label": "Config Table",
    "tab": "Model"
  },
  {
    "group": "Configurations",
    "in_menu": false,
    "label": "Config Table",
    "tab": "Manage"
  },
  {
    "group": "Configure",
    "in_menu": false,
    "label": "Config Table",
    "tab": "Sketch"
  },
  {
    "group": "Configure",
    "in_menu": false,
    "label": "Config Table",
    "tab": "Sheet Metal"
  },
  {
    "group": "Configure",
    "in_menu": false,
    "label": "Config Table",
    "tab": "Weldments"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
