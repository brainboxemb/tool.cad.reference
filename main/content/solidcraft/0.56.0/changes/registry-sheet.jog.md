{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sheet.jog — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-sheet.jog.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/sheet.jog.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "jog",
  "id": "sheet.jog",
  "label": "Jog",
  "panel": "CREATE",
  "params": "line: sketch + curve (a sketch line across a flat panel; followed when the sketch changes) or points: [[x,y,z], [x,y,z]]; offset: expr (the height of the step); measure?: outside|inside|faces (what the offset is measured between: outer face to outer face, inner face to inner face, or a face to the same face; default outside); angle? (default 90 deg, both bends); radius? (default: rule); position?: start|middle|end (where the line sits in the jog, from the line toward the side that moves; default start); stays?: left|right (the side of the line as drawn that stays, seen from the sheet's surface) or fixed?: [x,y,z] on the sheet, on that side (default: the side with more of the sheet joined to it; decided once, as the jog is made, and kept); flip? (step the other way); body? - two bends and a straight wall in one feature; an offset too small for the bends is refused with the smallest that fits",
  "shortcut": null,
  "tab": "SHEET METAL"
}
```

Native metadata comparison only; runtime compatibility is not verified.
