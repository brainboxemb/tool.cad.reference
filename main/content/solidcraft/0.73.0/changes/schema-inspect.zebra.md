{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.zebra — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-inspect.zebra.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.zebra.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/stripes/maximum ` | **Not present** | ` 200.0 ` |
| ` /properties/stripes/minimum ` | **Not present** | ` 1.0 ` |

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/Analysis/oneOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/ThicknessMethod ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/Analysis/oneOf `

**0.61.0**

```json
[
  {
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
    "properties": {
      "angle": {
        "format": "double",
        "type": "number"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "pull": {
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
      "angle"
    ],
    "type": "object"
  },
  {
    "properties": {
      "angle": {
        "format": "double",
        "type": "number"
      },
      "angle_tolerance_deg": {
        "format": "double",
        "type": "number"
      },
      "direction": {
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
      "angle",
      "angle_tolerance_deg"
    ],
    "type": "object"
  },
  {
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "radius": {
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
      "radius"
    ],
    "type": "object"
  },
  {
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
    "properties": {
      "dir": {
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
        "const": "access",
        "type": "string"
      }
    },
    "required": [
      "type",
      "dir"
    ],
    "type": "object"
  },
  {
    "description": "The thinnest and thickest wall wanted (mm), as given.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "max": {
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "min": {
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
      "min",
      "max"
    ],
    "type": "object"
  }
]
```

**0.73.0**

```json
[
  {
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
    "properties": {
      "angle": {
        "format": "double",
        "type": "number"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "pull": {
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
      "angle"
    ],
    "type": "object"
  },
  {
    "properties": {
      "angle": {
        "format": "double",
        "type": "number"
      },
      "angle_tolerance_deg": {
        "format": "double",
        "type": "number"
      },
      "direction": {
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
      "angle",
      "angle_tolerance_deg"
    ],
    "type": "object"
  },
  {
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "radius": {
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
      "radius"
    ],
    "type": "object"
  },
  {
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
    "properties": {
      "dir": {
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
        "const": "access",
        "type": "string"
      }
    },
    "required": [
      "type",
      "dir"
    ],
    "type": "object"
  },
  {
    "description": "The thinnest and thickest wall wanted (mm), measurement method, focus mode and sharp-edge\nmargin (mm).",
    "properties": {
      "edge_margin": {
        "format": "double",
        "type": "number"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "focus": {
        "type": "boolean"
      },
      "max": {
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "method": {
        "$ref": "#/$defs/ThicknessMethod"
      },
      "min": {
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
      "min",
      "max",
      "method",
      "focus",
      "edge_margin"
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
