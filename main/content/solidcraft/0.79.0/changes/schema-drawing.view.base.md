{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.view.base — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-drawing.view.base.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.base.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/DrawingView/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/DrawingView/description ` | See value pair 2 | See value pair 2 |
| ` /properties/thread_symbols ` | **Not present** | ` {"description": "Whether it draws the design's modeled threads as thread symbols (false when not given).", "type": "boolean"} ` |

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

Native metadata comparison only; runtime compatibility is not verified.
