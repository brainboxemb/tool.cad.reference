{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "bend_note.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-bend_note.list.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/bend_note.list.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/BendNoteItem/properties/text/description ` | `` "The bend's note, read from the bend now (`B1 UP 90° R1`); left out unless ok." `` | `` "The bend's note, read from the bend now (`B1 UP 90° R1`, its radius in the design's length\nunit, none written); left out unless ok." `` |

Native metadata comparison only; runtime compatibility is not verified.
