{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "surface.offset_curve — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-surface.offset_curve.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.offset_curve.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "OffsetCurveFrom": {
        "anyOf": [
          {
            "properties": {
              "body": {
                "description": "The body the edge belongs to, which must be the face's body: any other name is refused. Default: the face's body.",
                "type": "string"
              },
              "edge": {
                "$ref": "#/$defs/Point3"
              }
            },
            "required": [
              "edge"
            ],
            "type": "object"
          },
          {
            "properties": {
              "curve": {
                "type": "string"
              },
              "sketch": {
                "type": [
                  "string",
                  "integer"
                ]
              }
            },
            "required": [
              "sketch",
              "curve"
            ],
            "type": "object"
          }
        ],
        "description": "What to offset: {edge: [x, y, z], body?} (the edge of the face nearest that point [x, y, z] in mm; refused when no edge of the face is near it) or {sketch: id or name, curve: id} (a curve or 3D curve of another sketch, earlier in the timeline than the active sketch, lying on the face)."
      },
      "Point3": {
        "anyOf": [
          {
            "items": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "properties": {
              "x": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              },
              "y": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              },
              "z": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              }
            },
            "required": [
              "x",
              "y",
              "z"
            ],
            "type": "object"
          }
        ],
        "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Add a curve to the active sketch at `distance` from an edge of a face, or from a curve lying on\nthe face, measured along the face (each point is that far along the straightest path on the\nface that leaves the source square to it), as a linked 3D curve that follows the face and the\nsource. On a plane it is the ordinary offset; on a cylinder, cone or extrusion it is the offset\nin the face unrolled flat, exactly. Where the offset would leave the face it stops at the\nface's edge. One undo step.",
    "properties": {
      "body": {
        "default": null,
        "description": "The face's body, by name. Default: the body nearest the `face` point. A name no body has is\nread as left out, and so is anything that is not text.",
        "type": [
          "string",
          "null"
        ]
      },
      "distance": {
        "description": "How far along the face, in mm (more than 0).",
        "exclusiveMinimum": 0.0,
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "face": {
        "anyOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "type": "null"
          }
        ],
        "description": "A point [x, y, z] in mm on the face: it picks the face (the body's face nearest it). From a\nsketch curve it also picks the side: the offset goes toward the side of the curve that the\npoint is on, and a point on the curve itself is refused. From an edge the point does not pick\nthe side: the offset always goes into the face."
      },
      "from": {
        "$ref": "#/$defs/OffsetCurveFrom",
        "description": "What to offset."
      },
      "tolerance": {
        "default": null,
        "description": "How far (mm, more than 0) the fitted cubic B-spline may be from the true offset, measured\nbetween the points it is made through. Default: 0.01. A straight offset comes out exactly\nstraight; a circular one is a spline within the tolerance.",
        "exclusiveMinimum": 0.0,
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "face",
      "from",
      "distance"
    ],
    "title": "OffsetCurveParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `surface.offset_curve` returns.",
    "properties": {
      "clipped": {
        "description": "True when the face's boundary cut the offset short (it would have left the face), false\nwhen the offset runs the source's whole length.",
        "type": "boolean"
      },
      "created": {
        "description": "What the command added to the sketch, as every sketch command reports it (the engine adds\nit): `{points, curves, constraints, dimensions}`, and `wires` when there are any."
      },
      "curves": {
        "description": "The ids of the curves it made.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "deviation": {
        "description": "The largest distance (mm) found between the curve (a cubic B-spline through the exact\noffset points) and the true offset, measured between the points it was made through.",
        "format": "double",
        "type": "number"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "link": {
        "description": "The link's id (`j1`).",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "points": {
        "description": "The ids of the points it made.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "wires": {
        "description": "The ids of the wires it made.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "link",
      "curves",
      "points",
      "wires",
      "deviation",
      "clipped"
    ],
    "title": "OffsetCurveResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
