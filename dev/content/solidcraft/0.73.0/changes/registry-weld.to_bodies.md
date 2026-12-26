{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "weld.to_bodies — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-weld.to_bodies.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.to_bodies.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "body",
  "id": "weld.to_bodies",
  "label": "Convert Welds to Bodies",
  "panel": "",
  "params": "ids?: weld identities (else every weld) → converted: [{weld, feature, body}], a base feature per bead holding a copy of it, an ordinary body that does not follow the weld or its parts; skipped: [{id, name, why}]. The welds stay, their own beads not drawn while the bodies are there. One undo step; refused when none can be converted",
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
