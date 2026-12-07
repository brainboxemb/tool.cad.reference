{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "route.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-route.delete.html"
}

**Added** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Current command](../commands/route.delete.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Delete a saved route. One undo step.",
    "properties": {
      "route": {
        "description": "A saved route, by id (a number) or name.",
        "type": [
          "number",
          "string"
        ]
      }
    },
    "required": [
      "route"
    ],
    "title": "RouteDeleteParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `route.delete` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "route": {
        "description": "The deleted route's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "route"
    ],
    "title": "RouteDeleted",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
