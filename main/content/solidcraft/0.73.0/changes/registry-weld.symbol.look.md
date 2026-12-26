{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "weld.symbol.look — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-weld.symbol.look.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.symbol.look.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "weld",
  "id": "weld.symbol.look",
  "label": "Weld Symbol Look",
  "panel": "",
  "params": "id?: weld graphic identity (left out: the design's default look, which every symbol takes where its own leaves a part unset); look?: {colour?: [r,g,b] 0..255, line_width?: screen points 0.1..10, font?: proportional|monospace|{named: an installed font's family name}, font_size?: screen points 4..72, scales the whole symbol}, replacing the look there; left out or {}: back to the default → id?, look?",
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
