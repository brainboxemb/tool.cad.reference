{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "drawing.view.move — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-drawing.view.move.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/drawing.view.move.md)

[Current command](../commands/drawing.view.move.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/BoxResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/OutsideResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/PlaceParam/oneOf ` | See value pair 3 | See value pair 3 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 3: ` /$defs/PlaceParam/oneOf `

**0.45.0**

```json
[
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
```

**0.48.1**

```json
[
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
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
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
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "aligned"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
