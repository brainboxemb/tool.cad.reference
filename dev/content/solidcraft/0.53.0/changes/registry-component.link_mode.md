{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "component.link_mode — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/registry-component.link_mode.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/component.link_mode.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "chain",
  "id": "component.link_mode",
  "label": "Change Link Mode",
  "panel": "",
  "params": "component: id or name of a linked component; occurrence?: id or name of one of its occurrences, to make that one flexible or rigid (default: every occurrence); structure?: bool (keep the linked design's own components as components inside it; default: as the link is); flexible?: bool (true: the linked design's joints are joints here too, on that occurrence's own copy of its components, so they move by them there and two occurrences can stand in different poses; false: rigid, it moves as one and shows the design as it was saved, which needs no reading of the design; default: each occurrence as it is; needs structure) — changes how the link keeps its design, reading the design again except to make an occurrence rigid, as one undo step → component, structure, flexible (the flexible occurrences, by id), subcomponents, joints (the design's joints each flexible occurrence has; 0 when none is flexible), warnings (also when the design has no components to keep, or no joints, so nothing is flexible)",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
