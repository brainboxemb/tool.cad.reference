{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "select.same_surface — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-select.same_surface.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/select.same_surface.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "SurfaceType": {
        "description": "A kind of surface, as Select Same Surface Type tells faces apart.",
        "oneOf": [
          {
            "const": "plane",
            "description": "A flat face.",
            "type": "string"
          },
          {
            "const": "cylinder",
            "description": "A round face of one radius: a hole, a shaft, a fillet along a straight edge.",
            "type": "string"
          },
          {
            "const": "cone",
            "description": "A face that narrows evenly round an axis: a countersink, a chamfer round a hole.",
            "type": "string"
          },
          {
            "const": "sphere",
            "description": "Part of a ball.",
            "type": "string"
          },
          {
            "const": "torus",
            "description": "Part of a ring: a fillet round a hole or a shaft.",
            "type": "string"
          },
          {
            "const": "freeform",
            "description": "Any other surface, such as a loft's walls or a flat face the kernel holds as a spline.",
            "type": "string"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Select every face of a body that lies on the same kind of surface as one of its faces (that face\nincluded), whatever its size, place or radius: all the cylinders of a plate with holes, say. The\nkind is the one the kernel holds the face on, never read off the mesh. `body` and `face` name the\nface together, or `kind` names the kind. Without `face` and `kind` the selected faces give them:\nseveral selected faces each add their own kind on their own body. Without `body`, `kind` searches\nthe bodies selected, or whose faces are. When nothing is of that kind, nothing is selected. A mesh\nbody is refused, as is more than 10,000 faces. What it selects is `select.set`'s own reply. Not an\nundo step.",
    "properties": {
      "body": {
        "default": null,
        "description": "The name of a solid or surface body in the design. Default: the bodies of the selection.",
        "type": [
          "string",
          "null"
        ]
      },
      "face": {
        "default": null,
        "description": "The index of a face of `body`, which must be named too. Default: the selected faces.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "kind": {
        "anyOf": [
          {
            "$ref": "#/$defs/SurfaceType"
          },
          {
            "type": "null"
          }
        ],
        "description": "The kind of surface to select, instead of a `face` that shows it."
      }
    },
    "title": "SameSurfaceParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `select.set` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "selected": {
        "description": "How many items are selected now.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "selected"
    ],
    "title": "SelectSetResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
