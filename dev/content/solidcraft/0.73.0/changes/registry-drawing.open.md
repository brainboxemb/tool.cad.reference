{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.open — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.open.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.open.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"drawing: id (from drawing.list) or name (one only one drawing has) → as drawing.inspect. The drawing commands then change it; the model's wait until drawing.close"
```

**0.73.0**

```json
"drawing: id (from drawing.list) or name (one only one drawing has); reply?: full (default, as drawing.inspect) or short ({id, name, sheets: [{id, name, views (count)}]}). The drawing commands then change it; the model's wait until drawing.close"
```

Native metadata comparison only; runtime compatibility is not verified.
