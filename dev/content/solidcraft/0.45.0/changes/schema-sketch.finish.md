{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.finish — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sketch.finish.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sketch.finish.md)

[Current command](../commands/sketch.finish.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /anyOf ` | **Not present** | ` [{"$ref": "#/$defs/FinishResult"}, {"$ref": "#/$defs/Reading"}] ` |
| ` /description ` | **Not present** | ` "Finish keeps the model reply and reports the drawing-owned receiver as a sheet reading." ` |
| ` /properties ` | ` {"param_warnings": {"items": {"type": "string"}, "type": "array"}, "profiles": {"format": "uint", "minimum": 0, "type": "integer"}, "sketch": {"format": "uint64", "minimum": 0, "type": ["integer", "null"]}} ` | **Not present** |
| ` /required ` | ` ["sketch", "profiles"] ` | **Not present** |
| ` /type ` | ` "object" ` | **Not present** |

#### Value pair 1: ` /$defs `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "FinishResult": {
    "properties": {
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "profiles": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "sketch": {
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "required": [
      "sketch",
      "profiles"
    ],
    "type": "object"
  },
  "Point": {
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
      "fixed": {
        "type": "boolean"
      },
      "id": {
        "type": "string"
      }
    },
    "required": [
      "id",
      "at",
      "fixed"
    ],
    "type": "object"
  },
  "Reading": {
    "properties": {
      "constraints": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "curves": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "dof": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "drawing": {
        "type": "string"
      },
      "editing": {
        "type": "boolean"
      },
      "name": {
        "type": "string"
      },
      "points": {
        "items": {
          "$ref": "#/$defs/Point"
        },
        "type": "array"
      },
      "sheet": {
        "type": "string"
      },
      "sketch": {
        "type": "string"
      },
      "solved": {
        "type": "boolean"
      }
    },
    "required": [
      "drawing",
      "sheet",
      "sketch",
      "name",
      "editing",
      "solved",
      "dof",
      "points",
      "curves",
      "constraints"
    ],
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
