{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "inspect.zebra — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-inspect.zebra.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.zebra.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/light ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/ZebraLight"}, {"type": "null"}], "default": null, "description": "The light, for `pattern: isophote` only. Default +Z."} `` |
| ` /properties/pattern ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/ZebraPattern"}, {"type": "null"}], "description": "What the stripes follow. Default `reflection`."} `` |
| ` /properties/stripes/description ` | ` "Stripe frequency across the view, including fractional values. Default 12; 1…200." ` | ` "Stripe frequency across the view, including fractional values. Default 12; 1…200.\nIsophotes: from facing the light to facing away from it." ` |

#### Value pair 1: ` /$defs `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "AxisDir": {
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
  },
  "Direction3": {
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
    "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
  },
  "ZebraLight": {
    "additionalProperties": false,
    "description": "The light of Zebra's isophotes.",
    "properties": {
      "direction": {
        "$ref": "#/$defs/AxisDir",
        "description": "The way to the light: X, Y, Z or a nonzero direction. A reply gives it normalised."
      }
    },
    "required": [
      "direction"
    ],
    "type": "object"
  },
  "ZebraPattern": {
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
}
```

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/Analysis/oneOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/AxisDir ` | See value pair 2 | See value pair 2 |
| ` /$defs/Direction3 ` | See value pair 3 | See value pair 3 |
| ` /$defs/ZebraLight ` | See value pair 4 | See value pair 4 |
| ` /$defs/ZebraPattern ` | See value pair 5 | See value pair 5 |

#### Value pair 1: ` /$defs/Analysis/oneOf `

**0.77.0**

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

**0.79.0**

```json
[
  {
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
        ]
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

#### Value pair 2: ` /$defs/AxisDir `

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

#### Value pair 3: ` /$defs/Direction3 `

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
