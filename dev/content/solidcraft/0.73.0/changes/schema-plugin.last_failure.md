{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "plugin.last_failure — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-plugin.last_failure.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/plugin.last_failure.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Ask for the last failed run of the plugin whose run is under way (`plugin.last_failure`).",
    "title": "LastFailureParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "RunFailure": {
        "description": "One plugin's last failed run.",
        "properties": {
          "at_ms": {
            "description": "When the run failed, in milliseconds since 1970-01-01 UTC.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "entry": {
            "description": "The entry (command) that failed.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "message": {
            "description": "The reason, as the host reported it.",
            "type": "string"
          }
        },
        "required": [
          "entry",
          "at_ms",
          "message"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "failure": {
        "anyOf": [
          {
            "$ref": "#/$defs/RunFailure"
          },
          {
            "type": "null"
          }
        ],
        "description": "The calling plugin's last failed run, until a run of it succeeds; null when there is none\nor when no plugin run is under way."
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
      }
    },
    "required": [
      "failure"
    ],
    "title": "LastFailureResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
