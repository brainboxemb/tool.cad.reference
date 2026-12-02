{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "occurrence.enable — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/registry-occurrence.enable.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/occurrence.enable.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "eye",
  "id": "occurrence.enable",
  "label": "Enable/Disable",
  "panel": "",
  "params": "paths: [[occurrence ids]] (exact placements, each with everything inside it), enabled: bool. A disabled placement is drawn see-through and a click on its faces goes through to an enabled part behind it (on its own it still picks); its edges and vertices stay pickable for sketches and references. It still counts in mass, the bill of materials and joints. Saved with the design and undone like any other change",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
