{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "note.update — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/schema-note.update.html"
}

**Changed** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

Previous command: 0.76.0 (historical snapshot; not published as HTML).

[Current command](../commands/note.update.md)

## Input: modified

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` /$defs/NoteColorParam ` | See value pair 1 | See value pair 1 |
| ` /description ` | ` "Change a note's text, anchor, or hidden flag." ` | ` "Change a note's text, anchor, color, or hidden flag." ` |
| ` /properties/color ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/NoteColorParam"}, {"type": "null"}], "description": "The colour its callout is filled with; `default` takes it away."} `` |

#### Value pair 1: ` /$defs/NoteColorParam `

**0.76.0**

Not present.

**0.77.0**

```json
{
  "description": "The colours a note's callout can be filled with.",
  "oneOf": [
    {
      "enum": [
        "red",
        "orange",
        "yellow",
        "green",
        "blue",
        "purple"
      ],
      "type": "string"
    },
    {
      "const": "default",
      "description": "No colour of its own.",
      "type": "string"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
