{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.view.break — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-drawing.view.break.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.break.md)

## Input: introduced

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.57.0**

```json
null
```

**0.61.0**

```json
{
  "$defs": {
    "BreakBand": {
      "additionalProperties": false,
      "properties": {
        "end": {
          "format": "double",
          "type": "number"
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
    },
    "DrawingViewId": {
      "description": "A view's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Replace the parallel breaks on one saved view. An empty list clears them.",
  "properties": {
    "angle_rad": {
      "description": "Direction of the cut lines, counterclockwise in the original view plane.",
      "format": "double",
      "type": "number"
    },
    "breaks": {
      "description": "Positions in model mm along the cut normal. Each gap is measured on paper.",
      "items": {
        "$ref": "#/$defs/BreakBand"
      },
      "maxItems": 64,
      "type": "array"
    },
    "shortening_axis": {
      "default": [
        1.0,
        0.0
      ],
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "view": {
      "$ref": "#/$defs/DrawingViewId"
    }
  },
  "required": [
    "view",
    "angle_rad",
    "breaks"
  ],
  "title": "ViewBreakParams",
  "type": "object"
}
```

## Output: introduced

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.57.0**

```json
null
```

**0.61.0**

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "count": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "shortening_mm": {
      "format": "double",
      "type": "number"
    },
    "view": {
      "type": "string"
    }
  },
  "required": [
    "view",
    "count",
    "shortening_mm"
  ],
  "title": "ViewBreakResult",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
