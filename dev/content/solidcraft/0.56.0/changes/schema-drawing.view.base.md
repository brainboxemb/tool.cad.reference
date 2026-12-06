{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.view.base — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.view.base.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/drawing.view.base.md)

[Current command](../commands/drawing.view.base.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/DrawingScale/description ` | See value pair 1 | See value pair 1 |
| ` /properties/scale/description ` | ` "Its scale (when not given, the largest preset at which it lies inside the sheet's drawing\nspace, or 1:1 with nothing to measure); saved either way." ` | ` "Its scale (when not given, the largest preset at which it keeps the room two rows of dimensions\ntake to the sheet's drawing border and title block, or 1:1 with nothing to measure); saved either way." ` |

#### Value pair 1: ` /$defs/DrawingScale/description `

**0.54.1**

```json
"The scale as paper:model text, such as \"1:2\" or \"5:1\", from 1:100000 to 1000:1; spaces round each number are ignored. When not given, the largest ISO 5455 scale at which the view fits the sheet's drawing area."
```

**0.56.0**

```json
"The scale as paper:model text, such as \"1:2\" or \"5:1\", from 1:100000 to 1000:1; spaces round each number are ignored. When not given, the largest preset scale at which the view keeps the room two rows of dimensions take to the sheet's drawing border and title block."
```

Native metadata comparison only; runtime compatibility is not verified.
