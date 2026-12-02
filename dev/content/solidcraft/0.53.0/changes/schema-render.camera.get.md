{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "render.camera.get — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-render.camera.get.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/render.camera.get.md)

[Current command](../commands/render.camera.get.md)

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/RenderCamera/properties/distance/description ` | ` "From the target to the eye, in mm." ` | ` "From the target to the eye, in mm. With fov: 0, the visible height is 0.8 times distance; mm per pixel is that height divided by the image height in pixels." ` |
| ` /$defs/RenderCamera/properties/fov/description ` | ` "Vertical field of view; 0 is orthographic." ` | ` "Vertical field of view in radians; 0 is orthographic, with visible height 0.8 times distance." ` |

Native metadata comparison only; runtime compatibility is not verified.
