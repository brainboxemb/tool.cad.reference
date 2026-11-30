{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "frame.cope — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-frame.cope.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/frame.cope.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "frame_cope",
  "id": "frame.cope",
  "label": "Cope Round Tube",
  "panel": "",
  "params": "member: round-tube frame member; tools: 1..16 distinct straight round-tube members in the same component (a mate already coped at its ends is allowed when this joint is clear of those copes); end: start|end (original path). Retained cut to mating outside cylinders, filling their bores for the cut. Axes must meet the endpoint, mate OD >= member OD; joint sine >= 0.001. Refuses cap/bend interference or other body edits. name?: feature name. Edit with timeline.redefine; undoable; follows upstream edits and body renames.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
