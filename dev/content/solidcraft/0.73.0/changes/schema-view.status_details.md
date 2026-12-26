{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "view.status_details — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-view.status_details.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.status_details.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/StatusSetting/oneOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/ThicknessMethod ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/StatusSetting/oneOf `

**0.61.0**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "stripes": {
        "format": "double",
        "type": "number"
      },
      "type": {
        "const": "zebra",
        "type": "string"
      }
    },
    "required": [
      "type",
      "stripes"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "angle_deg": {
        "description": "The stored Draft threshold is in degrees.",
        "format": "double",
        "type": "number"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "pull": {
        "description": "Normalised pull direction.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": {
        "const": "draft",
        "type": "string"
      }
    },
    "required": [
      "type",
      "pull",
      "angle_deg"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "angle_deg": {
        "description": "Overhang limit in degrees from vertical.",
        "format": "double",
        "type": "number"
      },
      "angle_tolerance_deg": {
        "default": 0.0,
        "description": "Additional degrees allowed above the overhang limit.",
        "format": "double",
        "type": "number"
      },
      "direction": {
        "description": "Normalised build direction.",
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
      "type": {
        "const": "overhang",
        "type": "string"
      }
    },
    "required": [
      "type",
      "direction",
      "angle_deg",
      "angle_tolerance_deg"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "type": {
        "const": "environment",
        "type": "string"
      }
    },
    "required": [
      "type"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "direction": {
        "description": "Normalised direction from which the tool approaches.",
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
      "type": {
        "const": "accessibility",
        "type": "string"
      }
    },
    "required": [
      "type",
      "direction"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "radius_mm": {
        "format": "double",
        "type": "number"
      },
      "type": {
        "const": "curvature",
        "type": "string"
      }
    },
    "required": [
      "type",
      "radius_mm"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "max_mm": {
        "description": "The thickest wall wanted, if one is.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "min_mm": {
        "description": "The thinnest wall wanted.",
        "format": "double",
        "type": "number"
      },
      "type": {
        "const": "thickness",
        "type": "string"
      }
    },
    "required": [
      "type",
      "min_mm",
      "max_mm"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "edge_count": {
        "description": "Number of persistent seam records currently shaded.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "type": {
        "const": "continuity",
        "type": "string"
      }
    },
    "required": [
      "type",
      "edge_count"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "hatch": {
        "type": "boolean"
      },
      "normal": {
        "description": "Normalised world-space plane normal.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "origin_mm": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": {
        "const": "section",
        "type": "string"
      }
    },
    "required": [
      "type",
      "origin_mm",
      "normal",
      "hatch"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "hidden": {
        "description": "Bodies and placements hidden now.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "const": "isolate",
        "type": "string"
      }
    },
    "required": [
      "type",
      "hidden"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "face_count": {
        "description": "Faces whose control nets are shown.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "type": {
        "const": "control_net",
        "type": "string"
      }
    },
    "required": [
      "type",
      "face_count"
    ],
    "type": "object"
  }
]
```

**0.73.0**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "stripes": {
        "format": "double",
        "type": "number"
      },
      "type": {
        "const": "zebra",
        "type": "string"
      }
    },
    "required": [
      "type",
      "stripes"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "angle_deg": {
        "description": "The stored Draft threshold is in degrees.",
        "format": "double",
        "type": "number"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "pull": {
        "description": "Normalised pull direction.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": {
        "const": "draft",
        "type": "string"
      }
    },
    "required": [
      "type",
      "pull",
      "angle_deg"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "angle_deg": {
        "description": "Overhang limit in degrees from vertical.",
        "format": "double",
        "type": "number"
      },
      "angle_tolerance_deg": {
        "default": 0.0,
        "description": "Additional degrees allowed above the overhang limit.",
        "format": "double",
        "type": "number"
      },
      "direction": {
        "description": "Normalised build direction.",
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
      "type": {
        "const": "overhang",
        "type": "string"
      }
    },
    "required": [
      "type",
      "direction",
      "angle_deg",
      "angle_tolerance_deg"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "type": {
        "const": "environment",
        "type": "string"
      }
    },
    "required": [
      "type"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "direction": {
        "description": "Normalised direction from which the tool approaches.",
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
      "type": {
        "const": "accessibility",
        "type": "string"
      }
    },
    "required": [
      "type",
      "direction"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "radius_mm": {
        "format": "double",
        "type": "number"
      },
      "type": {
        "const": "curvature",
        "type": "string"
      }
    },
    "required": [
      "type",
      "radius_mm"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "edge_margin_mm": {
        "default": 0.0,
        "description": "Margin (mm) around sharp convex edges excluded from thin-wall counts and shading.",
        "format": "double",
        "type": "number"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "focus": {
        "default": false,
        "description": "Focus mode: show in-range faces in body shading and colour only out-of-range regions.",
        "type": "boolean"
      },
      "max_mm": {
        "description": "The thickest wall wanted, if one is.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "method": {
        "$ref": "#/$defs/ThicknessMethod",
        "default": "ray",
        "description": "Measurement method (`ray` or `ball`)."
      },
      "min_mm": {
        "description": "The thinnest wall wanted.",
        "format": "double",
        "type": "number"
      },
      "type": {
        "const": "thickness",
        "type": "string"
      }
    },
    "required": [
      "type",
      "min_mm",
      "max_mm",
      "method",
      "focus",
      "edge_margin_mm"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "edge_count": {
        "description": "Number of persistent seam records currently shaded.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "type": {
        "const": "continuity",
        "type": "string"
      }
    },
    "required": [
      "type",
      "edge_count"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "hatch": {
        "type": "boolean"
      },
      "normal": {
        "description": "Normalised world-space plane normal.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "origin_mm": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": {
        "const": "section",
        "type": "string"
      }
    },
    "required": [
      "type",
      "origin_mm",
      "normal",
      "hatch"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "hidden": {
        "description": "Bodies and placements hidden now.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": {
        "const": "isolate",
        "type": "string"
      }
    },
    "required": [
      "type",
      "hidden"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "face_count": {
        "description": "Faces whose control nets are shown.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "type": {
        "const": "control_net",
        "type": "string"
      }
    },
    "required": [
      "type",
      "face_count"
    ],
    "type": "object"
  }
]
```

#### Value pair 2: ` /$defs/ThicknessMethod `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "How Thickness Analysis measures wall thickness behind each face point.",
  "oneOf": [
    {
      "const": "ray",
      "description": "Ray along the face's inward normal to the opposite face (default).",
      "type": "string"
    },
    {
      "const": "ball",
      "description": "Diameter of the largest inscribed sphere touching the face at the point (shrinking ball).",
      "type": "string"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
