{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "weld.copy — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-weld.copy.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.copy.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "weld",
  "id": "weld.copy",
  "label": "Copy Weld",
  "panel": "",
  "params": "id: the weld to copy; parts?: {old part name: new part name}, a part not named stays; offset?: [x,y,z] mm, the copy moved; mirror?: {point: [x,y,z], normal: [x,y,z]}, the copy mirrored about that plane (offset or mirror, or neither with parts: in place on other parts) → id, number. Each pick is found again where its point lands on its part; one undo step",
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
