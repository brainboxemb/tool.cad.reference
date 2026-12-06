{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.view.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.view.edit.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/drawing.view.edit.md)

[Current command](../commands/drawing.view.edit.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/DrawingScale/description ` | See value pair 1 | See value pair 1 |
| ` /$defs/ViewSet/properties/rotation ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/DrawingScale/description `

**0.54.1**

```json
"The scale as paper:model text, such as \"1:2\" or \"5:1\", from 1:100000 to 1000:1; spaces round each number are ignored. When not given, the largest ISO 5455 scale at which the view fits the sheet's drawing area."
```

**0.56.0**

```json
"The scale as paper:model text, such as \"1:2\" or \"5:1\", from 1:100000 to 1000:1; spaces round each number are ignored. When not given, the largest preset scale at which the view keeps the room two rows of dimensions take to the sheet's drawing border and title block."
```

#### Value pair 2: ` /$defs/ViewSet/properties/rotation `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "default": null,
  "description": "How far it is turned on its sheet about its centre, in degrees anticlockwise (#13044): any angle,\nkept as 0 up to 360 to 0.01°; 0 turns it back. Its lines, dimensions, notes and balloons turn with\nit, the way it looks doesn't, and a view lined up with it, or it with its parent, is placed apart\nwhere it is.",
  "format": "double",
  "type": "number"
}
```

Native metadata comparison only; runtime compatibility is not verified.
