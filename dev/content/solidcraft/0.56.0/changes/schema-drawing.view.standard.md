{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.view.standard — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.view.standard.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/drawing.view.standard.md)

[Current command](../commands/drawing.view.standard.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/DrawingScale/description ` | See value pair 1 | See value pair 1 |
| ` /properties/gap_mm/description ` | See value pair 2 | See value pair 2 |
| ` /properties/scale/description ` | ` "The scale they are all drawn at (when not given, the largest preset at which all of them lie\ninside the sheet's drawing space and off its title block); saved either way." ` | `` "The scale they are all drawn at (when not given, the largest preset at which they keep `gap_mm` to the\nsheet's border and title block and twice it between them); saved either way." `` |

#### Value pair 1: ` /$defs/DrawingScale/description `

**0.54.1**

```json
"The scale as paper:model text, such as \"1:2\" or \"5:1\", from 1:100000 to 1000:1; spaces round each number are ignored. When not given, the largest ISO 5455 scale at which the view fits the sheet's drawing area."
```

**0.56.0**

```json
"The scale as paper:model text, such as \"1:2\" or \"5:1\", from 1:100000 to 1000:1; spaces round each number are ignored. When not given, the largest preset scale at which the view keeps the room two rows of dimensions take to the sheet's drawing border and title block."
```

#### Value pair 2: ` /properties/gap_mm/description `

**0.54.1**

```json
"The paper gap between neighbouring views, 0 to 1000 mm (20 when not given)."
```

**0.56.0**

```json
"The least paper gap from each view to the sheet's border and title block, 0 to 1000 mm (when not given,\nthe room one row of dimensions takes, with the main view at most a third of the sheet's width, down to two\nthirds of the scale at which they fit 20 mm apart; else 20 mm between the views and none to the border); the\nviews keep twice it between them."
```

Native metadata comparison only; runtime compatibility is not verified.
