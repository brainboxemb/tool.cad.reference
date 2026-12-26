{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.thickness — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-inspect.thickness.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.thickness.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ThicknessMethod ` | See value pair 1 | See value pair 1 |
| ` /properties/edge_margin ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}], "description": "Exclude points within this distance of a sharp convex edge (a number in the design's\nlength unit, or an expression; 0 or more and less than 1e6 mm). Default 0."} ` |
| ` /properties/focus ` | **Not present** | ` {"default": null, "description": "When true, draw in-range points in the body's own shading and highlight only out-of-range\nclipped regions. Default false.", "type": ["boolean", "null"]} ` |
| ` /properties/method ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/ThicknessMethod"}, {"type": "null"}], "default": null, "description": "Measurement method: `ray` (inward normal to opposite face, default) or `ball` (largest\ninscribed sphere diameter)."} `` |
| ` /properties/places ` | See value pair 5 | See value pair 5 |

#### Value pair 1: ` /$defs/ThicknessMethod `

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

#### Value pair 5: ` /properties/places `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "List the thin places: at most this many per body (1 to 256), one for each face that has\npoints thinner than `min`, the thinnest first, in `thin_places`. Default: none listed\n(only the thinnest place and the counts).",
  "format": "uint64",
  "maximum": 256,
  "minimum": 1,
  "type": [
    "integer",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/Analysis/oneOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/BodyPlace/description ` | ` "The thinnest place of every body measured." ` | ` "An extreme thickness place across all measured bodies." ` |
| ` /$defs/BodyPlace/properties/center ` | **Not present** | `` {"description": "Centre of the largest inscribed sphere in world coordinates (mm), for `method: \"ball\"`.", "items": {"format": "double", "type": "number"}, "maxItems": 3, "minItems": 3, "type": ["array", "null"]} `` |
| ` /$defs/BodyThickness/properties/above_max/description ` | `` "How many of the points measured are thicker than `max`, when there is one." `` | `` "How many of the points measured are thicker than `max`, when there is one, or `null` when\n`max` is set and none were measured." `` |
| ` /$defs/BodyThickness/properties/below_min/description ` | `` "How many of the points measured are thinner than `min`." `` | `` "How many of the points measured are thinner than `min`, or `null` when none were measured." `` |
| ` /$defs/BodyThickness/properties/below_min/type ` | ` "integer" ` | ` ["integer", "null"] ` |
| ` /$defs/BodyThickness/properties/near_edge ` | **Not present** | `` {"description": "Points left out because they lie within `edge_margin` of a sharp convex edge (not counted\nin `below_min`).", "format": "uint", "minimum": 0, "type": "integer"} `` |
| ` /$defs/BodyThickness/properties/thin_places ` | **Not present** | `` {"description": "With `places`: where they are, one entry for each face that has such points, thinnest\nfirst (cut at `places`).", "items": {"$ref": "#/$defs/ThinPlace"}, "type": "array"} `` |
| ` /$defs/BodyThickness/required ` | ` ["body", "measured", "unmeasured", "thinnest", "thickest", "below_min"] ` | ` ["body", "measured", "unmeasured", "near_edge", "thinnest", "thickest", "below_min"] ` |
| ` /$defs/ThicknessMethod ` | See value pair 10 | See value pair 10 |
| ` /$defs/ThicknessPlace/properties/center ` | **Not present** | `` {"description": "Centre of the largest inscribed sphere in world coordinates (mm), for `method: \"ball\"`.", "items": {"format": "double", "type": "number"}, "maxItems": 3, "minItems": 3, "type": ["array", "null"]} `` |
| ` /$defs/ThinPlace ` | See value pair 12 | See value pair 12 |
| ` /properties/complete ` | See value pair 13 | See value pair 13 |
| ` /properties/incomplete ` | **Not present** | `` {"description": "What was not checked, one sentence for each reason with its bodies' names, when `complete`\nis false.", "items": {"type": "string"}, "type": "array"} `` |
| ` /properties/method ` | **Not present** | `` {"$ref": "#/$defs/ThicknessMethod", "description": "Which measurement method produced these numbers (`ray` or `ball`)."} `` |
| ` /properties/thickest ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/BodyPlace"}, {"type": "null"}], "description": "The thickest place of all the bodies measured."} ` |
| ` /required ` | ` ["analysis"] ` | ` ["analysis", "method"] ` |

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

#### Value pair 10: ` /$defs/ThicknessMethod `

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

#### Value pair 12: ` /$defs/ThinPlace `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "The thinnest point of one face that has points thinner than `min`.",
  "properties": {
    "face": {
      "description": "The body face the point is on.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "face_name": {
      "description": "The face's name, as `body_topology` gives it (it starts with the feature that made the\nface). Absent when the body names no such face.",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "point": {
      "description": "The point on the body's surface, in world coordinates (mm).",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "points": {
      "description": "How many points measured on this face are thinner than `min`.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "thickness": {
      "description": "The thickness there (mm).",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "face",
    "thickness",
    "point",
    "points"
  ],
  "type": "object"
}
```

#### Value pair 13: ` /properties/complete `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Whether every shown body was checked at every point the analysis has on it. False: a wall\nthinner than `min` may be there with `below_min` 0, so the reply is no pass (#36377);\n`incomplete` says what was not checked. Left out when the analysis is turned off.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
