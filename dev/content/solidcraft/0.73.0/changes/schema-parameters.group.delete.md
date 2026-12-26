{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "parameters.group.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-parameters.group.delete.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/parameters.group.delete.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Delete an existing group while keeping all its parameters.",
    "properties": {
      "group": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "group"
    ],
    "title": "ParamGroupDelete",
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
        "type": "integer"
      },
      "unassigned": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "group",
      "unassigned"
    ],
    "title": "ParamGroupDeleted",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
