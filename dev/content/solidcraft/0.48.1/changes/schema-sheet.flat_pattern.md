{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sheet.flat_pattern — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sheet.flat_pattern.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sheet.flat_pattern.md)

[Current command](../commands/sheet.flat_pattern.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /description `

**0.45.0**

```json
"Read a sheet's flat pattern: its size, outline, cut-outs, pockets, bends and perforations, in\nflat coordinates (mm, on the base panel's bottom face). Refused while a feature that is not\nsheet metal (a fillet, a join) has changed the body."
```

**0.48.1**

```json
"Read a sheet's flat pattern: its size, outline, cut-outs, pockets, bends and perforations, in\nflat coordinates (mm, in the sheet's flat: the plane its surface is laid out in, where the\nfeature that made the sheet put it, its sketch's plane or the converted face's). Refused while\na feature that is not sheet metal (a fillet, a join) has changed the body."
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/FlatBend/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/FlatBore/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/FlatCircle/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/FlatPerforation/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/FlatPocket/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/FlatSegment/oneOf ` | See value pair 6 | See value pair 6 |
| ` /$defs/FlatShape/anyOf ` | See value pair 7 | See value pair 7 |
| ` /description ` | See value pair 8 | See value pair 8 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 6: ` /$defs/FlatSegment/oneOf `

**0.45.0**

```json
[
  {
    "additionalProperties": false,
    "description": "A straight line from its first point to its second.",
    "properties": {
      "line": {
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      }
    },
    "required": [
      "line"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A circular arc.",
    "properties": {
      "arc": {
        "properties": {
          "center": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "radius": {
            "format": "double",
            "type": "number"
          },
          "start_deg": {
            "description": "Where the arc starts, in degrees counterclockwise from +X.",
            "format": "double",
            "type": "number"
          },
          "sweep_deg": {
            "description": "How far it turns, in degrees: positive counterclockwise.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "center",
          "radius",
          "start_deg",
          "sweep_deg"
        ],
        "type": "object"
      }
    },
    "required": [
      "arc"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "Any other curve (an ellipse, a spline), as points within 0.001 mm of it.",
    "properties": {
      "polyline": {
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
      }
    },
    "required": [
      "polyline"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "additionalProperties": false,
    "description": "A straight line from its first point to its second.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "line": {
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      }
    },
    "required": [
      "line"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A circular arc.",
    "properties": {
      "arc": {
        "properties": {
          "center": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "radius": {
            "format": "double",
            "type": "number"
          },
          "start_deg": {
            "description": "Where the arc starts, in degrees counterclockwise from +X.",
            "format": "double",
            "type": "number"
          },
          "sweep_deg": {
            "description": "How far it turns, in degrees: positive counterclockwise.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "center",
          "radius",
          "start_deg",
          "sweep_deg"
        ],
        "type": "object"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "arc"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "Any other curve (an ellipse, a spline), as points within 0.001 mm of it.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "polyline": {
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
      }
    },
    "required": [
      "polyline"
    ],
    "type": "object"
  }
]
```

#### Value pair 7: ` /$defs/FlatShape/anyOf `

**0.45.0**

```json
[
  {
    "properties": {
      "circle": {
        "$ref": "#/$defs/FlatCircle"
      }
    },
    "required": [
      "circle"
    ],
    "type": "object"
  },
  {
    "properties": {
      "segments": {
        "items": {
          "$ref": "#/$defs/FlatSegment"
        },
        "type": "array"
      }
    },
    "required": [
      "segments"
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
      "circle": {
        "$ref": "#/$defs/FlatCircle"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "circle"
    ],
    "type": "object"
  },
  {
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "segments": {
        "items": {
          "$ref": "#/$defs/FlatSegment"
        },
        "type": "array"
      }
    },
    "required": [
      "segments"
    ],
    "type": "object"
  }
]
```

#### Value pair 8: ` /description `

**0.45.0**

```json
"What `sheet.flat_pattern` returns: the sheet's flat pattern in flat coordinates (mm, on the\nbase panel's bottom face). The `json` form of `sheet.export_bend_table` is this as text."
```

**0.48.1**

```json
"What `sheet.flat_pattern` returns: the sheet's flat pattern in flat coordinates (mm, in the\nsheet's flat: the plane its surface is laid out in, where the feature that made the sheet put\nit, its sketch's plane or the converted face's). The `json` form of `sheet.export_bend_table`\nis this as text."
```

Native metadata comparison only; runtime compatibility is not verified.
