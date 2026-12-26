{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "weld.to_bodies — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-weld.to_bodies.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.to_bodies.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Convert welds to bodies (W78): each bead copied into a body of its own, as any other.",
    "properties": {
      "ids": {
        "default": [],
        "description": "Weld identities returned by weld.create; none: every weld.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      }
    },
    "title": "WeldToBodiesParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "WeldBodyMade": {
        "description": "A bead that is a body now.",
        "properties": {
          "body": {
            "description": "The body's name.",
            "type": "string"
          },
          "feature": {
            "description": "The base feature that holds the body.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "weld": {
            "description": "The weld's identity.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "weld",
          "feature",
          "body"
        ],
        "type": "object"
      },
      "WeldNotConverted": {
        "description": "A weld left as it is.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "id": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "name": {
            "type": "string"
          },
          "why": {
            "type": "string"
          }
        },
        "required": [
          "id",
          "name",
          "why"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The welds converted to bodies, and those that could not be.",
    "properties": {
      "converted": {
        "items": {
          "$ref": "#/$defs/WeldBodyMade"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "skipped": {
        "items": {
          "$ref": "#/$defs/WeldNotConverted"
        },
        "type": "array"
      }
    },
    "required": [
      "converted",
      "skipped"
    ],
    "title": "WeldsToBodies",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
