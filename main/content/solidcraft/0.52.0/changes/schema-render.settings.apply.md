{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "render.settings.apply — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-render.settings.apply.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/render.settings.apply.md)

[Current command](../commands/render.settings.apply.md)

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/RenderCamera/description ` | ` "A render camera orbiting a target point. Lengths are in mm and angles in radians, measured in the frame of the up axis." ` | `` "A render camera orbiting a target point. Lengths are in mm and angles in radians, about the design frame in `frame` when there is one, else about the up axis." `` |
| ` /$defs/RenderCamera/properties/frame ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /$defs/RenderCamera/properties/frame `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "The design's own frame the angles are in (#6455): {front, top}, two world axes at right angles. Omitted or null: the up axis. A frame that is not two principal axes at right angles reads as none.",
  "type": [
    "object",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
