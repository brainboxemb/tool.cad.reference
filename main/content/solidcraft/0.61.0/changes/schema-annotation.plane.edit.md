{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "annotation.plane.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-annotation.plane.edit.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.plane.edit.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "PlaneSet": {
        "additionalProperties": false,
        "description": "An annotation plane's changes.",
        "properties": {
          "hidden": {
            "description": "Kept but not drawn.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "name": {
            "type": [
              "string",
              "null"
            ]
          }
        },
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `annotation.plane.edit` takes.",
    "properties": {
      "plane": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "set": {
        "$ref": "#/$defs/PlaneSet"
      }
    },
    "required": [
      "plane",
      "set"
    ],
    "title": "PlaneEditParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What edit and delete return.",
    "properties": {
      "changed": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "dry_run": {
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "id": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "needs_attention": {
        "description": "Frames that now name a letter no datum of their component has: kept, and they need\nattention.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      }
    },
    "required": [
      "id",
      "changed"
    ],
    "title": "ChangeResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
