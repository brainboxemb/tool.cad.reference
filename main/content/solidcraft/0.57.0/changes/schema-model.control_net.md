{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "model.control_net — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-model.control_net.html"
}

**Added** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Current command](../commands/model.control_net.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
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
    "description": "The control net of the B-spline surface a face lies on: its control points, weights, knots\nand degrees, which points are one point, and whether an edit of the net would take the face.\nRead-only.",
    "properties": {
      "body": {
        "default": null,
        "description": "The body (needed with `{\"index\": k}`; else it narrows a point or a name to its faces).",
        "minLength": 1,
        "type": [
          "string",
          "null"
        ]
      },
      "face": {
        "description": "The face: a point [x,y,z] on it, `{\"name\": face name}` (`model.faces`) or\n`{\"index\": k}`, its index in the body's faces.",
        "oneOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "additionalProperties": false,
            "properties": {
              "name": {
                "maxLength": 512,
                "minLength": 1,
                "type": "string"
              }
            },
            "required": [
              "name"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "index": {
                "minimum": 0,
                "type": "integer"
              }
            },
            "required": [
              "index"
            ],
            "type": "object"
          }
        ]
      },
      "frame": {
        "default": null,
        "description": "The frame the control points are in: `world` (default; where the body is placed) or\n`component` (the body's own component's frame).",
        "enum": [
          "world",
          "component",
          null
        ]
      }
    },
    "required": [
      "face"
    ],
    "title": "ControlNetParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "DistinctKnot": {
        "description": "A knot value and how many times it is repeated.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "multiplicity": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "value": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "value",
          "multiplicity"
        ],
        "type": "object"
      },
      "NetEditable": {
        "description": "Whether an edit of the control net would take the face as it is.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "ok": {
            "type": "boolean"
          },
          "reason": {
            "description": "Why not, when not: `trimmed` (the face is less than its whole surface), `periodic` or\n`unclamped` (the knots are not clamped at both ends).",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "ok"
        ],
        "type": "object"
      },
      "NetFrame": {
        "description": "Which frame the control points are given in.",
        "oneOf": [
          {
            "const": "world",
            "description": "Where the body is placed in the assembly.",
            "type": "string"
          },
          {
            "const": "component",
            "description": "The body's own component's frame, as it is modelled.",
            "type": "string"
          }
        ]
      },
      "NetSurface": {
        "description": "The kind of B-spline surface a net places.",
        "oneOf": [
          {
            "const": "spline",
            "description": "Every weight 1.",
            "type": "string"
          },
          {
            "const": "rational_spline",
            "description": "Weighted points (`weights`).",
            "type": "string"
          }
        ]
      },
      "Uv": {
        "description": "One value for u and one for v.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "u": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "v": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "u",
          "v"
        ],
        "type": "object"
      },
      "Uv2": {
        "description": "One value for u and one for v.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "u": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "type": "array"
          },
          "v": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "type": "array"
          }
        },
        "required": [
          "u",
          "v"
        ],
        "type": "object"
      },
      "Uv3": {
        "description": "One value for u and one for v.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "u": {
            "items": {
              "$ref": "#/$defs/DistinctKnot"
            },
            "type": "array"
          },
          "v": {
            "items": {
              "$ref": "#/$defs/DistinctKnot"
            },
            "type": "array"
          }
        },
        "required": [
          "u",
          "v"
        ],
        "type": "object"
      },
      "Uv4": {
        "description": "One value for u and one for v.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "u": {
            "type": "boolean"
          },
          "v": {
            "type": "boolean"
          }
        },
        "required": [
          "u",
          "v"
        ],
        "type": "object"
      },
      "Uv5": {
        "description": "One value for u and one for v.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "u": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "v": {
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
          "u",
          "v"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `model.control_net` returns.",
    "properties": {
      "body": {
        "description": "The body, by name.",
        "type": "string"
      },
      "clamped": {
        "$ref": "#/$defs/Uv4",
        "description": "Whether each knot vector's first and last `degree + 1` knots are each one value."
      },
      "control_points": {
        "description": "`control_points[i][j]`: the point of u index `i` and v index `j`, in mm.",
        "items": {
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "type": "array"
        },
        "type": "array"
      },
      "count": {
        "$ref": "#/$defs/Uv",
        "description": "Control points along u and along v."
      },
      "degree": {
        "$ref": "#/$defs/Uv"
      },
      "distinct_knots": {
        "$ref": "#/$defs/Uv3",
        "description": "The knot values each knot vector holds, ascending, with their multiplicities."
      },
      "domain": {
        "$ref": "#/$defs/Uv5",
        "description": "The surface's natural parameter range along u and along v."
      },
      "editable": {
        "$ref": "#/$defs/NetEditable"
      },
      "face": {
        "description": "The face's index in the body.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "face_name": {
        "description": "The face's name (`model.faces`), when it has one.",
        "type": [
          "string",
          "null"
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "frame": {
        "$ref": "#/$defs/NetFrame",
        "description": "The frame `control_points` are in."
      },
      "knots": {
        "$ref": "#/$defs/Uv2",
        "description": "The knot vectors, each `count + degree + 1` long."
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "periodic": {
        "$ref": "#/$defs/Uv4",
        "description": "Whether each knot vector is periodic (unclamped, its knots one period apart at both ends)."
      },
      "same_sense": {
        "description": "Whether the face's outward normal is its surface's natural normal (∂S/∂u × ∂S/∂v); null\nfor a face no shell uses.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "surface": {
        "$ref": "#/$defs/NetSurface"
      },
      "ties": {
        "description": "Groups of points that are one point (a closed surface's seam, a collapsed edge), each\nas [i, j] indices.",
        "items": {
          "items": {
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "type": "array"
        },
        "type": "array"
      },
      "trimmed": {
        "description": "Whether the face is less than its surface's whole natural box (the net is the whole\nsurface's all the same).",
        "type": "boolean"
      },
      "version": {
        "description": "The reply's version ([`NET_VERSION`]).",
        "format": "uint32",
        "minimum": 0,
        "type": "integer"
      },
      "weights": {
        "description": "Each point's weight, laid out as `control_points`, for a rational surface; else null.",
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": "array"
        },
        "type": [
          "array",
          "null"
        ]
      }
    },
    "required": [
      "version",
      "body",
      "face",
      "face_name",
      "frame",
      "surface",
      "trimmed",
      "same_sense",
      "degree",
      "count",
      "knots",
      "distinct_knots",
      "clamped",
      "periodic",
      "domain",
      "control_points",
      "weights",
      "ties",
      "editable"
    ],
    "title": "ControlNet",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
