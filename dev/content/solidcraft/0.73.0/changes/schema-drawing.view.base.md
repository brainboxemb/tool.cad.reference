{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.view.base — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.view.base.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.base.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/position_mm/description ` | See value pair 1 | See value pair 1 |
| ` /properties/scale/description ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /properties/position_mm/description `

**0.61.0**

```json
"Where its centre goes, in paper millimetres from the sheet's lower-left corner (the sheet's\ncentre when not given)."
```

**0.73.0**

```json
"Where its centre goes, in paper millimetres from the sheet's lower-left corner (when not given,\nthe sheet's centre; with its scale fitted, the middle of the room above, below or beside the\ntitle block when that holds it at a larger preset)."
```

#### Value pair 2: ` /properties/scale/description `

**0.61.0**

```json
"Its scale (when not given, the largest preset at which it keeps the room two rows of dimensions\ntake to the sheet's drawing border and title block, or 1:1 with nothing to measure); saved either way."
```

**0.73.0**

```json
"Its scale. When not given, it follows the sheet's scale if the sheet has one; else it is the\nlargest preset at which it keeps the room two rows of dimensions take to the sheet's drawing\nborder and title block, or 1:1 with nothing to measure, and is saved."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/warnings ` | **Not present** | ` {"description": "A projected view lined up on the other side of its parent than the one asked for, or a flat pattern\nview whose perforations have more holes than a sheet draws.", "items": {"type": "string"}, "type": "array"} ` |

Native metadata comparison only; runtime compatibility is not verified.
