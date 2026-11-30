{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "view.normal_to — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-view.normal_to.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/view.normal_to.md)

[Current command](../commands/view.normal_to.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/Camera/description ` | ` "A camera orbiting a target point, as the view commands give it back. Angles are in radians, measured in the frame of the up axis." ` | `` "A camera orbiting a target point, as the view commands give it back. Angles are in radians, about the design frame in `frame` when there is one, else about the up axis." `` |
| ` /$defs/Camera/properties/frame ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /$defs/Camera/properties/frame `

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

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/Camera/description ` | ` "A camera orbiting a target point, as the view commands give it back. Angles are in radians, measured in the frame of the up axis." ` | `` "A camera orbiting a target point, as the view commands give it back. Angles are in radians, about the design frame in `frame` when there is one, else about the up axis." `` |
| ` /$defs/Camera/properties/frame ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /$defs/Camera/properties/frame `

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
