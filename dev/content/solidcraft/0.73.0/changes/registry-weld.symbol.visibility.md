{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "weld.symbol.visibility — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-weld.symbol.visibility.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.symbol.visibility.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "eye",
  "id": "weld.symbol.visibility",
  "label": "Show or Hide Weld Symbols",
  "panel": "",
  "params": "ids: [weld graphic identity], 1..10000, each once; visible: bool → changed: [ids whose symbol changed], visible; each weld's symbol in the 3D view on its own, beside the Weld Symbols kind's eye that shows or hides them all; one undo step, none when nothing changes",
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
