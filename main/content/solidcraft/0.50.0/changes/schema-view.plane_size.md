{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "view.plane_size — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-view.plane_size.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/view.plane_size.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Set the size a construction plane is drawn at. Display only: the plane itself does not\nchange.",
    "properties": {
      "extent": {
        "description": "`[x0, y0, x1, y1]` in mm, in the plane's own x and y about its origin (x1 > x0, y1 > y0,\nwithin 10 km), or null: back to a size that follows the zoom.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 4,
        "minItems": 4,
        "type": [
          "array",
          "null"
        ]
      },
      "plane": {
        "description": "The construction plane, by name.",
        "type": "string"
      }
    },
    "required": [
      "plane"
    ],
    "title": "PlaneSizeParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `view.plane_size` returns.",
    "properties": {
      "extent": {
        "description": "Its drawn rectangle now; null: a square that follows the zoom.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 4,
        "minItems": 4,
        "type": [
          "array",
          "null"
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "plane": {
        "description": "The plane, by name.",
        "type": "string"
      }
    },
    "required": [
      "plane",
      "extent"
    ],
    "title": "PlaneSized",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
