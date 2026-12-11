{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.view.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-drawing.view.inspect.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/BreakBand ` | See value pair 1 | See value pair 1 |
| ` /$defs/DetailBoundaryResult ` | See value pair 2 | See value pair 2 |
| ` /$defs/SavedBreaks ` | See value pair 3 | See value pair 3 |
| ` /properties/border ` | **Not present** | ` {"description": "Whether a detail view draws its region's outline round itself.", "type": ["boolean", "null"]} ` |
| ` /properties/boundary ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/DetailBoundaryResult"}, {"type": "null"}], "description": "A detail view's region on its parent's plane, in model millimetres."} ` |
| ` /properties/breaks ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/SavedBreaks"}, {"type": "null"}]} ` |

#### Value pair 1: ` /$defs/BreakBand `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "additionalProperties": false,
  "properties": {
    "end": {
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "gap_mm": {
      "format": "double",
      "type": "number"
    },
    "start": {
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "start",
    "end",
    "gap_mm"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/DetailBoundaryResult `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "A detail's region as `drawing.view.inspect` reports it, in the form `boundary` takes.",
  "oneOf": [
    {
      "additionalProperties": false,
      "properties": {
        "circle": {
          "properties": {
            "centre": {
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
            }
          },
          "required": [
            "centre",
            "radius"
          ],
          "type": "object"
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
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "rectangle": {
          "properties": {
            "max": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "min": {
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
            "min",
            "max"
          ],
          "type": "object"
        }
      },
      "required": [
        "rectangle"
      ],
      "type": "object"
    }
  ]
}
```

#### Value pair 3: ` /$defs/SavedBreaks `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "The breaks a saved view owns, in the same coordinates as the editing command.",
  "properties": {
    "angle_rad": {
      "format": "double",
      "type": "number"
    },
    "breaks": {
      "items": {
        "$ref": "#/$defs/BreakBand"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "shortening_axis": {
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
    "angle_rad",
    "shortening_axis",
    "breaks"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
