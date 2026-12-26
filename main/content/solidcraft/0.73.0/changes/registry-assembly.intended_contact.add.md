{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "assembly.intended_contact.add — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-assembly.intended_contact.add.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/assembly.intended_contact.add.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "interference",
  "id": "assembly.intended_contact.add",
  "label": "Mark Contact Intended",
  "panel": "",
  "params": "a, b: a body's name, or an occurrence's id or name (every body under it); reason: why the two are meant to touch or overlap (not blank, at most 500 characters) → contact {a, b: {body? | occurrence?, name, found}, reason}, replaced (the pair was saved already and took the new reason), count. Saved in the design: inspect.interference then gives the pair the intent \"intended: declared (reason)\" and inspect.clearance lists it under `intended`, apart from the clashes to fix. One undo step",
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
