{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sketch.snap — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sketch.snap.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sketch.snap.md)

[Current command](../commands/sketch.snap.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/Snap/oneOf ` | See value pair 1 | See value pair 1 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 1: ` /$defs/Snap/oneOf `

**0.45.0**

```json
[
  {
    "description": "An existing point (an end point, a centre, the origin): the click is made coincident.",
    "properties": {
      "at": {
        "description": "Where it is, [x, y].",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "point": {
        "description": "The point's id.",
        "type": "string"
      },
      "type": {
        "const": "coincident",
        "type": "string"
      }
    },
    "required": [
      "type",
      "point",
      "at"
    ],
    "type": "object"
  },
  {
    "description": "The middle of a line.",
    "properties": {
      "at": {
        "description": "The middle, [x, y].",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "curve": {
        "description": "The line's id.",
        "type": "string"
      },
      "type": {
        "const": "midpoint",
        "type": "string"
      }
    },
    "required": [
      "type",
      "curve",
      "at"
    ],
    "type": "object"
  },
  {
    "description": "The nearest place on a curve.",
    "properties": {
      "at": {
        "description": "That place, [x, y].",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "curve": {
        "description": "The curve's id.",
        "type": "string"
      },
      "type": {
        "const": "on_curve",
        "type": "string"
      }
    },
    "required": [
      "type",
      "curve",
      "at"
    ],
    "type": "object"
  },
  {
    "description": "Level with the previous click (`from`).",
    "properties": {
      "at": {
        "description": "The click moved to that level, [x, y].",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": {
        "const": "horizontal",
        "type": "string"
      }
    },
    "required": [
      "type",
      "at"
    ],
    "type": "object"
  },
  {
    "description": "Straight above or below the previous click (`from`).",
    "properties": {
      "at": {
        "description": "The click moved to that line, [x, y].",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": {
        "const": "vertical",
        "type": "string"
      }
    },
    "required": [
      "type",
      "at"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "description": "An existing point (an end point, a centre, the origin): the click is made coincident.",
    "properties": {
      "at": {
        "description": "Where it is, [x, y].",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "point": {
        "description": "The point's id.",
        "type": "string"
      },
      "type": {
        "const": "coincident",
        "type": "string"
      }
    },
    "required": [
      "type",
      "point",
      "at"
    ],
    "type": "object"
  },
  {
    "description": "The middle of a line.",
    "properties": {
      "at": {
        "description": "The middle, [x, y].",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "curve": {
        "description": "The line's id.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "type": {
        "const": "midpoint",
        "type": "string"
      }
    },
    "required": [
      "type",
      "curve",
      "at"
    ],
    "type": "object"
  },
  {
    "description": "The nearest place on a curve.",
    "properties": {
      "at": {
        "description": "That place, [x, y].",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "curve": {
        "description": "The curve's id.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "type": {
        "const": "on_curve",
        "type": "string"
      }
    },
    "required": [
      "type",
      "curve",
      "at"
    ],
    "type": "object"
  },
  {
    "description": "Level with the previous click (`from`).",
    "properties": {
      "at": {
        "description": "The click moved to that level, [x, y].",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "type": {
        "const": "horizontal",
        "type": "string"
      }
    },
    "required": [
      "type",
      "at"
    ],
    "type": "object"
  },
  {
    "description": "Straight above or below the previous click (`from`).",
    "properties": {
      "at": {
        "description": "The click moved to that line, [x, y].",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "type": {
        "const": "vertical",
        "type": "string"
      }
    },
    "required": [
      "type",
      "at"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
