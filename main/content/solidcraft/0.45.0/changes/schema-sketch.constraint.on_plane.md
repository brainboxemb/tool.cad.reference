{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.constraint.on_plane — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sketch.constraint.on_plane.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.constraint.on_plane.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "PlaneName": {
        "description": "xy, yz or xz, in any case and either order.",
        "pattern": "^([XxYy][XxYy]|[YyZz][YyZz]|[XxZz][XxZz])$",
        "type": "string"
      },
      "SketchRef": {
        "description": "A sketch's feature id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Hold 3D points on an origin plane.",
    "properties": {
      "plane": {
        "$ref": "#/$defs/PlaneName",
        "description": "The origin plane of the sketch's 3D space."
      },
      "point": {
        "default": null,
        "description": "A 3D point ref: `<curve>.start`, `.end`, `.through`, `.<n>`, or a 3D point's id.",
        "type": [
          "string",
          "null"
        ]
      },
      "points": {
        "default": null,
        "description": "Several 3D point refs, each held on the plane.",
        "items": {
          "type": "string"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "sketch": {
        "$ref": "#/$defs/SketchRef",
        "description": "The sketch (default: the one being edited)."
      }
    },
    "required": [
      "plane"
    ],
    "title": "OnPlaneParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.constraint.on_plane` returns.",
    "properties": {
      "constraints": {
        "description": "The constraint ids, one per point (an existing one when the point already had it).",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "sketch": {
        "description": "The sketch's solve: `{solved, dof}`."
      }
    },
    "required": [
      "constraints",
      "sketch"
    ],
    "title": "OnPlaneResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
