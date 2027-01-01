{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "doc.recover — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-doc.recover.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/doc.recover.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/document_id/description ` | ` "The id the design has from now on: the recovered design took the place of the active one." ` | `` "The id the design has from now on: the recovered design took the place of the active one, or\ngot a tab of its own (`kept_open`)." `` |
| ` /properties/kept_open ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/KeptOpen"}, {"type": "null"}], "description": "The design left open in its own tab because it has unsaved changes, where the recovered one\nwould have replaced it."} ` |
| ` /properties/warning ` | **Not present** | ` {"description": "Where there are no tabs: that the design replaced had unsaved changes, which are gone.", "type": ["string", "null"]} ` |

#### Value pair 1: ` /$defs `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "KeptOpen": {
    "description": "A design a command left open with its unsaved changes, and started another one beside.",
    "properties": {
      "document_id": {
        "description": "Its id, as `document.list` gives it: `document.activate` shows it.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "description": "Its name, as its tab shows it.",
        "type": "string"
      }
    },
    "required": [
      "document_id",
      "name"
    ],
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
