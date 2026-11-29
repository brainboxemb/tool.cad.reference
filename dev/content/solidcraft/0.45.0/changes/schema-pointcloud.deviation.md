{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "pointcloud.deviation — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-pointcloud.deviation.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/pointcloud.deviation.md)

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
    "description": "Measure how far each point of a point cloud lies from a body, on the body's exact faces as\nthey are trimmed (their edges and vertices included), never on a mesh. The cloud and the body\nare measured where they are placed now; nothing in the design changes. Distances are sampled\nat the points only: they say nothing about parts of the body that no point lies near.",
    "properties": {
      "body": {
        "description": "The body to measure against, by name. A mesh body is refused: its triangles are not\nexact faces.",
        "type": "string"
      },
      "cloud": {
        "$ref": "#/$defs/IdOrName",
        "description": "The point cloud, by id or name."
      },
      "faces": {
        "default": null,
        "description": "Measure against only these faces of the body, by index as `model.faces` lists them.\nDefault: every face. Distances to a face set are always unsigned.",
        "items": {
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 100000,
        "type": [
          "array",
          "null"
        ]
      },
      "max_samples": {
        "default": null,
        "description": "The most points measured: 1 to 2000000 (default 100000). A cloud with more points is\nsampled at every n-th point, with n the smallest whole number that keeps the count within\nthis limit, starting at the first point.",
        "maximum": 2000000.0,
        "minimum": 1.0,
        "type": [
          "number",
          "null"
        ]
      },
      "per_point": {
        "default": null,
        "description": "`true` adds `distances`: one entry per measured point, in the order the points were\nmeasured. Default: false.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "signed": {
        "default": null,
        "description": "`true` gives each distance a sign: positive outside the body's material, negative inside\nit, zero on its boundary. Only a body that encloses a volume, measured on all its faces,\nhas an inside; `true` is refused for any other. Default: `true` when the body encloses a\nvolume and `faces` is not given, else `false`.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "tolerance": {
        "default": null,
        "description": "A point within this distance of the body counts as within tolerance, in mm: 0.0001 to\n1000 (default 0.1).",
        "maximum": 1000.0,
        "minimum": 0.0001,
        "type": [
          "number",
          "null"
        ]
      },
      "worst": {
        "default": null,
        "description": "How many of the farthest points to list in `worst`: 0 to 1000 (default 10).",
        "maximum": 1000.0,
        "minimum": 0.0,
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "cloud",
      "body"
    ],
    "title": "PointCloudDeviationParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "DeviationFailure": {
        "description": "A point that could not be measured.",
        "properties": {
          "index": {
            "description": "The point's index in the cloud.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "reason": {
            "description": "Why the point has no distance.",
            "type": "string"
          }
        },
        "required": [
          "index",
          "reason"
        ],
        "type": "object"
      },
      "DeviationPoint": {
        "description": "One measured point.",
        "properties": {
          "closest": {
            "description": "The closest point on the body's faces (mm).",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "distance_mm": {
            "description": "The distance from `point` to `closest` (mm), with the sign of `sign_convention` when the\nresult is signed.",
            "format": "double",
            "type": "number"
          },
          "index": {
            "description": "The point's index in the cloud.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "point": {
            "description": "The point in the design (mm).",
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
          "index",
          "point",
          "closest",
          "distance_mm"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `pointcloud.deviation` returns. The statistics cover the measured points only, each\npoint counted once (not weighted by area). Each is `null` when no point was measured, never 0.",
    "properties": {
      "body": {
        "description": "The body, by name.",
        "type": "string"
      },
      "body_tolerance_mm": {
        "description": "The body's own tolerance (mm): the kernel solves each distance on the exact geometry,\nand a point within this distance of a face counts as on it.",
        "format": "double",
        "type": "number"
      },
      "cloud": {
        "description": "The cloud, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "cloud_points": {
        "description": "How many points the cloud has.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "distances": {
        "description": "With `per_point`: one distance per sampled point, in order (mm, signed as `signed` says),\n`null` for a point that could not be measured. Otherwise absent.",
        "items": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "type": [
          "array",
          "null"
        ]
      },
      "faces": {
        "description": "The faces measured against, or `null` for every face.",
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
      "failed": {
        "description": "How many of them could not be measured: `sampled` = `measured` + `failed`.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "failures": {
        "description": "The first points that could not be measured (at most 100), with the reason.",
        "items": {
          "$ref": "#/$defs/DeviationFailure"
        },
        "type": "array"
      },
      "inside": {
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "max_abs_mm": {
        "description": "The largest distance without its sign among the measured points (mm). It is a sampled\nmaximum: a point not in the cloud, or not sampled, may lie farther.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "mean_abs_mm": {
        "description": "The mean of the distances without their sign (mm).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "mean_signed_mm": {
        "description": "The mean of the signed distances (mm), or `null` when unsigned.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "measured": {
        "description": "How many of them were measured.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "on_boundary": {
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "outside": {
        "description": "With a signed result: how many measured points lie outside the material, inside it and on\nits boundary. `null` when unsigned.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "point_precision_mm": {
        "description": "How exactly the cloud stores its points (mm): its coordinates are 32-bit floats, so a\npoint may lie this far from the value in its file.",
        "format": "double",
        "type": "number"
      },
      "rms_mm": {
        "description": "The root mean square of the distances (mm).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "sample_step": {
        "description": "Every n-th point was taken: 1 when every point was.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "sampled": {
        "description": "How many points were taken to measure.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "sign_convention": {
        "description": "What the sign means, or `null` for unsigned distances.",
        "type": [
          "string",
          "null"
        ]
      },
      "signed": {
        "description": "Whether the distances carry a sign.",
        "type": "boolean"
      },
      "tolerance_mm": {
        "description": "The tolerance used (mm).",
        "format": "double",
        "type": "number"
      },
      "warnings": {
        "description": "What makes the result less certain or less complete.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "within_tolerance": {
        "description": "How many measured points lie within `tolerance_mm` of the body.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "within_tolerance_fraction": {
        "description": "`within_tolerance` / `measured`.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "worst": {
        "description": "The farthest measured points, farthest first.",
        "items": {
          "$ref": "#/$defs/DeviationPoint"
        },
        "type": "array"
      }
    },
    "required": [
      "cloud",
      "body",
      "faces",
      "signed",
      "sign_convention",
      "tolerance_mm",
      "cloud_points",
      "sample_step",
      "sampled",
      "measured",
      "failed",
      "mean_abs_mm",
      "mean_signed_mm",
      "rms_mm",
      "max_abs_mm",
      "within_tolerance",
      "within_tolerance_fraction",
      "outside",
      "inside",
      "on_boundary",
      "worst",
      "failures",
      "body_tolerance_mm",
      "point_precision_mm",
      "warnings"
    ],
    "title": "PointCloudDeviationResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
