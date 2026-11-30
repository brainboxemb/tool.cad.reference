{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "body.edge_lines — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-body.edge_lines.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/body.edge_lines.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Draw bodies with or without their edge lines, whatever the visual style.",
    "properties": {
      "bodies": {
        "default": null,
        "description": "Several bodies, by name. Give this or `body`.",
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
        "description": "The body, by name. Give this or `bodies`.",
        "type": [
          "string",
          "null"
        ]
      },
      "show": {
        "default": null,
        "description": "`false` draws the bodies without their edge lines; `true` (the default) draws them as the\nvisual style says.",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "title": "BodyEdgeLinesParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `body.edge_lines` returns.",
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
        "description": "Whether they now draw their edge lines.",
        "type": "boolean"
      }
    },
    "required": [
      "bodies",
      "show"
    ],
    "title": "BodyEdgeLinesResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
