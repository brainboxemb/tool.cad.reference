{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "annotation.cancel — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-annotation.cancel.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.cancel.md)

## Native metadata

```json
{
  "disabled_reason": "not in Annotate mode (Annotate first)",
  "enabled": false,
  "icon": "sketch_cancel",
  "id": "annotation.cancel",
  "label": "Cancel Annotate",
  "panel": "",
  "params": "Leaves Annotate mode without keeping what changed in it: the design goes back to how it was when the mode began, as one step that Undo brings back. Refused when the undo history no longer leads back there (use Undo instead).",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
