{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "form.edit_face.move — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-form.edit_face.move.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/form.edit_face.move.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "move",
  "id": "form.edit_face.move",
  "label": "Move Points by Expression",
  "panel": "",
  "params": "vertices: [point numbers in the Form]; by: [x,y,z] numbers in mm or length expressions, along axes; weights?: 0..1 for each point, how much of the move it takes (1); axes?: three unit directions at right angles, in the world (X, Y, Z); points?: surface (default: the points on the surface, as a drag moves them) | control; positions?: [[x,y,z]] where each point goes first, in the world (a turn or scale made in the same step). Only while Edit Face is open in Form mode: Finish keeps the expressions in the Edit Face, so it follows the design's parameters. One Form undo step",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
