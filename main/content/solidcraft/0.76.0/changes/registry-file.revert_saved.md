{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "file.revert_saved — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/registry-file.revert_saved.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.revert_saved.md)

## Registry fields

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.75.0**

```json
"→ reads the active design again from the file it was opened or saved as, as File > Revert to Saved does, and answers as doc.open does. It never asks: unsaved changes are lost, and the history with them. A design with no file yet, and a file that is gone or unreadable, are refused and leave the design as it is"
```

**0.76.0**

```json
"→ reads the active design again from the file it was opened or saved as, as File > Revert to Saved does, and answers as doc.open does, with document_id, the id the design has from now on. It never asks: unsaved changes are lost, and the history with them. A design with no file yet, and a file that is gone or unreadable, are refused and leave the design as it is"
```

Native metadata comparison only; runtime compatibility is not verified.
