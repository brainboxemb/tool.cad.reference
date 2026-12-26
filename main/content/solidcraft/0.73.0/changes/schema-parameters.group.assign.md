{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "parameters.group.assign — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-parameters.group.assign.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/parameters.group.assign.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Move a parameter into a group. An explicit null removes its assignment.",
    "properties": {
      "group": {
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "name": {
        "type": "string"
      }
    },
    "required": [
      "name",
      "group"
    ],
    "title": "ParamGroupAssign",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "group": {
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "name": {
        "type": "string"
      }
    },
    "required": [
      "name",
      "group"
    ],
    "title": "ParamGroupAssigned",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
