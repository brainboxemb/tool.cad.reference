{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "annotation.plane.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-annotation.plane.list.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.plane.list.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `annotation.plane.list` takes.",
    "properties": {
      "component": {
        "default": null,
        "description": "Only this component's planes.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "title": "PlaneListParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "PlaneResult": {
        "description": "One annotation plane, as the list and the add command give it.",
        "properties": {
          "component": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "datums": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "dimensions": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "frames": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "hidden": {
            "type": "boolean"
          },
          "name": {
            "type": "string"
          },
          "on": {
            "description": "What it lies on, as saved."
          },
          "plane": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "status": {
            "description": "`ok` or `lost` (its face or named plane is gone; it stays where it was last found).",
            "type": "string"
          },
          "why": {
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "plane",
          "component",
          "name",
          "on",
          "status",
          "frames",
          "datums",
          "dimensions",
          "hidden"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `annotation.plane.list` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "planes": {
        "items": {
          "$ref": "#/$defs/PlaneResult"
        },
        "type": "array"
      }
    },
    "required": [
      "planes"
    ],
    "title": "PlaneListResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
