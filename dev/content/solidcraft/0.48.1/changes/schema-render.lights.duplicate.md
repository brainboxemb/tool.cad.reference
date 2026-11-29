{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "render.lights.duplicate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-render.lights.duplicate.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/render.lights.duplicate.md)

[Current command](../commands/render.lights.duplicate.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/Light/oneOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/Light/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/LightIdRemap/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 1: ` /$defs/Light/oneOf `

**0.45.0**

```json
[
  {
    "properties": {
      "angular_radius_rad": {
        "description": "Present for a finite-disk Sun, in radians. CPU requires explicit Path transport.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "direction": {
        "description": "World direction towards the source, as stored; need not be unit length.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "kind": {
        "const": "directional",
        "type": "string"
      }
    },
    "required": [
      "kind",
      "direction"
    ],
    "type": "object"
  },
  {
    "properties": {
      "kind": {
        "const": "point",
        "type": "string"
      },
      "minimum_distance_mm": {
        "format": "double",
        "type": "number"
      },
      "position_mm": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "reference_distance_mm": {
        "format": "double",
        "type": "number"
      }
    },
    "required": [
      "kind",
      "position_mm",
      "reference_distance_mm",
      "minimum_distance_mm"
    ],
    "type": "object"
  },
  {
    "properties": {
      "emitted_axis": {
        "description": "World emission direction FROM the source.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "inner_half_angle_radians": {
        "format": "double",
        "type": "number"
      },
      "kind": {
        "const": "spot",
        "type": "string"
      },
      "minimum_distance_mm": {
        "format": "double",
        "type": "number"
      },
      "outer_half_angle_radians": {
        "format": "double",
        "type": "number"
      },
      "position_mm": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "reference_distance_mm": {
        "format": "double",
        "type": "number"
      }
    },
    "required": [
      "kind",
      "position_mm",
      "reference_distance_mm",
      "minimum_distance_mm",
      "emitted_axis",
      "inner_half_angle_radians",
      "outer_half_angle_radians"
    ],
    "type": "object"
  },
  {
    "properties": {
      "edge_u_mm": {
        "description": "Full world-space side vectors; U cross V is the emitting side.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "edge_v_mm": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "kind": {
        "const": "area",
        "type": "string"
      },
      "position_mm": {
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
      "kind",
      "position_mm",
      "edge_u_mm",
      "edge_v_mm"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "properties": {
      "angular_radius_rad": {
        "description": "Present for a finite-disk Sun, in radians. CPU requires explicit Path transport.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "direction": {
        "description": "World direction towards the source, as stored; need not be unit length.",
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
      "kind": {
        "const": "directional",
        "type": "string"
      }
    },
    "required": [
      "kind",
      "direction"
    ],
    "type": "object"
  },
  {
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kind": {
        "const": "point",
        "type": "string"
      },
      "minimum_distance_mm": {
        "format": "double",
        "type": "number"
      },
      "position_mm": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "reference_distance_mm": {
        "format": "double",
        "type": "number"
      }
    },
    "required": [
      "kind",
      "position_mm",
      "reference_distance_mm",
      "minimum_distance_mm"
    ],
    "type": "object"
  },
  {
    "properties": {
      "emitted_axis": {
        "description": "World emission direction FROM the source.",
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
      "inner_half_angle_radians": {
        "format": "double",
        "type": "number"
      },
      "kind": {
        "const": "spot",
        "type": "string"
      },
      "minimum_distance_mm": {
        "format": "double",
        "type": "number"
      },
      "outer_half_angle_radians": {
        "format": "double",
        "type": "number"
      },
      "position_mm": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "reference_distance_mm": {
        "format": "double",
        "type": "number"
      }
    },
    "required": [
      "kind",
      "position_mm",
      "reference_distance_mm",
      "minimum_distance_mm",
      "emitted_axis",
      "inner_half_angle_radians",
      "outer_half_angle_radians"
    ],
    "type": "object"
  },
  {
    "properties": {
      "edge_u_mm": {
        "description": "Full world-space side vectors; U cross V is the emitting side.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "edge_v_mm": {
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
      "kind": {
        "const": "area",
        "type": "string"
      },
      "position_mm": {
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
      "kind",
      "position_mm",
      "edge_u_mm",
      "edge_v_mm"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
