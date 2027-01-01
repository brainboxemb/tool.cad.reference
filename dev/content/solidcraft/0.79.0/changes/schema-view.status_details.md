{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "view.status_details — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-view.status_details.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.status_details.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/AxisDir ` | See value pair 1 | See value pair 1 |
| ` /$defs/Direction3 ` | See value pair 2 | See value pair 2 |
| ` /$defs/StatusSetting/oneOf ` | See value pair 3 | See value pair 3 |
| ` /$defs/ZebraLight ` | See value pair 4 | See value pair 4 |
| ` /$defs/ZebraPattern ` | See value pair 5 | See value pair 5 |

#### Value pair 1: ` /$defs/AxisDir `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "anyOf": [
    {
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[XYZxyz][\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    {
      "$ref": "#/$defs/Direction3"
    }
  ],
  "description": "An axis: X, Y or Z (any case), or a direction [x, y, z] that isn't zero."
}
```

#### Value pair 2: ` /$defs/Direction3 `

**0.77.0**

Not present.

**0.79.0**

```json
{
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
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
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
  "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
}
```

#### Value pair 3: ` /$defs/StatusSetting/oneOf `

**0.77.0**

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

**0.79.0**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "light": {
        "anyOf": [
          {
            "$ref": "#/$defs/ZebraLight"
          },
          {
            "type": "null"
          }
        ],
        "description": "The light of the isophotes."
      },
      "pattern": {
        "$ref": "#/$defs/ZebraPattern",
        "description": "Left out for the reflection."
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

#### Value pair 4: ` /$defs/ZebraLight `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "additionalProperties": false,
  "description": "The light of Zebra's isophotes.",
  "properties": {
    "direction": {
      "$ref": "#/$defs/AxisDir",
      "description": "The way to the light: X, Y, Z or a nonzero direction. A reply gives it normalised."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "direction"
  ],
  "type": "object"
}
```

#### Value pair 5: ` /$defs/ZebraPattern `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "What Zebra's stripes follow.",
  "oneOf": [
    {
      "const": "reflection",
      "description": "Light bars reflected to the viewer: the stripes move over the model as the view turns.",
      "type": "string"
    },
    {
      "const": "isophote",
      "description": "Equal angles between the surface and the `light`: the stripes stay where they are on the\nmodel as the view turns.",
      "type": "string"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
