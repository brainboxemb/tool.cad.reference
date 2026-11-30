{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "scan.align — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-scan.align.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/scan.align.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "IdOrName": {
        "description": "A feature's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Align a point cloud or mesh occurrence(s) by defining a 3-2-1 source datum frame (primary\nplane, in-plane secondary direction, and projected origin) and mapping it rigidly (`det = +1`)\nonto the model origin frame or an explicit target frame.\n\nPass `preview: true` to compute the fit residuals, source/target frames, and rigid transform\nwithout modifying the document.",
    "properties": {
      "capture": {
        "default": null,
        "description": "For occurrence targets: `true` (default) captures the new placement in one undo step;\n`false` stores it as a pending move (like `occurrence.align`).",
        "type": [
          "boolean",
          "null"
        ]
      },
      "cloud": {
        "anyOf": [
          {
            "$ref": "#/$defs/IdOrName"
          },
          {
            "type": "null"
          }
        ],
        "description": "Point cloud to align, by id or name. Give `cloud` or occurrence target keys, not both."
      },
      "direction": {
        "description": "Secondary direction (projected into the primary plane):\n- `{\"from\": [x,y,z], \"to\": [x,y,z]}` (two distinct points),\n- `{\"vector\": [x,y,z]}` (explicit non-zero vector),\n- `{\"edge\": [x,y,z]}` (a point on a straight model edge; curved edges are rejected), or\n- an axis name (`\"X\"`, `\"Y\"`, `\"Z\"`, `\"-X\"`, `\"-Y\"`, `\"-Z\"`, or a construction axis name)."
      },
      "flip_direction": {
        "default": null,
        "description": "Reverse the projected in-plane direction (`X`) while keeping a right-handed frame (`det = +1`).",
        "type": [
          "boolean",
          "null"
        ]
      },
      "flip_normal": {
        "default": null,
        "description": "Reverse the primary plane normal (`Z`) while keeping a right-handed frame (`det = +1`).",
        "type": [
          "boolean",
          "null"
        ]
      },
      "move_grounded": {
        "default": null,
        "description": "For occurrence targets: allow aligning grounded occurrences. Default: `false`.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "occurrence": {
        "anyOf": [
          {
            "$ref": "#/$defs/IdOrName"
          },
          {
            "type": "null"
          }
        ],
        "description": "Single occurrence to align, by id or name."
      },
      "occurrences": {
        "default": null,
        "description": "One or more occurrences to align, by id or name (1..64)."
      },
      "origin": {
        "description": "Explicit source frame origin `[x, y, z]` (or `\"origin\"` for `[0, 0, 0]`), projected\northogonally onto the primary plane."
      },
      "path": {
        "default": null,
        "description": "Single occurrence path `[parent_id, ..., occurrence_id]` (1..64 ids).",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "paths": {
        "default": null,
        "description": "One or more occurrence paths `[[ids...], ...]` (1..64 paths).",
        "items": {
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "plane": {
        "description": "Primary plane on the scan:\n- `{\"points\": [[x,y,z], ...]}` (at least 3 noncollinear sample points for least-squares fit),\n- a plane name (`\"XY\"`, `\"XZ\"`, `\"YZ\"`, or a construction plane name),\n- `{\"origin\": [x,y,z], \"normal\": [x,y,z]}`, or\n- `{\"face\": [x,y,z]}` (a point on a planar face)."
      },
      "preview": {
        "default": null,
        "description": "`true` computes fit statistics and placement without changing the document. Default: `false`.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "target": {
        "default": null,
        "description": "Target frame to align onto. Default: world origin frame (`XY` plane, `+X` direction,\n`[0, 0, 0]` origin). Accepts `\"world\"`, `\"XY\"|\"XZ\"|\"YZ\"`, a construction plane name, or\n`{\"origin\": [x,y,z], \"x_axis\": [x,y,z], \"z_axis\": [x,y,z]}`."
      },
      "tolerance": {
        "default": null,
        "description": "Planarity and degeneracy tolerance in mm. Default: `1e-6`.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "plane",
      "direction",
      "origin"
    ],
    "title": "ScanAlignParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ScanFrameInfo": {
        "description": "Right-handed orthonormal 3D frame (`x × y = z`, `det = +1`).",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "origin": {
            "description": "Frame origin, in mm.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "x_axis": {
            "description": "Unit X axis.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "y_axis": {
            "description": "Unit Y axis (`z_axis × x_axis`).",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "z_axis": {
            "description": "Unit Z axis (plane normal).",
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
          "x_axis",
          "y_axis",
          "z_axis"
        ],
        "type": "object"
      },
      "ScanOriginInfo": {
        "description": "Explicit source origin and its orthogonal projection onto the primary plane (in mm).",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "off_plane_distance_mm": {
            "description": "Unsigned distance from `raw_origin` to the primary plane, in mm.",
            "format": "double",
            "type": "number"
          },
          "projected_origin": {
            "description": "Orthogonal projection onto the primary plane, in mm.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "raw_origin": {
            "description": "Original picked/supplied origin point, in mm.",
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
          "raw_origin",
          "projected_origin",
          "off_plane_distance_mm"
        ],
        "type": "object"
      },
      "ScanPlaneFitInfo": {
        "description": "Primary plane fit and unsigned residual statistics (in mm).",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "is_planar": {
            "description": "Whether `max_abs_residual_mm <= tolerance`.",
            "type": "boolean"
          },
          "max_abs_residual_mm": {
            "description": "Maximum absolute point-to-plane distance, in mm.",
            "format": "double",
            "type": "number"
          },
          "normal": {
            "description": "Unit plane normal (before optional `flip_normal`).",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "origin": {
            "description": "Point on the plane (centroid of samples for fitted planes), in mm.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "rms_residual_mm": {
            "description": "Root-mean-square of unsigned point-to-plane distances, in mm.",
            "format": "double",
            "type": "number"
          },
          "sample_count": {
            "description": "Number of sample points (`0` for an existing explicit plane).",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "origin",
          "normal",
          "sample_count",
          "rms_residual_mm",
          "max_abs_residual_mm",
          "is_planar"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `scan.align` returns (for both `preview: true` and applied alignment).",
    "properties": {
      "cloud": {
        "description": "Aligned point cloud id, when `target_kind == \"cloud\"`.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "composed_matrix": {
        "description": "For point clouds: the final composed placement matrix (16 row-major numbers).",
        "items": {
          "format": "double",
          "type": "number"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "composed_transform": {
        "description": "For point clouds: the final composed placement (column-major 4×4 `m[col][row]`).",
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 4,
          "minItems": 4,
          "type": "array"
        },
        "maxItems": 4,
        "minItems": 4,
        "type": [
          "array",
          "null"
        ]
      },
      "determinant": {
        "description": "Determinant of the 3×3 rotation matrix (guaranteed `+1.0` within tolerance).",
        "format": "double",
        "type": "number"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "moved_names": {
        "description": "Human-readable names of everything that moved (or will move in preview).",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "occurrences": {
        "description": "Aligned occurrence ids, when `target_kind == \"occurrences\"`.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "origin": {
        "$ref": "#/$defs/ScanOriginInfo",
        "description": "Raw and projected source origin in mm."
      },
      "orthogonality_error": {
        "description": "Maximum absolute entry of `RᵀR − I`.",
        "format": "double",
        "type": "number"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "paths": {
        "description": "Aligned occurrence paths, when `target_kind == \"occurrences\"`.",
        "items": {
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "type": "array"
      },
      "pending": {
        "description": "For occurrence targets: whether the move was left pending (`capture: false`).",
        "type": [
          "boolean",
          "null"
        ]
      },
      "plane": {
        "$ref": "#/$defs/ScanPlaneFitInfo",
        "description": "Primary plane fit and unsigned residuals in mm."
      },
      "preview": {
        "description": "Whether this call only previewed without modifying the document.",
        "type": "boolean"
      },
      "shared": {
        "description": "Shared child occurrence paths that also move in other instances of their parent component.",
        "items": {
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "type": "array"
      },
      "source_frame": {
        "$ref": "#/$defs/ScanFrameInfo",
        "description": "Resolved right-handed source frame."
      },
      "target_frame": {
        "$ref": "#/$defs/ScanFrameInfo",
        "description": "Resolved right-handed target frame."
      },
      "target_kind": {
        "description": "Target kind: `\"cloud\"` or `\"occurrences\"`.",
        "type": "string"
      },
      "world_matrix": {
        "description": "World-space proper rigid delta as 16 row-major numbers.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "type": "array"
      },
      "world_transform": {
        "description": "World-space proper rigid delta (column-major 4×4 `m[col][row]`, matching `solidcraft_doc::Mat`).",
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 4,
          "minItems": 4,
          "type": "array"
        },
        "maxItems": 4,
        "minItems": 4,
        "type": "array"
      }
    },
    "required": [
      "preview",
      "target_kind",
      "moved_names",
      "plane",
      "origin",
      "source_frame",
      "target_frame",
      "world_transform",
      "world_matrix",
      "determinant",
      "orthogonality_error"
    ],
    "title": "ScanAlignResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
