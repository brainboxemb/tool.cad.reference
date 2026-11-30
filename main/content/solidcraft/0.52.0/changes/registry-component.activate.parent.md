{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "component.activate.parent — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-component.activate.parent.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/component.activate.parent.md)

## Native metadata

```json
{
  "disabled_reason": "the design is active: it has no parent to return to",
  "enabled": false,
  "icon": "finish_edit",
  "id": "component.activate.parent",
  "label": "Activate Parent",
  "panel": "",
  "params": "no parameters → active: activates the parent of the active component, at the placement the active one sits in (one level up a call; the design at the top); refused while the design itself is active",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
