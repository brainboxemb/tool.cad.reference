{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.note.inspect — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-drawing.note.inspect.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.note.inspect.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.note.inspect",
  "label": "Inspect Note",
  "panel": "",
  "params": "note: its id → {note, record: as saved, status: ok, ambiguous, suppressed or lost, why?, point?: where its leader ends, in the design's frame, exact, candidates?: [{edge: {body, index}}], branches?: [{status, why?, point?, exact, candidates?}] (a lost one loses only its own leader), text: what it says now, its fields read for its sheet, fields?: [{source, key, state: shown, empty, lost (its sheet documents a component the design no longer has) or unknown (its source has no such field), value?, why?}], warnings?: its view edited since to leave out a part a leader points at}. A lost reference keeps the note and its text in place, without a leader. Read-only; no model is evaluated.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
