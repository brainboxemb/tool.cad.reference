{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sheet.recognize — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-sheet.recognize.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/sheet.recognize.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "convert_sheet",
  "id": "sheet.recognize",
  "label": "Recognize Sheet Metal",
  "panel": "CREATE",
  "params": "body (sheet metal already: a shell, a plate, an imported part, of one even thickness); face?: [x,y,z] on a face, or its name from model.faces, whose side is the sheet's surface (default: the body's largest face's side); skip?: [faces left out]; bends?: [[x,y,z] on sharp edges]; rule? | new_rule?: name (a new rule of the body's own thickness and the radius most of its modelled bends have, the rest the active rule's). (#6748) The body becomes the rule's sheet with no picks: a cylinder modelled between two planes is a bend, other cylinders and cones are rolls, every other sharp edge is cut open with the rule's gap but the `bends`; a body of walls of two thicknesses is refused, naming them (Convert takes its surfaces). sheet.measure_body reads what Recognize reads",
  "shortcut": null,
  "tab": "SHEET METAL"
}
```

Native metadata comparison only; runtime compatibility is not verified.
