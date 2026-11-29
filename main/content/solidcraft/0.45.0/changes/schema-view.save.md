{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "view.save — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-view.save.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/view.save.md)

[Current command](../commands/view.save.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/SavedViewName/description ` | ` "A name of at most 128 bytes once surrounding spaces are cut." ` | ` "A name of at most 128 characters once surrounding spaces are cut." ` |
| ` /$defs/ViewCamera/properties/roll ` | **Not present** | ` {"default": 0.0, "description": "Rotation about the view direction, in radians. Default: 0.", "type": "number"} ` |
| ` /$defs/ViewCamera/properties/up ` | **Not present** | ` {"default": "z", "description": "The world axis pointing up. Default: z.", "enum": ["z", "y"], "type": "string"} ` |
| ` /properties/camera/description ` | `` "The camera to keep: `{target: [x, y, z], yaw, pitch, distance, fov?}`, finite, with a\ndistance above 0." `` | `` "The camera to keep: `{target: [x, y, z], yaw, pitch, distance, fov?, roll?, up?}`,\nfinite, with a distance above 0. Up is \"z\" or \"y\"." `` |
| ` /properties/name/description ` | ` "The view's name, at most 128 bytes once surrounding spaces are cut. Default: \"Named View\"\nand the first number no view's name has. A value that is not text is reported, though the\nhandler would read it as left out." ` | ` "The view's name, at most 128 characters once surrounding spaces are cut. Default: \"Named View\"\nand the first number no view's name has. A value that is not text is reported, though the\nhandler would read it as left out." ` |

Native metadata comparison only; runtime compatibility is not verified.
