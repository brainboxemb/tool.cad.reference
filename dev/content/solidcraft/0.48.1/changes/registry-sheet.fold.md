{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sheet.fold — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-sheet.fold.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sheet.fold.md)

[Current command](../commands/sheet.fold.md)

## Registry fields

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.45.0**

```json
"line: sketch + curve (a sketch line on the sheet's base face; followed when the sketch changes) or points: [[x,y,z], [x,y,z]]; angle? (default 90 deg); radius? (default: rule); position?: centerline|start|end|mould (where the line sits in the bend, default centerline); stays?: left|right (the side of the line as drawn that stays, seen from the sheet's surface) or fixed?: [x,y,z] on that side (default: the side with more of the sheet joined to it; decided once, as the fold is made, and kept); flip? (fold the other way); body?"
```

**0.48.1**

```json
"line: sketch + curve (a sketch line on a flat face of the sheet; followed when the sketch changes) or points: [[x,y,z], [x,y,z]]; angle? (default 90 deg); radius? (default: rule); position?: centerline|start|end|mould (where the line sits in the bend, default centerline); stays?: left|right (the side of the line as drawn that stays, seen from the sheet's surface) or fixed?: [x,y,z] on the sheet, on that side (default: the side with more of the sheet joined to it; decided once, as the fold is made, and kept); flip? (fold the other way); body?"
```

Native metadata comparison only; runtime compatibility is not verified.
