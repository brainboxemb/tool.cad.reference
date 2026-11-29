{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "drawing.view.detail — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-drawing.view.detail.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/drawing.view.detail.md)

[Current command](../commands/drawing.view.detail.md)

## Input: introduced

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.45.0**

```json
null
```

**0.48.1**

```json
{
  "$defs": {
    "DetailBoundaryParam": {
      "description": "A detail's region: a circle or a rectangle with its sides along x and y.",
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "circle": {
              "additionalProperties": false,
              "properties": {
                "centre": {
                  "$ref": "#/$defs/Point2"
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
            "rectangle": {
              "additionalProperties": false,
              "properties": {
                "max": {
                  "$ref": "#/$defs/Point2"
                },
                "min": {
                  "$ref": "#/$defs/Point2"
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
    },
    "DrawingScale": {
      "description": "The scale as paper:model text, such as \"1:2\" or \"5:1\", from 1:100000 to 1000:1; spaces round each number are ignored. When not given, the largest ISO 5455 scale at which the view fits the sheet's drawing area.",
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*:[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    "DrawingViewId": {
      "description": "A view's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    },
    "PlaceParam": {
      "description": "Where a saved view's centre sits on its sheet, in paper millimetres.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "At this point of the sheet, from its lower-left corner.",
          "properties": {
            "at": {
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
            "at"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "Lined up with its parent, this far along the free axis (a projected view only).",
          "properties": {
            "aligned": {
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "aligned"
          ],
          "type": "object"
        }
      ]
    },
    "Point2": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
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
            }
          },
          "required": [
            "x",
            "y"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.view.detail` takes: its parent, the region of the parent it shows (on the parent's\nplane, or as drawn on the sheet), its scale and where it sits.",
  "properties": {
    "boundary": {
      "$ref": "#/$defs/DetailBoundaryParam",
      "description": "The region on the parent's plane, in model millimetres from its origin (give this or\n`boundary_mm`)."
    },
    "boundary_mm": {
      "$ref": "#/$defs/DetailBoundaryParam",
      "description": "The region as drawn round the parent on its sheet, in paper millimetres (give this or\n`boundary`)."
    },
    "parent": {
      "$ref": "#/$defs/DrawingViewId"
    },
    "place": {
      "$ref": "#/$defs/PlaceParam",
      "description": "Where its centre sits on the sheet (right of its parent, a gap past the parent's boundary,\nwhen not given)."
    },
    "scale": {
      "$ref": "#/$defs/DrawingScale",
      "description": "Its scale (twice its parent's when not given)."
    }
  },
  "required": [
    "parent"
  ],
  "title": "DetailParams",
  "type": "object"
}
```

## Output: introduced

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.45.0**

```json
null
```

**0.48.1**

```json
{
  "$defs": {
    "BoxResult": {
      "description": "A box on the sheet, in paper millimetres.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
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
    },
    "OutsideResult": {
      "description": "A view whose boundary leaves its sheet's drawing space, and where it sits.",
      "properties": {
        "boundary_mm": {
          "$ref": "#/$defs/BoxResult"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "unmeasured": {
          "description": "With nothing to measure, why its boundary is the placeholder's, as `extents.provenance`\nnames it in `drawing.view.inspect`.",
          "type": [
            "string",
            "null"
          ]
        },
        "view": {
          "type": "string"
        }
      },
      "required": [
        "view",
        "boundary_mm"
      ],
      "type": "object"
    },
    "ScaleResult": {
      "description": "The scale the view was drawn at.",
      "properties": {
        "factor": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fitted": {
          "description": "Whether the scale was worked out to fit the sheet rather than given.",
          "type": "boolean"
        },
        "text": {
          "type": "string"
        }
      },
      "required": [
        "text",
        "factor",
        "fitted"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.view.base`, `drawing.view.projected`, `drawing.view.auxiliary`, `drawing.view.flat` and\n`drawing.view.section` return.",
  "properties": {
    "boundary_mm": {
      "$ref": "#/$defs/BoxResult"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "letter": {
      "description": "The letter it was given, placed apart from its projection place.",
      "type": [
        "string",
        "null"
      ]
    },
    "outside": {
      "description": "It, when its boundary leaves the sheet's drawing space; it isn't moved back in.",
      "items": {
        "$ref": "#/$defs/OutsideResult"
      },
      "type": "array"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "scale": {
      "$ref": "#/$defs/ScaleResult",
      "description": "The scale it draws at: given or fitted for a base or flat pattern view, its parent's for a\nprojected one."
    },
    "sheet": {
      "type": "string"
    },
    "view": {
      "description": "The new view.",
      "type": "string"
    }
  },
  "required": [
    "view",
    "sheet",
    "scale",
    "boundary_mm"
  ],
  "title": "CreateResult",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
