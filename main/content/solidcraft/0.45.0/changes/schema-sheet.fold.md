{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sheet.fold — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sheet.fold.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sheet.fold.md)

[Current command](../commands/sheet.fold.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/FoldStays ` | **Not present** | ` {"description": "left or right of the fold line as drawn, seen from the sheet's surface, in any case.", "pattern": "^([Ll][Ee][Ff][Tt]\|[Rr][Ii][Gg][Hh][Tt])$", "type": "string"} ` |
| ` /properties/fixed/description ` | See value pair 2 | See value pair 2 |
| ` /properties/stays ` | See value pair 3 | See value pair 3 |

#### Value pair 2: ` /properties/fixed/description `

**0.43.0**

```json
"A point on the side that stays, on the sheet. Default: the larger side (on a flange, the\nside toward its own bend)."
```

**0.45.0**

```json
"A point on the side that stays, on the sheet. The fold is made with the side it lies on,\nkept in `stays`: the point is converted, so a later edit that moves the line past it\nkeeps that side. Ignored where `stays` is given: neither checked against the sheet nor\nkept."
```

#### Value pair 3: ` /properties/stays `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/FoldStays"
    },
    {
      "type": "null"
    }
  ],
  "description": "The side of the fold line that stays put: left or right of the line as drawn (from its\nfirst point to its second, or along the sketch line), seen from the sheet's surface.\nDecided once, as the fold is made, and kept with it: every rebuild folds the other side,\nwherever the line moves. Default: the side `fixed` lies on, else the side with more of\nthe sheet joined to it (on a panel bent from another, the side toward that bend; on a\nlone panel, the larger side)."
}
```

Native metadata comparison only; runtime compatibility is not verified.
