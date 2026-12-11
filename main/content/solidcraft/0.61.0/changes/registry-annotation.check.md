{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "annotation.check — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-annotation.check.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.check.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "annotation.check",
  "label": "Check Annotations",
  "panel": "",
  "params": "component?: id (default: every component) → {findings: [{kind, object: {kind: plane|frame|datum|dimension|bend_note, id}, plane?, component, why, fix}], counts: [{kind, count}]}: what makes the model annotations wrong, in plane order (on each plane: the plane, its dimensions, datums, frames), then the bend notes. kind is one of a closed list: lost, ambiguous, suppressed, failed, unmeasurable (a plane, frame, datum, plane dimension or bend note whose reference isn't found as one thing, depends on a suppressed or failed feature, or can't be worked out yet; a plane's dimensions, frames and datums are not listed again for their plane's status), missing_datum (a frame naming a datum letter no datum feature of its component has), invalid_frame (a frame whose grammar its component's standard or its pick refuses), duplicate_datum (a datum feature whose letters another of its component has too), other_component (a frame or datum feature on a face or edge of a body of another component than its plane's), not_a_size (a frame or datum feature on a plane dimension that measures no feature of size: one end at the centre of a circle or arc, a pattern's spacing, a length along an arc, or two faces that face the same way). fix says what fixes it and with which command. Lost records are kept, never deleted. Read-only: the same design always gives the same answer.",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
