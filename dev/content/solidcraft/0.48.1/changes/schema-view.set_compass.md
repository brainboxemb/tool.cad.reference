{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "view.set_compass — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-view.set_compass.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/view.set_compass.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Set visibility of the orientation compass in one 3D view.",
    "properties": {
      "on": {
        "type": "boolean"
      },
      "view": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "view",
      "on"
    ],
    "title": "ViewCompassParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Set visibility of the orientation compass in one 3D view.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "on": {
        "type": "boolean"
      },
      "view": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "view",
      "on"
    ],
    "title": "ViewCompassParams",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
