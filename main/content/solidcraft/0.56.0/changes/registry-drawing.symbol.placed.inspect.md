{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.symbol.placed.inspect — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-drawing.symbol.placed.inspect.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.symbol.placed.inspect.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.symbol.placed.inspect",
  "label": "Inspect Placed Symbol",
  "panel": "",
  "params": "placement: its id → {placement, record (its angle in radians), status: ok, ambiguous, suppressed or lost, why?, point?: where its leader ends, in the design's frame, exact, candidates?: [{edge: {body, index}}], texts: what each text of its symbol says here, in piece order, its fields read for its sheet and its prompts answered, fields?: [{source, key, state: shown, empty, lost or unknown, value?, why?}], warnings?: its view edited since to leave out the part its leader points at}. A lost reference keeps it in place, without a leader. Read-only; no model is evaluated.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
