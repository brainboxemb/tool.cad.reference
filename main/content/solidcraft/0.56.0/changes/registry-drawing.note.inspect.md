{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.note.inspect — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-drawing.note.inspect.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/drawing.note.inspect.md)

[Current command](../commands/drawing.note.inspect.md)

## Registry fields

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.54.1**

```json
"note: its id → {note, align?: left, centre or right (none for a note saved before alignments, whose block is centred on at), record: as saved, status: ok, ambiguous, suppressed or lost, why?, point?: where its leader ends, in the design's frame, exact, candidates?: [{edge: {body, index}}], branches?: [{status, why?, point?, exact, candidates?}] (a lost one loses only its own leader), text: what it says now, its fields read for its sheet, fields?: [{source, key, state: shown, empty, lost (its sheet documents a component the design no longer has) or unknown (its source has no such field), value?, why?}], warnings?: its view edited since to leave out a part a leader points at, or its text, by its alignment at `at`, running off the paper}. A lost reference keeps the note and its text in place, without a leader. Read-only; no model is evaluated."
```

**0.56.0**

```json
"note: its id → {note, align?: left, centre or right (none for a note saved before alignments, whose block is centred on at), record: as saved, status: ok, ambiguous, suppressed or lost, why?, point?: where its leader ends, in the design's frame, exact, candidates?: [{edge: {body, index}}], branches?: [{status, why?, point?, exact, candidates?}] (a lost one loses only its own leader), text: what it says now, its fields read for its sheet, fields?: [{source, key, state: shown, empty, lost (its sheet documents a component the design no longer has) or unknown (its source has no such field), value?, why?}], warnings?: its view edited since to leave out a part a leader points at, or its text, by its alignment at `at`, running off the paper, layout?: where it sits on its sheet now, in paper mm from the sheet's lower-left corner: {leaders: [[[x, y], ..]] each from its arrow's tip through its elbow to its end by the text, its landing included, arrows: [{tip, points: the unit direction}], text_box?: [4 corners]: start and end along its foot, then end and start along its top} (none when it isn't drawn; none while its text waits for a font, which is never waited for here), layout_why?: why it has no layout, or no box for its text, or a leader, when status doesn't say}. A lost reference keeps the note and its text in place, without a leader. Read-only; no model is evaluated."
```

Native metadata comparison only; runtime compatibility is not verified.
