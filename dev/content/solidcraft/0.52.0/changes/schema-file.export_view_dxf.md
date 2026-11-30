{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "file.export_view_dxf — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-file.export_view_dxf.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/file.export_view_dxf.md)

[Current command](../commands/file.export_view_dxf.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/Camera/description ` | ` "A camera orbiting a target point, as the view commands give it back. Angles are in radians, measured in the frame of the up axis." ` | `` "A camera orbiting a target point, as the view commands give it back. Angles are in radians, about the design frame in `frame` when there is one, else about the up axis." `` |
| ` /$defs/Camera/properties/frame ` | See value pair 2 | See value pair 2 |
| ` /$defs/DxfSectionPlane ` | See value pair 3 | See value pair 3 |
| ` /properties/section ` | See value pair 4 | See value pair 4 |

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

#### Value pair 3: ` /$defs/DxfSectionPlane `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "additionalProperties": false,
  "description": "One plane a view DXF is cut with ([`ExportViewDxfParams::section`]).",
  "properties": {
    "normal": {
      "description": "The side left out; any length but zero.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "origin": {
      "description": "A point on the plane, in mm.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "origin",
    "normal"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /properties/section `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "The planes the view is cut with, as Section Analysis cuts it: what lies on the normal side\nof any one is left out, and the cut faces' outlines are drawn (#22913). Default: the\nsession's Section Analysis planes; `[]` draws the bodies whole.",
  "items": {
    "$ref": "#/$defs/DxfSectionPlane"
  },
  "maxItems": 6,
  "type": [
    "array",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
