{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "frame.joint_plate.check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-frame.joint_plate.check.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/frame.joint_plate.check.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "IdOrName": {
        "description": "A feature's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "feature": {
        "$ref": "#/$defs/IdOrName",
        "description": "The Joint Plate feature."
      }
    },
    "required": [
      "feature"
    ],
    "title": "JointPlateCheckParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "CheckLevel": {
        "enum": [
          "info",
          "warn",
          "error"
        ],
        "type": "string"
      },
      "JointPlateCheck": {
        "description": "What a joint plate's layout says about it.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "level": {
            "$ref": "#/$defs/CheckLevel"
          },
          "text": {
            "type": "string"
          }
        },
        "required": [
          "level",
          "text"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `frame.joint_plate.check` returns.",
    "properties": {
      "checks": {
        "items": {
          "$ref": "#/$defs/JointPlateCheck"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "checks"
    ],
    "title": "JointPlateChecks",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
