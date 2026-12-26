{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "form.prototype.freeze — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-form.prototype.freeze.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/form.prototype.freeze.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "form.prototype.freeze",
  "label": "Freeze Form Points",
  "panel": "",
  "params": "vertices?, edges?, faces?: logical IDs (an edge or face gives its points); freeze?: true, false unfreezes; all?: every point instead. Frozen points keep their place through drags, soft selection and tools; a tool that would move or remove one is refused. Moving or scaling the whole Form, and a support that Match or a Form Surface follows, move them. Mirror partners follow. One undoable edit, saved with the Form.",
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
