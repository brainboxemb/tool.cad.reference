{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sheet.export_dxf — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sheet.export_dxf.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sheet.export_dxf.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/bend_notes/description ` | `` "A note beside each bend line on layer BEND_NOTES, `B1 UP 90° R1`. Default: false." `` | `` "A note beside each bend line, `B1 UP 90° R1`, and each formed bead, `BEAD UP D2 W10`, on\nlayer BEND_NOTES. Default: false." `` |
| ` /properties/markings/description ` | See value pair 2 | See value pair 2 |
| ` /properties/note_height/description ` | `` "How high those notes' letters are, in mm. Default: 3; only a call with `bend_notes` uses\nit, but a value out of range is refused either way." `` | `` "How high the letters of `bend_notes` and `hardware_notes` are, in mm. Default: 3; a call\nwith neither doesn't use it, but a value out of range is refused either way." `` |

#### Value pair 2: ` /properties/markings/description `

**0.61.0**

```json
"The markings: the letters' contours on TEXT/ETCH and the bend notes. Default: true; false\nleaves them out, for a cutter that would etch them."
```

**0.73.0**

```json
"The markings: the letters' contours on TEXT/ETCH and the notes of bends and formed beads.\nDefault: true; false leaves them out, for a cutter that would etch them. The notes beside\nhardware holes are asked for on their own (`hardware_notes`)."
```

Native metadata comparison only; runtime compatibility is not verified.
