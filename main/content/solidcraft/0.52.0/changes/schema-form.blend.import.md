{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "form.blend.import — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-form.blend.import.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/form.blend.import.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "objects": {
        "default": [],
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "path": {
        "type": "string"
      }
    },
    "required": [
      "path"
    ],
    "title": "BlendImport",
    "type": "object"
  },
  "output": {
    "$defs": {
      "BlendObject": {
        "properties": {
          "faces": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "levels": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "name": {
            "type": "string"
          },
          "points": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "name",
          "points",
          "faces",
          "levels"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "active": {
        "type": "boolean"
      },
      "bytes": {
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "objects": {
        "items": {
          "$ref": "#/$defs/BlendObject"
        },
        "type": "array"
      },
      "path": {
        "type": "string"
      },
      "rejected": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "surface": {
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "required": [
      "path",
      "objects",
      "rejected",
      "active"
    ],
    "title": "BlendReply",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
