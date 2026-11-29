{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "body.print_faces — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-body.print_faces.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/body.print_faces.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "print_face",
  "id": "body.print_faces",
  "label": "Check Print Faces",
  "panel": "",
  "params": "bodies?: name | [names] (default every body) → {bodies: [{body, status: set | none | lost, face?, problem?}], all_set}: whether each body has a print face (body.print_face) that an export would lay it on; lost: one was marked but the face is gone or no longer flat (problem says why). all_set is true when at least one body was checked and every one is set. Read-only",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
