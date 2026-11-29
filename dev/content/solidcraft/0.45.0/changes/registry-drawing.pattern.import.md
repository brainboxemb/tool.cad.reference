{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.pattern.import — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-drawing.pattern.import.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.pattern.import.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "import",
  "id": "drawing.pattern.import",
  "label": "Import Fill Pattern",
  "panel": "",
  "params": "kind: pat with source, units?: mm|inches, scale?: positive multiplier; or kind: builtin with pattern: lines_45|cross_hatch. Stores independent pattern snapshots. Duplicate names retain distinct ids. Import is complete or refused, in one drawing undo step.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
