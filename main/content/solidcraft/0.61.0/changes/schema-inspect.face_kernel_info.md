{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "inspect.face_kernel_info — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-inspect.face_kernel_info.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.face_kernel_info.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What the kernel holds for one face (`inspect.face_kernel_info`).",
    "properties": {
      "body": {
        "description": "The body, by name.",
        "type": "string"
      },
      "face": {
        "description": "The face's zero-based index, in `model.faces` order.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "body",
      "face"
    ],
    "title": "FaceKernelInfoParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "FaceCone": {
        "description": "A conical face's apex, axis and half-angle, in the design's world coordinates.",
        "properties": {
          "apex": {
            "description": "The apex, where the cone narrows to a point (mm, world coordinates). It may lie off the\nface, as a frustum's does.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "axis": {
            "description": "The axis direction, a unit vector from the apex into the cone (towards its wide end).\nIts sign is defined: two cones that open the same way have the same axis.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "half_angle_deg": {
            "description": "The half-angle between the axis and the cone's side (degrees, more than 0 and less\nthan 90).",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "apex",
          "axis",
          "half_angle_deg"
        ],
        "type": "object"
      },
      "FaceCylinder": {
        "description": "A cylindrical face's axis and radius.",
        "properties": {
          "axis": {
            "description": "The axis direction, a unit vector.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "origin": {
            "description": "A point on the axis.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "radius": {
            "description": "The radius (mm).",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "origin",
          "axis",
          "radius"
        ],
        "type": "object"
      },
      "FaceSphere": {
        "description": "A spherical face's centre and radius, in the design's world coordinates.",
        "properties": {
          "center": {
            "description": "The sphere's centre (mm, world coordinates).",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "radius": {
            "description": "The radius (mm, more than 0).",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "center",
          "radius"
        ],
        "type": "object"
      },
      "FaceTorus": {
        "description": "A toroidal face's centre, axis and radii, in the design's world coordinates.",
        "properties": {
          "axis": {
            "description": "The axis the ring turns about, a unit vector. Its sign is not defined: compare two\ntori's axes up to sign (`|a · b|` near 1).",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "center": {
            "description": "The centre of the ring (mm, world coordinates).",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "major": {
            "description": "The major radius: from the axis to the centre of the tube (mm, more than 0).",
            "format": "double",
            "type": "number"
          },
          "minor": {
            "description": "The minor radius: the tube's (mm, more than 0). Usually less than `major`; a face held\nas a tube that reaches the axis can have it larger.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "center",
          "axis",
          "major",
          "minor"
        ],
        "type": "object"
      },
      "KernelBlendKind": {
        "description": "The definition a `blend` face is held by.",
        "enum": [
          "procedural",
          "exact_round",
          "offset",
          "blend_offset"
        ],
        "type": "string"
      },
      "KernelCurveKind": {
        "description": "The curve label the kernel stores an edge (or a revolved profile) on.",
        "oneOf": [
          {
            "enum": [
              "line",
              "circle",
              "ellipse",
              "polyline",
              "spline",
              "nurbs"
            ],
            "type": "string"
          },
          {
            "const": "intersection",
            "description": "The intersection of two surfaces, traced.",
            "type": "string"
          }
        ]
      },
      "KernelEdgeCurves": {
        "description": "How many of a face's edges lie on one kind of curve.",
        "properties": {
          "count": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "curve": {
            "$ref": "#/$defs/KernelCurveKind"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          }
        },
        "required": [
          "curve",
          "count"
        ],
        "type": "object"
      },
      "KernelFaceKind": {
        "description": "The surface label the kernel stores a face on. A flat face held as a B-spline is a `spline`:\nthe label is read, not the face's shape.",
        "oneOf": [
          {
            "enum": [
              "cylinder",
              "cone",
              "sphere",
              "torus"
            ],
            "type": "string"
          },
          {
            "const": "plane",
            "description": "A plane given by a frame.",
            "type": "string"
          },
          {
            "const": "plane_through",
            "description": "A plane given by three points, as its producer held it.",
            "type": "string"
          },
          {
            "const": "ball_patch",
            "description": "The rational patch on a sphere where three equal rounds meet.",
            "type": "string"
          },
          {
            "const": "spline",
            "description": "A non-rational B-spline surface.",
            "type": "string"
          },
          {
            "const": "nurbs",
            "description": "A rational B-spline (NURBS) surface.",
            "type": "string"
          },
          {
            "const": "revolution",
            "description": "A profile revolved about an axis and placed.",
            "type": "string"
          },
          {
            "const": "blend",
            "description": "A blend held by its definition (`blend` says which).",
            "type": "string"
          },
          {
            "const": "sweep",
            "description": "A screw-swept wall (a thread flank, a coil) held by its definition.",
            "type": "string"
          },
          {
            "const": "mesh",
            "description": "The one face of a mesh body.",
            "type": "string"
          },
          {
            "const": "other",
            "description": "Anything else the kernel holds.",
            "type": "string"
          }
        ]
      },
      "KernelFeatureTime": {
        "description": "A feature of the timeline and how long its last build took.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "id": {
            "description": "The feature's id.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "ms": {
            "description": "How long its last build took (ms). A design opened from a file keeps the times it was saved\nwith until the feature is built again; `null` when the feature has no result.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "name": {
            "description": "Its name in the timeline.",
            "type": "string"
          }
        },
        "required": [
          "id",
          "name",
          "ms"
        ],
        "type": "object"
      },
      "KernelSplineNet": {
        "description": "The spline net a face's (u, v) are on.",
        "properties": {
          "degree": {
            "description": "The degree along u and along v.",
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "knots": {
            "description": "Knots along u and along v, each counted as often as it is repeated.",
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "points": {
            "description": "Control points along u and along v.",
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "rational": {
            "description": "Whether it is rational (NURBS).",
            "type": "boolean"
          }
        },
        "required": [
          "degree",
          "points",
          "knots",
          "rational"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `inspect.face_kernel_info` returns.",
    "properties": {
      "area": {
        "description": "Its area (mm²); `null` when it could not be measured.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "blend": {
        "anyOf": [
          {
            "$ref": "#/$defs/KernelBlendKind"
          },
          {
            "type": "null"
          }
        ],
        "description": "For a `blend` face: the definition it is held by."
      },
      "body": {
        "type": "string"
      },
      "body_built_by": {
        "anyOf": [
          {
            "$ref": "#/$defs/KernelFeatureTime"
          },
          {
            "type": "null"
          }
        ],
        "description": "The feature that last built the body."
      },
      "cone": {
        "anyOf": [
          {
            "$ref": "#/$defs/FaceCone"
          },
          {
            "type": "null"
          }
        ],
        "description": "For a conical face: its apex, axis and half-angle."
      },
      "cylinder": {
        "anyOf": [
          {
            "$ref": "#/$defs/FaceCylinder"
          },
          {
            "type": "null"
          }
        ],
        "description": "For a cylindrical face: its axis and radius."
      },
      "domain": {
        "description": "The modelled rectangle in its (u, v): `[[u0, u1], [v0, v1]]`.",
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": [
          "array",
          "null"
        ]
      },
      "edge_curves": {
        "description": "How many of its edges lie on each kind of curve.",
        "items": {
          "$ref": "#/$defs/KernelEdgeCurves"
        },
        "type": "array"
      },
      "edges": {
        "description": "Distinct edges of its loops.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "exact": {
        "description": "Whether the name follows the face's exact history.",
        "type": "boolean"
      },
      "face": {
        "description": "The face's index.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "forward": {
        "description": "Whether its normal in its shell runs with the surface's natural normal; `null` when no\nshell uses it or the kernel does not say.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "kind": {
        "$ref": "#/$defs/KernelFaceKind",
        "description": "The surface label the kernel stores it on."
      },
      "loops": {
        "description": "Its loops: one outer, the rest inner.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "made_by": {
        "anyOf": [
          {
            "$ref": "#/$defs/KernelFeatureTime"
          },
          {
            "type": "null"
          }
        ],
        "description": "The feature that made the face, read from its name (`F<id>:…`); `null` when the name does\nnot say. The kernel keeps no time per face: `ms` is the whole feature's."
      },
      "name": {
        "description": "Its persistent name; `null` when it has none.",
        "type": [
          "string",
          "null"
        ]
      },
      "net": {
        "anyOf": [
          {
            "$ref": "#/$defs/KernelSplineNet"
          },
          {
            "type": "null"
          }
        ],
        "description": "The spline net its (u, v) are on, when that is a spline."
      },
      "nurbs_form": {
        "description": "Whether the face is parameterised on a NURBS form kept beside its label.",
        "type": "boolean"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "profile": {
        "anyOf": [
          {
            "$ref": "#/$defs/KernelCurveKind"
          },
          {
            "type": "null"
          }
        ],
        "description": "For a `revolution` face: its profile's curve."
      },
      "seam_edges": {
        "description": "Edges its loops run along twice (seams).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "sphere": {
        "anyOf": [
          {
            "$ref": "#/$defs/FaceSphere"
          },
          {
            "type": "null"
          }
        ],
        "description": "For a spherical face: its centre and radius."
      },
      "tolerance": {
        "description": "The largest tolerance of its edges and vertices (mm).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "torus": {
        "anyOf": [
          {
            "$ref": "#/$defs/FaceTorus"
          },
          {
            "type": "null"
          }
        ],
        "description": "For a toroidal face: its centre, axis and radii."
      },
      "vertices": {
        "description": "Distinct vertices of its loops.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "body",
      "face",
      "name",
      "exact",
      "kind",
      "nurbs_form",
      "forward",
      "loops",
      "edges",
      "seam_edges",
      "vertices",
      "edge_curves",
      "domain",
      "tolerance",
      "area",
      "made_by",
      "body_built_by"
    ],
    "title": "FaceKernelInfo",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
