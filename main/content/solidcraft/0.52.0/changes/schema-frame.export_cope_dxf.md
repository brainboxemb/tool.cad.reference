{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "frame.export_cope_dxf — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-frame.export_cope_dxf.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/frame.export_cope_dxf.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "CopeEnd": {
        "description": "Which end of the original ordered member path a cope treats: required, never chosen by\nproximity.",
        "enum": [
          "start",
          "end"
        ],
        "type": "string"
      },
      "SeamAngle": {
        "anyOf": [
          {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          {
            "maxLength": 4096,
            "minLength": 1,
            "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
            "type": "string"
          }
        ],
        "description": "The seam's angle from the end's section x, right-handed about the inward axis: a number of radians, or an angle expression such as \"30 deg\"."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`frame.export_cope_dxf`: a retained cope as a 1:1 DXF template of the tube's outside.",
    "properties": {
      "end": {
        "$ref": "#/$defs/CopeEnd",
        "description": "start or end of the original ordered path."
      },
      "member": {
        "type": "string"
      },
      "path": {
        "default": null,
        "description": "Optional DXF destination; without it the reply contains the drawing text.",
        "type": [
          "string",
          "null"
        ]
      },
      "seam": {
        "anyOf": [
          {
            "$ref": "#/$defs/SeamAngle"
          },
          {
            "type": "null"
          }
        ],
        "description": "Default 0: the end's section x."
      },
      "tolerance": {
        "default": null,
        "description": "Millimetres, independent of the design's display units: 0.001..1, default 0.01.",
        "format": "double",
        "maximum": 1.0,
        "minimum": 0.001,
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "member",
      "end"
    ],
    "title": "CopeDxfParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The reply of `frame.export_cope_dxf`: the physical datum, the profile and the drawing metadata.",
    "properties": {
      "axis": {
        "description": "Positive axial direction into the surviving stock, in that component.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "circumference": {
        "format": "double",
        "type": "number"
      },
      "component": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "dxf": {
        "type": [
          "string",
          "null"
        ]
      },
      "end": {
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "max_segments": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "member": {
        "type": "string"
      },
      "origin": {
        "description": "Original endpoint in the member component's coordinates.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "outer_diameter": {
        "format": "double",
        "type": "number"
      },
      "path": {
        "type": [
          "string",
          "null"
        ]
      },
      "profile": {
        "description": "Open profile, from x=0 to x=circumference; the two seam copies have equal stations.",
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "type": "array"
      },
      "scale": {
        "format": "double",
        "type": "number"
      },
      "seam": {
        "format": "double",
        "type": "number"
      },
      "seam_direction": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "segments": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "tolerance": {
        "format": "double",
        "type": "number"
      },
      "units": {
        "type": "string"
      },
      "wrap_direction": {
        "type": "string"
      }
    },
    "required": [
      "member",
      "end",
      "units",
      "scale",
      "outer_diameter",
      "circumference",
      "seam",
      "origin",
      "component",
      "axis",
      "seam_direction",
      "wrap_direction",
      "tolerance",
      "segments",
      "max_segments",
      "profile"
    ],
    "title": "CopeDxfResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
