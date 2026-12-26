{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "parameters.group.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-parameters.group.create.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/parameters.group.create.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "The name for a new group.",
    "properties": {
      "id": {
        "default": null,
        "description": "Optional explicit group ID for script replay; omitted for normal creation.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "name": {
        "type": "string"
      },
      "namespace": {
        "description": "Explicitly create a root namespace for qualified user names.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "parent": {
        "description": "Parent group ID. Children inherit the parent's kind.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "required": [
      "name"
    ],
    "title": "ParamGroupCreate",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ParameterGroup": {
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
          "namespace": {
            "type": "boolean"
          },
          "parent": {
            "format": "uint64",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          }
        },
        "required": [
          "id",
          "name"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "group": {
        "$ref": "#/$defs/ParameterGroup"
      }
    },
    "required": [
      "group"
    ],
    "title": "ParamGroupSaved",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
