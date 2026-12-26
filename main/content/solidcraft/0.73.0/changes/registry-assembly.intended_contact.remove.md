{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "assembly.intended_contact.remove — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-assembly.intended_contact.remove.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/assembly.intended_contact.remove.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "assembly.intended_contact.remove",
  "label": "Remove Intended Contact",
  "panel": "",
  "params": "a, b: the pair as saved, in either order: a body by the name saved, an occurrence by its id or its name (each side is read first as add reads it, a body's name before an occurrence's; a side the design no longer has is named by what was saved, so a broken contact can be removed) → removed {a, b, reason}, count. One undo step",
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
