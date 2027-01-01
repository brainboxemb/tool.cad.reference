{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.view.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-drawing.view.edit.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.edit.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/DrawingView/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/DrawingView/description ` | See value pair 2 | See value pair 2 |
| ` /$defs/LabelSet/properties/show_cutting_line ` | **Not present** | ` {"default": null, "description": "A section view's only: its cutting line on its parent, arrows and letters with it.", "type": "boolean"} ` |
| ` /$defs/LineAlignment ` | See value pair 4 | See value pair 4 |
| ` /$defs/ViewSet/properties/body ` | **Not present** | ` {"default": null, "description": "The sheet metal body whose flat a flat pattern view shows, by name (#37216).", "type": "string"} ` |
| ` /$defs/ViewSet/properties/line_align ` | See value pair 6 | See value pair 6 |
| ` /$defs/ViewSet/properties/thread_symbols ` | **Not present** | ` {"default": null, "description": "Whether it draws the design's modeled threads as thread symbols.", "type": ["boolean", "null"]} ` |

#### Value pair 1: ` /$defs/DrawingView/anyOf `

**0.77.0**

```json
[
  {
    "enum": [
      "front",
      "back",
      "top",
      "bottom",
      "left",
      "right",
      "iso_front_right",
      "iso_front_left",
      "iso_back_right",
      "iso_back_left",
      "iso"
    ],
    "type": "string"
  },
  {
    "additionalProperties": false,
    "properties": {
      "direction": {
        "items": {
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "origin": {
        "items": {
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "up": {
        "items": {
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      }
    },
    "required": [
      "direction",
      "up"
    ],
    "type": "object"
  }
]
```

**0.79.0**

```json
[
  {
    "enum": [
      "front",
      "back",
      "top",
      "bottom",
      "left",
      "right",
      "iso_front_right",
      "iso_front_left",
      "iso_back_right",
      "iso_back_left",
      "iso"
    ],
    "type": "string"
  },
  {
    "additionalProperties": false,
    "properties": {
      "direction": {
        "items": {
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "origin": {
        "items": {
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "up": {
        "items": {
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      }
    },
    "required": [
      "direction",
      "up"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "saved": {
        "type": "string"
      }
    },
    "required": [
      "saved"
    ],
    "type": "object"
  }
]
```

#### Value pair 2: ` /$defs/DrawingView/description `

**0.77.0**

```json
"Which way the view looks: a named view (front when not given; iso is iso_front_right), or {direction, up, origin?}: the line of sight, the way up the paper (not along the direction) and the point the view's plane passes through (the world origin when not given)."
```

**0.79.0**

```json
"Which way the view looks: a named view (front when not given; iso is iso_front_right), or {direction, up, origin?}: the line of sight, the way up the paper (not along the direction) and the point the view's plane passes through (the world origin when not given); or {saved}: the way the design's named view of that name looks now, without its zoom or perspective."
```

#### Value pair 4: ` /$defs/LineAlignment `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "Where `drawing.view.edit`'s `line_align` puts a full section view's cutting line (#33230).",
  "oneOf": [
    {
      "const": "horizontal",
      "description": "Horizontal on the sheet, turned about its middle.",
      "type": "string"
    },
    {
      "const": "vertical",
      "description": "Vertical on the sheet, turned about its middle.",
      "type": "string"
    },
    {
      "const": "parent_centre",
      "description": "Through its parent view's centre, in the direction it has.",
      "type": "string"
    }
  ]
}
```

#### Value pair 6: ` /$defs/ViewSet/properties/line_align `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "$ref": "#/$defs/LineAlignment",
  "description": "Resolve once: a full section view's cutting line turned about its middle to lie horizontal or\nvertical on the sheet, or moved across itself through its parent's centre, saving only `line`."
}
```

Native metadata comparison only; runtime compatibility is not verified.
