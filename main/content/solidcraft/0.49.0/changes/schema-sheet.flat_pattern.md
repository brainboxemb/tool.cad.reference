{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "sheet.flat_pattern — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-sheet.flat_pattern.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/sheet.flat_pattern.md)

[Current command](../commands/sheet.flat_pattern.md)

## Output: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /$defs/FlatBead ` | See value pair 1 | See value pair 1 |
| ` /$defs/FlatBeadDirection ` | **Not present** | ` {"description": "Which side a formed bead stands out of: up out of the sheet's surface, the side the flat is\ndrawn from, or down out of the other.", "enum": ["up", "down"], "type": "string"} ` |
| ` /properties/beads ` | **Not present** | ` {"description": "Left out when there are none.", "items": {"$ref": "#/$defs/FlatBead"}, "type": "array"} ` |

#### Value pair 1: ` /$defs/FlatBead `

**0.48.1**

Not present.

**0.49.0**

```json
{
  "description": "A formed bead (`sheet.bead`): pressed after cutting, not in the outline (the blank is flat).",
  "properties": {
    "angle_deg": {
      "format": "double",
      "type": "number"
    },
    "base_radius": {
      "description": "The inner radii of its bends at the base and at the crown, and each end ramp's length, in\nmm.",
      "format": "double",
      "type": "number"
    },
    "crown_length": {
      "format": "double",
      "type": "number"
    },
    "crown_radius": {
      "format": "double",
      "type": "number"
    },
    "crown_width": {
      "description": "Its crown's width and length between the virtual sharps, in mm.",
      "format": "double",
      "type": "number"
    },
    "curve": {
      "type": "string"
    },
    "depth": {
      "description": "Its depth and width on the side it stands out of, in mm, and its flanks' angle to the\nface, in degrees.",
      "format": "double",
      "type": "number"
    },
    "direction": {
      "$ref": "#/$defs/FlatBeadDirection"
    },
    "end": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "end_length": {
      "format": "double",
      "type": "number"
    },
    "feature": {
      "description": "The `sheet.bead` feature's id, and the sketch curve its centreline is.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "footprint": {
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "maxItems": 4,
      "minItems": 4,
      "type": "array"
    },
    "start": {
      "description": "Its centreline's ends, where the end ramps meet the face, and its footprint's four corners.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "width": {
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "feature",
    "curve",
    "direction",
    "start",
    "end",
    "footprint",
    "depth",
    "width",
    "angle_deg",
    "crown_width",
    "crown_length",
    "base_radius",
    "crown_radius",
    "end_length"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
