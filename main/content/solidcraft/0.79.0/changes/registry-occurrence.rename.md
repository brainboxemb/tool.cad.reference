{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "occurrence.rename — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-occurrence.rename.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/occurrence.rename.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "rename",
  "id": "occurrence.rename",
  "label": "Rename Instance",
  "panel": "",
  "params": "occurrence: id or name; name: 1 to 128 characters, trimmed (one another placement or component has takes the next free number; a bare number or `root` is refused). Names this placement only: its component and the other placements keep theirs. One inside a component placed more than once has the name in every copy of it. Named `Component:3`, it follows component.rename again. Refused for a placement a linked design keeps → occurrence, name",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
