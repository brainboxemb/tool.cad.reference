{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "parameters.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-parameters.list.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/parameters.list.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/include_user_groups ` | **Not present** | ` {"default": false, "description": "Include the saved user groups and the group ID of each member.", "type": "boolean"} ` |

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ParameterGroup ` | See value pair 1 | See value pair 1 |
| ` /$defs/ParameterRow/properties/user_group ` | **Not present** | ` {"description": "The saved user group ID, when groups were requested and this parameter is assigned.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} ` |
| ` /properties/user_groups ` | **Not present** | ` {"description": "The groups in creation order, including empty groups, when requested.", "items": {"$ref": "#/$defs/ParameterGroup"}, "type": ["array", "null"]} ` |

#### Value pair 1: ` /$defs/ParameterGroup `

**0.61.0**

Not present.

**0.73.0**

```json
{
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
```

Native metadata comparison only; runtime compatibility is not verified.
