{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "body.remove_history — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-body.remove_history.html"
}

**Added** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Current command](../commands/body.remove_history.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Remove a body's history (#18698): the features that built only this body go, and a base\nfeature holds its B-rep as it is. Features that also build other bodies stay. One undo step.",
    "properties": {
      "body": {
        "description": "The body (its name).",
        "type": "string"
      }
    },
    "required": [
      "body"
    ],
    "title": "RemoveHistoryParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "RemoveHistoryBroken": {
        "description": "A feature that worked before Remove History and fails after it, with why.",
        "properties": {
          "error": {
            "description": "Why it fails now.",
            "type": "string"
          },
          "feature": {
            "description": "The feature's name.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          }
        },
        "required": [
          "feature",
          "error"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `body.remove_history` returns.",
    "properties": {
      "broken": {
        "description": "Features that worked before and now fail: a reference the base feature's faces do not keep.",
        "items": {
          "$ref": "#/$defs/RemoveHistoryBroken"
        },
        "type": "array"
      },
      "edges": {
        "description": "The body's edges after (the same as before).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "faces": {
        "description": "The body's faces after (the same as before).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "feature": {
        "description": "The base feature's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kept": {
        "description": "Features that built this body and stay, because they also build or change other bodies.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "name": {
        "description": "The base feature's name.",
        "type": "string"
      },
      "notes": {
        "description": "References to the body's faces (sketch attachments, face appearances, print faces) that\ncould not move to the base feature's faces, each with why.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "remove": {
        "description": "The Remove feature added before the base when kept features still build the body.",
        "type": [
          "string",
          "null"
        ]
      },
      "removed": {
        "description": "The features that went: those that built only this body, and the sketches only they used.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "vertices": {
        "description": "The body's vertices after (the same as before).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "volume_after": {
        "description": "The body's volume after, in mm³ (the same as before, within the kernel's accuracy).",
        "format": "double",
        "type": "number"
      },
      "volume_before": {
        "description": "The body's volume before, in mm³.",
        "format": "double",
        "type": "number"
      }
    },
    "required": [
      "feature",
      "name",
      "removed",
      "kept",
      "faces",
      "edges",
      "vertices",
      "volume_before",
      "volume_after",
      "broken"
    ],
    "title": "RemoveHistoryResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
