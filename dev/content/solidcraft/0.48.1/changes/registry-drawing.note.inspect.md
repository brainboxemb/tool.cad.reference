{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "drawing.note.inspect — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-drawing.note.inspect.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/drawing.note.inspect.md)

[Current command](../commands/drawing.note.inspect.md)

## Registry fields

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.45.0**

```json
"note: its id → {note, record: as saved, status: ok, ambiguous, suppressed or lost, why?, point?: where its leader ends, in the design's frame, exact, candidates?: [{edge: {body, index}}], branches?: [{status, why?, point?, exact, candidates?}] (a lost one loses only its own leader), text: what it says now, its fields read for its sheet, fields?: [{source, key, state: shown, empty, lost (its sheet documents a component the design no longer has) or unknown (its source has no such field), value?, why?}], warnings?: its view edited since to leave out a part a leader points at}. A lost reference keeps the note and its text in place, without a leader. Read-only; no model is evaluated."
```

**0.48.1**

```json
"note: its id → {note, align?: left, centre or right (none for a note saved before alignments, whose block is centred on at), record: as saved, status: ok, ambiguous, suppressed or lost, why?, point?: where its leader ends, in the design's frame, exact, candidates?: [{edge: {body, index}}], branches?: [{status, why?, point?, exact, candidates?}] (a lost one loses only its own leader), text: what it says now, its fields read for its sheet, fields?: [{source, key, state: shown, empty, lost (its sheet documents a component the design no longer has) or unknown (its source has no such field), value?, why?}], warnings?: its view edited since to leave out a part a leader points at, or its text, by its alignment at `at`, running off the paper}. A lost reference keeps the note and its text in place, without a leader. Read-only; no model is evaluated."
```

Native metadata comparison only; runtime compatibility is not verified.
