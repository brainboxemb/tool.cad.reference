{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "parameters.group.rename — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-parameters.group.rename.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/parameters.group.rename.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Rename an existing group.",
    "properties": {
      "group": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "name": {
        "type": "string"
      },
      "parent": {
        "default": null,
        "description": "Omit to keep the parent. Set to null to move to the root.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "required": [
      "group",
      "name"
    ],
    "title": "ParamGroupRename",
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
