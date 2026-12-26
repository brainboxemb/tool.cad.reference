{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "library.entry.favorite — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-library.entry.favorite.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/library.entry.favorite.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "star",
  "id": "library.entry.favorite",
  "label": "Star Library Entry",
  "panel": "",
  "params": "entry: id, favorite: bool → entry, kind, favorite, look? (an appearance's, as appearance.favorite gives it); only a usable entry is starred, any star can go; at most 256 material stars; the app keeps them (a material's in library_favorites, an appearance's in render_library_favorites); no document change",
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
