{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "body.collision — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-body.collision.html"
}

**Added** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Current command](../commands/body.collision.md)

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
    "description": "Set what a body, or every body of a component, looks like to a simulator.",
    "properties": {
      "body": {
        "default": null,
        "description": "The body, by name. Give this or `component`.",
        "type": [
          "string",
          "null"
        ]
      },
      "component": {
        "anyOf": [
          {
            "$ref": "#/$defs/IdOrName"
          },
          {
            "type": "null"
          }
        ],
        "description": "The component whose bodies to set, by id or name. Give this or `body`."
      },
      "shape": {
        "description": "`auto` (the export decides), `mesh`, `box`, `cylinder`, `sphere` or `none`.",
        "type": "string"
      }
    },
    "required": [
      "shape"
    ],
    "title": "BodyCollisionParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `body.collision` returns.",
    "properties": {
      "bodies": {
        "description": "The bodies set.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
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
      "shape": {
        "description": "The shape they now have.",
        "type": "string"
      }
    },
    "required": [
      "bodies",
      "shape"
    ],
    "title": "BodyCollisionResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
