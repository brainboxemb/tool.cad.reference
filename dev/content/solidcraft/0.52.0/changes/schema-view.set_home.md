{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "view.set_home — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-view.set_home.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/view.set_home.md)

[Current command](../commands/view.set_home.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/ViewCamera/description ` | ` "An orbit camera. Angles are in radians, about the up axis." ` | ` "An orbit camera. Angles are in radians, about the frame the camera is in: the design's own FRONT and TOP when it has them, else its up axis." ` |
| ` /$defs/ViewCamera/properties/frame ` | **Not present** | `` {"description": "The design frame the angles are in, as `ui.camera` and the view commands give it: {front, top}, two world axes. Omitted or null: the design's current frame.", "type": ["object", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
