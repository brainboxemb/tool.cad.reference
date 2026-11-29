{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "frame.plate — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-frame.plate.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/frame.plate.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "frame_plate",
  "id": "frame.plate",
  "label": "Mounting Plate",
  "panel": "CREATE",
  "params": "face: [x,y,z] on a planar support face (world mm); body?, index?, path?: exact face pick; shape?: rectangle (default) | round; width,height: rectangle length expressions | diameter: round length expression; thickness: positive length expression; offset?, x_offset?, y_offset?: signed length expressions, default 0; angle?: angle expression, default 0; holes?: {pattern: none} (default) | {pattern: rectangle, diameter, pitch_x, pitch_y} (four holes) | {pattern: circle, diameter, pitch_diameter, count: 2…128, angle?}. A mounting/base plate or bolted end flange, kept as a separate body centred on the current face's area centroid, extending along its outward normal; holes must be inside its perimeter and separate. Does not drill the support. name?, body_name?, body_names?, participants? (ignored)",
  "shortcut": null,
  "tab": "WELDMENTS"
}
```

Native metadata comparison only; runtime compatibility is not verified.
