{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "form.prototype.smooth — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-form.prototype.smooth.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/form.prototype.smooth.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "form.prototype.smooth",
  "label": "Smooth Form",
  "panel": "",
  "params": "vertices?: distinct indices, all points when empty; weights?: one 0..1 per vertex, scales strength; mode?: smooth|even_out (even_out takes only the part of each step along the cage); strength?: above 0, at most 1 (0.5); iterations?: 1..100 (1); points?: control|surface. Rim and crease points slide along the rim or crease as it is; their corners and sharp points stay. One undoable edit; refused when nothing moves.",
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
