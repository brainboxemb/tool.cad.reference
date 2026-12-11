{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "annotation.begin — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-annotation.begin.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.begin.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "drawing_gdt",
  "id": "annotation.begin",
  "label": "Annotate",
  "panel": "",
  "params": "plane?: an annotation plane's id → enters Annotate mode on that plane (none: the first tool picks one), or, already in it, makes that plane the active one. An open sketch is finished first. Nothing in the design changes; Finish keeps what the mode did as one undo step.",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
