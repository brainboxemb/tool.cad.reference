{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "select.edge_loop — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/registry-select.edge_loop.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/select.edge_loop.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "select.edge_loop",
  "label": "Select Edge Loop",
  "panel": "",
  "params": "body?: world body name and edge?: edge index, together (default: the last selected edge), face?: which of the edge's faces, add?: bool → selects the closed loop of edges of that face that holds the edge (exact topology); without face: a flat face, then one with more than one loop, then the lowest index → selected, face, edges",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
