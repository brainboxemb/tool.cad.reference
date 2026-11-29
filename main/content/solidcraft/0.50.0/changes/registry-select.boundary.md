{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "select.boundary — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/registry-select.boundary.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/select.boundary.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "select.boundary",
  "label": "Select Boundary",
  "panel": "",
  "params": "body?: world body name, faces?: face indices of it (default: the selected faces, else the last selected body), holes?: bool, add?: bool → selects the edges that bound exactly one face of the set (exact topology), outer loops only unless holes (a hole: a walk of the faces' inner loops only); a body alone gives its free edges → selected, body, edges, loops, holes_left",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
