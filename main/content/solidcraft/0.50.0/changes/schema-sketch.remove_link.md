{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "sketch.remove_link — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-sketch.remove_link.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.remove_link.md)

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
    "$defs": {
      "SolveInfo": {
        "description": "A solve's outcome after the edit.",
        "properties": {
          "dof": {
            "description": "Degrees of freedom left.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "solved": {
            "description": "The sketch solved, keeping its shape's orientation.",
            "type": "boolean"
          }
        },
        "required": [
          "solved",
          "dof"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.remove_link` returns.",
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
      "removed": {
        "description": "The links removed.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "sketch": {
        "anyOf": [
          {
            "$ref": "#/$defs/SolveInfo"
          },
          {
            "type": "null"
          }
        ],
        "description": "The sketch's solve after the edit, or `null` when it wasn't solved."
      }
    },
    "required": [
      "removed",
      "sketch"
    ],
    "title": "RemoveLinkResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
