{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "component.list — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-component.list.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/component.list.md)

[Current command](../commands/component.list.md)

## Registry fields

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.50.0**

```json
"compact?: bool (counts of bodies, features, sketches and construction planes instead of their names; occurrences leave out identity transforms; children as occurrence ids); bodies?: bool (with compact: body names, not their count)"
```

**0.52.0**

```json
"compact?: bool (counts of bodies, features, sketches and construction planes instead of their names; occurrences leave out identity transforms; children as occurrence ids); bodies?: bool (with compact: body names, not their count). An occurrence's transform is a column-major 4×4 (m[column][row]) with the translation in the last column. occurrence.move's matrix is that same placement row by row: three rows, the translation in the last column of each"
```

Native metadata comparison only; runtime compatibility is not verified.
