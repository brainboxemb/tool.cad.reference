{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "sketch.resume_link — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-sketch.resume_link.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.resume_link.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "IdList": {
        "description": "A list of ids (only the first 10 000 are read).",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "SketchKey": {
        "description": "A sketch's feature id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "The links a link command works on, in the sketch being edited or the one named. Give\n`link`, `links` or `entities` (any of them together).",
    "properties": {
      "entities": {
        "$ref": "#/$defs/IdList",
        "description": "Curves or points (or 3D curves) of links: the links they belong to."
      },
      "link": {
        "default": null,
        "description": "One link, by id.",
        "type": [
          "string",
          "null"
        ]
      },
      "links": {
        "$ref": "#/$defs/IdList",
        "description": "Links, by id."
      },
      "sketch": {
        "anyOf": [
          {
            "$ref": "#/$defs/SketchKey"
          },
          {
            "type": "null"
          }
        ],
        "description": "The sketch. Default: the sketch being edited."
      }
    },
    "title": "LinksParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.resume_link` returns.",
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
      "resumed": {
        "description": "The links resumed.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "warnings": {
        "description": "What reading them where their sources are now reported.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "resumed",
      "warnings"
    ],
    "title": "ResumeLinkResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
