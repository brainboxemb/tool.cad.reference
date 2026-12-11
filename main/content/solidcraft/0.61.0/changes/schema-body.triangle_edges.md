{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "body.triangle_edges — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-body.triangle_edges.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/body.triangle_edges.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Draw mesh bodies with or without their triangles' sides as faint lines.",
    "properties": {
      "bodies": {
        "default": null,
        "description": "Several mesh bodies, by name. Give this or `body`.",
        "items": {
          "type": "string"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "body": {
        "default": null,
        "description": "The mesh body, by name. Give this or `bodies`.",
        "type": [
          "string",
          "null"
        ]
      },
      "show": {
        "default": null,
        "description": "`true` (the default) draws each side of the bodies' triangles as a faint line, in every\nvisual style and with their edge lines hidden too; `false` draws only their outlines.",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "title": "BodyTriangleEdgesParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `body.triangle_edges` returns.",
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
      "show": {
        "description": "Whether they now draw their triangle edges.",
        "type": "boolean"
      }
    },
    "required": [
      "bodies",
      "show"
    ],
    "title": "BodyTriangleEdgesResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
