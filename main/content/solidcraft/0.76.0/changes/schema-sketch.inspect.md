{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "sketch.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-sketch.inspect.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /$defs/ProfilePiece ` | See value pair 1 | See value pair 1 |
| ` /$defs/SketchProfile/properties/hole_pieces ` | **Not present** | `` {"description": "The trimmed boundary pieces of each hole's loop, in clockwise loop order (aligned with `holes`).", "items": {"items": {"$ref": "#/$defs/ProfilePiece"}, "type": "array"}, "type": "array"} `` |
| ` /$defs/SketchProfile/properties/outer_pieces ` | **Not present** | ` {"description": "The trimmed boundary pieces of its outer loop, in counter-clockwise loop order.", "items": {"$ref": "#/$defs/ProfilePiece"}, "type": "array"} ` |
| ` /$defs/SketchProfile/required ` | ` ["index", "area_mm2", "centroid_sketch", "curves", "holes"] ` | ` ["index", "area_mm2", "centroid_sketch", "curves", "holes", "outer_pieces", "hole_pieces"] ` |

#### Value pair 1: ` /$defs/ProfilePiece `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "description": "One trimmed boundary piece of a profile loop, in the loop's direction of travel.",
  "properties": {
    "curve": {
      "description": "The sketch curve this piece lies on.",
      "type": "string"
    },
    "end": {
      "description": "End point `[x, y]` in the sketch's plane (mm).",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "params": {
      "description": "Normalized parameter range `[t_start, t_end]` on the curve:\nlines, arcs and conics run in `[0.0, 1.0]` along the curve's stored direction; circles start\nat angle `0` (`center + [radius, 0]`) and run counter-clockwise to `1.0`; ellipses and\nmulti-span splines use `(segment + u) / segment_count`; free-form curves without exact spans\nuse arc-length fraction in `[0.0, 1.0]`. A piece crossing the seam of a closed curve continues\npast `1.0`; `t_start > t_end` means the loop traverses the curve backwards.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "start": {
      "description": "Start point `[x, y]` in the sketch's plane (mm).",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    }
  },
  "required": [
    "curve",
    "start",
    "end",
    "params"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
