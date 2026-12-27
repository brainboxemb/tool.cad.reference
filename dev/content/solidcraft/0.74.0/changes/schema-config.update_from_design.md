{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "config.update_from_design — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-config.update_from_design.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/config.update_from_design.md)

## Output: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/ConfigTableRow/properties/unchecked ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/ConfigTableRow/properties/unchecked `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "description": "Not built since the design or this row's cells last changed, so its problems may be out\nof date; `config.rebuild_all`, `config.preview` or `config.activate` clears it. Left out\nwhen false, as for every row of a design opened and not changed since.",
  "type": "boolean"
}
```

Native metadata comparison only; runtime compatibility is not verified.
